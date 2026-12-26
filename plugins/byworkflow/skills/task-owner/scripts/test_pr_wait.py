import io
import json
import os
import sys
import tempfile
import time
import unittest
from itertools import product
from pathlib import Path
from unittest.mock import Mock, patch

# `python3 -I` leaves the script's directory off sys.path; add it for the sibling module.
sys.path.insert(0, str(Path(__file__).resolve().parent))
import pr_wait  # noqa: E402


def workflow_suite(workflow="ci", event="pull_request", number=1, attempt=1):
    return {
        "app": {"id": "actions"},
        "workflowRun": {
            "workflow": {"id": workflow}, "event": event,
            "runNumber": number, "runAttempt": attempt,
        },
    }


def make_pr(
    *,
    check_runs=(),
    status_contexts=(),
    threads=(),
    checks_truncated=False,
    threads_truncated=False,
    no_rollup=False,
    **fields,
):
    contexts = [
        {
            "__typename": "CheckRun",
            "name": "build",
            "status": "COMPLETED",
            "conclusion": "SUCCESS",
            "checkSuite": {"app": {"id": "ci"}, "workflowRun": None},
            "isRequired": True,
            **check,
        }
        for check in check_runs
    ] + [
        {
            "__typename": "StatusContext",
            "context": "legacy-ci",
            "state": "SUCCESS",
            "isRequired": True,
            **context,
        }
        for context in status_contexts
    ]
    rollup = None if no_rollup else {
        "contexts": {
            "pageInfo": {"hasNextPage": checks_truncated},
            "nodes": contexts,
        }
    }
    return {
        "number": 42,
        "state": "OPEN",
        "isDraft": False,
        "mergeable": "MERGEABLE",
        "mergeStateStatus": "CLEAN",
        "reviewDecision": None,
        "headRefOid": "a" * 40,
        "reviewThreads": {
            "pageInfo": {"hasNextPage": threads_truncated},
            "nodes": [
                {"isResolved": True, "isOutdated": False, **thread}
                for thread in threads
            ],
        },
        "commits": {
            "nodes": [{"commit": {"statusCheckRollup": rollup}}],
        },
        **fields,
    }


class ClassifyTests(unittest.TestCase):
    def test_merged(self):
        verdict = pr_wait.classify(make_pr(state="MERGED"))
        self.assertEqual((verdict.name, verdict.exit_code), ("MERGED", 0))

    def test_closed(self):
        verdict = pr_wait.classify(make_pr(state="CLOSED"))
        self.assertEqual((verdict.name, verdict.exit_code), ("CLOSED", 8))

    def test_truncated_lists(self):
        for field in ("checks_truncated", "threads_truncated"):
            with self.subTest(field=field):
                verdict = pr_wait.classify(make_pr(**{field: True}))
                self.assertEqual((verdict.name, verdict.exit_code), ("QUERY_FAILED", 7))

    def test_conflicting_mergeable(self):
        verdict = pr_wait.classify(make_pr(mergeable="CONFLICTING"))
        self.assertEqual((verdict.name, verdict.exit_code), ("CONFLICT", 2))

    def test_dirty_merge_state(self):
        verdict = pr_wait.classify(make_pr(mergeStateStatus="DIRTY"))
        self.assertEqual((verdict.name, verdict.exit_code), ("CONFLICT", 2))

    def test_failed_check_run(self):
        for conclusion in (
            "FAILURE", "TIMED_OUT", "CANCELLED", "ACTION_REQUIRED",
            "STARTUP_FAILURE", "STALE",
        ):
            for required in (True, False):
                with self.subTest(conclusion=conclusion, required=required):
                    verdict = pr_wait.classify(make_pr(check_runs=({
                        "name": "unit-tests",
                        "conclusion": conclusion,
                        "isRequired": required,
                    },)))
                    self.assertEqual((verdict.name, verdict.exit_code), ("CHECKS_FAILED", 4))
                    self.assertTrue(any("unit-tests" in reason for reason in verdict.reasons))

    def test_failed_status_context(self):
        for state in ("FAILURE", "ERROR"):
            for required in (True, False):
                with self.subTest(state=state, required=required):
                    verdict = pr_wait.classify(make_pr(status_contexts=({
                        "context": "external-ci",
                        "state": state,
                        "isRequired": required,
                    },)))
                    self.assertEqual((verdict.name, verdict.exit_code), ("CHECKS_FAILED", 4))
                    self.assertTrue(any("external-ci" in reason for reason in verdict.reasons))

    def test_unresolved_review_thread(self):
        for outdated in (True, False):
            with self.subTest(outdated=outdated):
                verdict = pr_wait.classify(make_pr(threads=({
                    "isResolved": False,
                    "isOutdated": outdated,
                },)))
                self.assertEqual((verdict.name, verdict.exit_code), ("REVIEW", 3))

    def test_changes_requested(self):
        verdict = pr_wait.classify(make_pr(reviewDecision="CHANGES_REQUESTED"))
        self.assertEqual((verdict.name, verdict.exit_code), ("REVIEW", 3))

    def test_pending(self):
        cases = (
            {"check_runs": ({"status": "QUEUED", "conclusion": None},)},
            {"check_runs": ({"status": "IN_PROGRESS", "conclusion": None},)},
            {"status_contexts": ({"state": "PENDING"},)},
            {"status_contexts": ({"state": "EXPECTED"},)},
            {"mergeable": "UNKNOWN"},
            {"mergeStateStatus": "UNKNOWN"},
        )
        for fields in cases:
            with self.subTest(fields=fields):
                verdict = pr_wait.classify(make_pr(**fields))
                self.assertEqual((verdict.name, verdict.exit_code), ("PENDING", 9))

    def test_gated(self):
        cases = (
            {"isDraft": True},
            {"mergeStateStatus": "BLOCKED"},
            {"mergeStateStatus": "BEHIND"},
            {"mergeStateStatus": "DRAFT"},
        )
        for fields in cases:
            with self.subTest(fields=fields):
                verdict = pr_wait.classify(make_pr(**fields))
                self.assertEqual((verdict.name, verdict.exit_code), ("GATED", 6))

    def test_blocked_without_any_check_is_marked_unregistered(self):
        self.assertTrue(pr_wait.classify(make_pr(mergeStateStatus="BLOCKED")).no_checks_yet)
        self.assertTrue(pr_wait.classify(make_pr(mergeStateStatus="BLOCKED", no_rollup=True)).no_checks_yet)
        self.assertFalse(pr_wait.classify(make_pr(mergeStateStatus="BLOCKED", check_runs=[{}])).no_checks_yet)
        self.assertFalse(pr_wait.classify(make_pr(isDraft=True)).no_checks_yet)
        self.assertFalse(pr_wait.classify(make_pr(mergeStateStatus="BEHIND")).no_checks_yet)

    def test_ready(self):
        for state in ("CLEAN", "HAS_HOOKS", "UNSTABLE"):
            with self.subTest(state=state):
                verdict = pr_wait.classify(make_pr(mergeStateStatus=state))
                self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_non_failure_conclusions(self):
        for conclusion in ("SUCCESS", "NEUTRAL", "SKIPPED"):
            with self.subTest(conclusion=conclusion):
                verdict = pr_wait.classify(make_pr(check_runs=({
                    "conclusion": conclusion,
                },)))
                self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_null_rollup_with_clean_merge_state(self):
        verdict = pr_wait.classify(make_pr(no_rollup=True))
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_merged_precedes_truncation(self):
        verdict = pr_wait.classify(make_pr(state="MERGED", checks_truncated=True))
        self.assertEqual((verdict.name, verdict.exit_code), ("MERGED", 0))

    def test_closed_precedes_truncation(self):
        verdict = pr_wait.classify(make_pr(state="CLOSED", threads_truncated=True))
        self.assertEqual((verdict.name, verdict.exit_code), ("CLOSED", 8))

    def test_truncation_precedes_conflict(self):
        verdict = pr_wait.classify(make_pr(
            checks_truncated=True, mergeable="CONFLICTING",
        ))
        self.assertEqual((verdict.name, verdict.exit_code), ("QUERY_FAILED", 7))

    def test_conflict_precedes_failed_check(self):
        verdict = pr_wait.classify(make_pr(
            mergeable="CONFLICTING", check_runs=({"conclusion": "FAILURE"},),
        ))
        self.assertEqual((verdict.name, verdict.exit_code), ("CONFLICT", 2))

    def test_failed_check_precedes_review(self):
        verdict = pr_wait.classify(make_pr(
            check_runs=({"conclusion": "FAILURE"},),
            threads=({"isResolved": False},),
        ))
        self.assertEqual((verdict.name, verdict.exit_code), ("CHECKS_FAILED", 4))

    def test_review_precedes_pending_checks(self):
        verdict = pr_wait.classify(make_pr(
            threads=({"isResolved": False},),
            check_runs=({"status": "IN_PROGRESS", "conclusion": None},),
        ))
        self.assertEqual((verdict.name, verdict.exit_code), ("REVIEW", 3))

    def test_pending_precedes_gate(self):
        verdict = pr_wait.classify(make_pr(mergeable="UNKNOWN", isDraft=True))
        self.assertEqual((verdict.name, verdict.exit_code), ("PENDING", 9))

    def test_ignored_failed_check_is_ready(self):
        verdict = pr_wait.classify(
            make_pr(check_runs=({"name": "board-sync", "conclusion": "FAILURE"},)),
            ignored_checks=frozenset({"board-sync"}),
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_ignored_pending_check_is_ready(self):
        verdict = pr_wait.classify(
            make_pr(check_runs=({
                "name": "board-sync", "status": "QUEUED", "conclusion": None,
            },)),
            ignored_checks=frozenset({"board-sync"}),
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_non_ignored_failed_check_still_fails(self):
        verdict = pr_wait.classify(
            make_pr(check_runs=(
                {"name": "board-sync", "conclusion": "FAILURE"},
                {"name": "unit-tests", "conclusion": "FAILURE"},
            )),
            ignored_checks=frozenset({"board-sync"}),
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("CHECKS_FAILED", 4))
        self.assertTrue(any("unit-tests" in reason for reason in verdict.reasons))

    def test_status_context_is_ignored_by_context_name(self):
        for state in ("FAILURE", "ERROR", "PENDING", "EXPECTED"):
            with self.subTest(state=state):
                verdict = pr_wait.classify(
                    make_pr(status_contexts=({
                        "context": "external-ci", "state": state,
                    },)),
                    ignored_checks=frozenset({"external-ci"}),
                )
                self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))


class FakeClock:
    def __init__(self):
        self.now = 100.0

    def monotonic(self):
        return self.now

    def sleep(self, seconds):
        self.now += seconds


class WaitTests(unittest.TestCase):
    def setUp(self):
        self.clock = FakeClock()

    def test_zero_timeout_starts_no_query(self):
        fetch = Mock(return_value=make_pr())
        verdict = pr_wait.wait(
            fetch, timeout_s=0, interval_s=1,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("TIMEOUT", 5))
        fetch.assert_not_called()

    def test_deadline_precedes_a_late_query_result(self):
        results = (make_pr(), make_pr(state="MERGED"), pr_wait.QueryError("query failed"))
        for elapsed, result in product((1, 2), results):
            with self.subTest(elapsed=elapsed, result=result):
                def fetch(*args):
                    self.clock.sleep(elapsed)
                    if isinstance(result, Exception):
                        raise result
                    return result

                verdict = pr_wait.wait(
                    fetch, timeout_s=1, interval_s=1,
                    sleep=self.clock.sleep, monotonic=self.clock.monotonic,
                )
                self.assertEqual((verdict.name, verdict.exit_code), ("TIMEOUT", 5))

    def test_pending_then_ready(self):
        fetch = Mock(side_effect=[make_pr(mergeable="UNKNOWN"), make_pr()])
        verdict = pr_wait.wait(
            fetch, timeout_s=10, interval_s=2,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_blocked_before_checks_register_keeps_waiting(self):
        fetch = Mock(side_effect=[
            make_pr(mergeStateStatus="BLOCKED"),
            make_pr(mergeStateStatus="BLOCKED", check_runs=[{"status": "IN_PROGRESS", "conclusion": None}]),
            make_pr(check_runs=[{}]),
        ])
        verdict = pr_wait.wait(
            fetch, timeout_s=600, interval_s=15,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_blocked_with_no_checks_past_the_grace_is_gated(self):
        fetch = Mock(return_value=make_pr(mergeStateStatus="BLOCKED"))
        started = self.clock.monotonic()
        verdict = pr_wait.wait(
            fetch, timeout_s=1800, interval_s=15,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("GATED", 6))
        self.assertGreaterEqual(self.clock.monotonic() - started, pr_wait.NO_CHECKS_GRACE_S)
        self.assertLess(self.clock.monotonic() - started, pr_wait.NO_CHECKS_GRACE_S + 30)

    def test_blocked_with_checks_is_gated_at_once(self):
        fetch = Mock(return_value=make_pr(mergeStateStatus="BLOCKED", check_runs=[{}]))
        verdict = pr_wait.wait(
            fetch, timeout_s=1800, interval_s=15,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual(verdict.name, "GATED")
        self.assertEqual(fetch.call_count, 1)

    def test_pending_past_timeout(self):
        fetch = Mock(return_value=make_pr(mergeable="UNKNOWN"))
        started = self.clock.monotonic()
        verdict = pr_wait.wait(
            fetch, timeout_s=5, interval_s=2,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("TIMEOUT", 5))
        self.assertGreaterEqual(self.clock.monotonic() - started, 5)

    def test_three_consecutive_query_errors(self):
        fetch = Mock(side_effect=[
            pr_wait.QueryError("first failure"),
            pr_wait.QueryError("second failure"),
            pr_wait.QueryError("third failure"),
            make_pr(),
        ])
        verdict = pr_wait.wait(
            fetch, timeout_s=10, interval_s=2,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("QUERY_FAILED", 7))

    def test_two_query_errors_then_ready(self):
        fetch = Mock(side_effect=[
            pr_wait.QueryError("first failure"),
            pr_wait.QueryError("second failure"),
            make_pr(),
        ])
        verdict = pr_wait.wait(
            fetch, timeout_s=10, interval_s=2,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))

    def test_ignored_pending_check_returns_ready_without_waiting(self):
        fetch = Mock(return_value=make_pr(check_runs=({
            "name": "board-sync", "status": "QUEUED", "conclusion": None,
        },)))
        started = self.clock.monotonic()
        verdict = pr_wait.wait(
            fetch, timeout_s=10, interval_s=2,
            sleep=self.clock.sleep, monotonic=self.clock.monotonic,
            ignored_checks=frozenset({"board-sync"}),
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("READY", 0))
        fetch.assert_called_once()
        self.assertEqual(self.clock.monotonic(), started)


class MainTests(unittest.TestCase):
    def test_malformed_reference_fails_without_waiting(self):
        clock = FakeClock()
        started = clock.monotonic()
        with patch("pr_wait.time.sleep", side_effect=clock.sleep), \
                patch("pr_wait.time.monotonic", side_effect=clock.monotonic), \
                patch("pr_wait.subprocess.run") as query, \
                patch("sys.stdout", new_callable=io.StringIO) as stdout:
            exit_code = pr_wait.main(["not a ref"])
        result = json.loads(stdout.getvalue())
        self.assertEqual((result["verdict"], result["exit"], exit_code), ("QUERY_FAILED", 7, 7))
        self.assertEqual(result["pr"], "not a ref")
        self.assertIn("not a ref", result["reasons"][0])
        self.assertEqual(clock.monotonic() - started, 0)
        query.assert_not_called()

    def test_query_subprocess_cannot_outlive_the_wait(self):
        raw = json.dumps({"data": {"repository": {"pullRequest": make_pr()}}})
        for ref, slow_command in (("o/r#42", "api"), ("42", "repo")):
            with self.subTest(ref=ref), tempfile.TemporaryDirectory() as folder:
                gh = Path(folder) / "gh"
                gh.write_text(
                    f"#!{sys.executable}\nimport sys, time\n"
                    f"if sys.argv[1] == {slow_command!r}: time.sleep(5)\n"
                    f"print('o/r' if sys.argv[1] == 'repo' else {raw!r})\n"
                )
                gh.chmod(0o755)
                with patch.dict(os.environ, {"PATH": folder + os.pathsep + os.environ["PATH"]}), \
                        patch("sys.stdout", new_callable=io.StringIO) as stdout:
                    started = time.monotonic()
                    exit_code = pr_wait.main([ref, "--timeout", "0.1"])
                    elapsed = time.monotonic() - started
                self.assertEqual((json.loads(stdout.getvalue())["verdict"], exit_code), ("TIMEOUT", 5))
                self.assertLess(elapsed, 2)

    def test_zero_timeout_starts_no_subprocess(self):
        for ref in ("o/r#42", "42"):
            with self.subTest(ref=ref), patch("pr_wait.subprocess.run") as query, \
                    patch("sys.stdout", new_callable=io.StringIO) as stdout:
                exit_code = pr_wait.main([ref, "--timeout", "0"])
                self.assertEqual((json.loads(stdout.getvalue())["verdict"], exit_code), ("TIMEOUT", 5))
                query.assert_not_called()

    def test_once_passes_ignored_check_names_through(self):
        cases = (
            (
                ["--ignore-check", "X"],
                ({"name": "X", "conclusion": "FAILURE"},),
            ),
            (
                ["--ignore-check", "X", "--ignore-check", "Y"],
                (
                    {"name": "X", "conclusion": "FAILURE"},
                    {"name": "Y", "status": "QUEUED", "conclusion": None},
                ),
            ),
        )
        for flags, checks in cases:
            with self.subTest(flags=flags):
                with patch("pr_wait.parse_pr", return_value=("example", "repo", 42)), \
                        patch("pr_wait.fetch_pr", return_value=make_pr(check_runs=checks)), \
                        patch("sys.stdout", new_callable=io.StringIO) as stdout:
                    exit_code = pr_wait.main(["example/repo#42", "--once", *flags])
                self.assertEqual(exit_code, 0)
                lines = stdout.getvalue().splitlines()
                self.assertEqual(len(lines), 1)
                result = json.loads(lines[0])
                self.assertEqual((result["verdict"], result["exit"]), ("READY", 0))


class BoundaryRegressionTests(unittest.TestCase):
    def replay_once(self, pr):
        raw = json.dumps({"data": {"repository": {"pullRequest": pr}}})
        with patch("pr_wait._gh", return_value=raw), patch("sys.stdout", new_callable=io.StringIO) as stdout:
            code = pr_wait.main(["o/r#42", "--once"])
        result = json.loads(stdout.getvalue())
        self.assertEqual(result["exit"], code)
        return result

    def test_partial_rollup_cannot_report_ready_or_break_json_output(self):
        threads = make_pr()
        threads["reviewThreads"]["pageInfo"] = None
        checks = make_pr()
        checks["commits"]["nodes"][0]["commit"]["statusCheckRollup"]["contexts"]["pageInfo"] = None
        for pr in (threads, checks, make_pr(commits={"nodes": []}), make_pr(commits={"nodes": [{"commit": {}}]})):
            with self.subTest(pr=pr):
                result = self.replay_once(pr)
                self.assertEqual((result["verdict"], result["exit"]), ("QUERY_FAILED", 7))
        self.assertEqual(self.replay_once(make_pr(no_rollup=True))["verdict"], "READY")

    def test_malformed_check_source_is_a_query_error(self):
        for suite in (None, {}, {"app": {"id": []}, "workflowRun": None},
                      workflow_suite(workflow=None), workflow_suite(event=""),
                      workflow_suite(number=None), workflow_suite(attempt=True)):
            with self.subTest(suite=suite):
                result = self.replay_once(make_pr(check_runs=({"checkSuite": suite},)))
                self.assertEqual((result["verdict"], result["exit"]), ("QUERY_FAILED", 7))

    def test_once_rejects_malformed_check_contexts(self):
        run = {"__typename": "CheckRun", "status": "COMPLETED"}
        status = {"__typename": "StatusContext"}
        cases = (
            ({**run, "conclusion": "SUCCESS"}, "name"),
            ({**run, "name": "  ", "conclusion": "SUCCESS"}, "name"),
            ({**run, "name": 42, "conclusion": "SUCCESS"}, "name"),
            ({**run, "name": "build"}, "conclusion"),
            ({**run, "name": "build", "conclusion": None}, "conclusion"),
            ({**run, "name": "build", "conclusion": "UNRECOGNIZED"}, "conclusion"),
            ({**run, "name": "build", "conclusion": []}, "conclusion"),
            ({**run, "name": "build", "conclusion": "SUCCESS", "startedAt": 123}, "startedAt"),
            ({**status, "context": ["external"], "state": "SUCCESS"}, "context"),
            ({**status, "context": "external", "state": "UNKNOWN"}, "state"),
        )
        for check, key in cases:
            pr = make_pr(check_runs=({},))
            rollup = pr["commits"]["nodes"][0]["commit"]["statusCheckRollup"]
            rollup["contexts"]["nodes"].append(check)
            raw = json.dumps({"data": {"repository": {"pullRequest": pr}}})
            with self.subTest(check=check), patch("pr_wait._gh", return_value=raw), \
                    patch("sys.stdout", new_callable=io.StringIO) as stdout:
                code = pr_wait.main(["o/r#42", "--once"])
                result = json.loads(stdout.getvalue())
                self.assertEqual((result["verdict"], result["exit"], code), ("QUERY_FAILED", 7, 7))
                self.assertIn(key, result["reasons"][0])

    def test_no_query_after_the_deadline(self):
        clock = FakeClock()
        fetch = Mock(side_effect=[make_pr(mergeable="UNKNOWN"), make_pr()])
        verdict = pr_wait.wait(
            fetch, timeout_s=1, interval_s=30,
            sleep=clock.sleep, monotonic=clock.monotonic,
        )
        self.assertEqual((verdict.name, verdict.exit_code), ("TIMEOUT", 5))
        fetch.assert_called_once()

    def test_non_finite_or_negative_bounds_are_rejected(self):
        for flags in (["--timeout", "nan"], ["--timeout", "inf"], ["--interval", "-1"], ["--interval", "0"]):
            with self.subTest(flags=flags), patch("pr_wait.fetch_pr") as fetch, \
                    patch("sys.stderr", new_callable=io.StringIO), self.assertRaises(SystemExit):
                pr_wait.main(["o/r#1", *flags])
                fetch.assert_not_called()

    def test_non_ascii_digit_reference_is_query_failed(self):
        with patch("sys.stdout", new_callable=io.StringIO) as stdout:
            exit_code = pr_wait.main(["²", "--repo", "o/r", "--once"])
        self.assertEqual(exit_code, 7)
        self.assertEqual(json.loads(stdout.getvalue())["verdict"], "QUERY_FAILED")

    def test_malformed_pull_request_raises_query_error(self):
        partial = {"state": "OPEN", "reviewThreads": {"pageInfo": {"hasNextPage": False}, "nodes": []}}
        for pull_request in (partial, []):
            raw = json.dumps({"data": {"repository": {"pullRequest": pull_request}}})
            with self.subTest(pull_request=pull_request), patch("pr_wait._gh", return_value=raw):
                with self.assertRaises(pr_wait.QueryError):
                    pr_wait.fetch_pr(pr_wait.PrRef("o", "r", 1))

    def test_valid_check_runs_pass_the_boundary(self):
        for check, expected in (
            ({}, "READY"),
            ({"checkSuite": workflow_suite()}, "READY"),
            ({"conclusion": "SKIPPED"}, "READY"),
            ({"conclusion": "NEUTRAL"}, "READY"),
            ({"conclusion": "FAILURE"}, "CHECKS_FAILED"),
            ({"status": "QUEUED", "conclusion": None}, "PENDING"),
        ):
            pr = make_pr(check_runs=(check,), status_contexts=({},))
            raw = json.dumps({"data": {"repository": {"pullRequest": pr}}})
            with self.subTest(check=check), patch("pr_wait._gh", return_value=raw):
                pr = pr_wait.fetch_pr(pr_wait.PrRef("o", "r", 1))
                self.assertEqual(pr_wait.classify(pr).name, expected)


class SupersededRunTests(unittest.TestCase):
    def test_same_name_is_not_proof_of_a_rerun(self):
        failed = {"conclusion": "FAILURE", "startedAt": "2026-01-01T00:00:01Z"}
        passed = {"startedAt": "2026-01-01T00:00:02Z"}
        for first, second, expected in (
            (workflow_suite(), workflow_suite(event="push", number=2), "CHECKS_FAILED"),
            (workflow_suite(), workflow_suite(workflow="deploy", number=2), "CHECKS_FAILED"),
            (workflow_suite(), workflow_suite(), "CHECKS_FAILED"),
            ({"app": None, "workflowRun": None}, {"app": None, "workflowRun": None}, "CHECKS_FAILED"),
            (workflow_suite(), workflow_suite(attempt=2), "READY"),
            (workflow_suite(), workflow_suite(number=2), "READY"),
            ({"app": {"id": "a"}, "workflowRun": None},
             {"app": {"id": "b"}, "workflowRun": None}, "CHECKS_FAILED"),
        ):
            runs = ({**failed, "checkSuite": first}, {**passed, "checkSuite": second})
            for order in (runs, runs[::-1]):
                with self.subTest(runs=order):
                    pr = make_pr(check_runs=order, mergeStateStatus="UNSTABLE")
                    self.assertEqual(pr_wait.classify(pr).name, expected)

    def test_superseded_run_starting_late_cannot_hide_current_work(self):
        old = {"checkSuite": workflow_suite(), "startedAt": "2026-01-01T00:00:02Z"}
        current = {"checkSuite": workflow_suite(number=2), "startedAt": "2026-01-01T00:00:01Z"}
        for result, expected in (
            ({"conclusion": "FAILURE"}, "CHECKS_FAILED"),
            ({"status": "IN_PROGRESS", "conclusion": None}, "PENDING"),
        ):
            with self.subTest(result=result):
                pr = make_pr(check_runs=(old, {**current, **result}))
                self.assertEqual(pr_wait.classify(pr).name, expected)

    def test_a_cancelled_run_superseded_by_a_later_success_is_not_a_failure(self):
        pr = make_pr(check_runs=(
            {"name": "Judge line", "conclusion": "CANCELLED", "startedAt": "2026-10-17T02:37:48Z"},
            {"name": "Judge line", "conclusion": "SUCCESS", "startedAt": "2026-10-17T02:37:51Z"},
        ))
        self.assertEqual(pr_wait.classify(pr).name, "READY")

    def test_a_later_failure_still_fails(self):
        pr = make_pr(check_runs=(
            {"name": "Judge line", "conclusion": "SUCCESS", "startedAt": "2026-10-17T02:37:48Z"},
            {"name": "Judge line", "conclusion": "FAILURE", "startedAt": "2026-10-17T02:37:51Z"},
        ))
        self.assertEqual(pr_wait.classify(pr).name, "CHECKS_FAILED")

    def test_a_queued_rerun_without_start_time_keeps_the_pr_pending(self):
        pr = make_pr(check_runs=(
            {"name": "build", "conclusion": "FAILURE", "startedAt": "2026-10-17T02:37:48Z"},
            {"name": "build", "status": "QUEUED", "conclusion": None, "startedAt": None},
        ))
        self.assertEqual(pr_wait.classify(pr).name, "PENDING")


if __name__ == "__main__":
    unittest.main()
