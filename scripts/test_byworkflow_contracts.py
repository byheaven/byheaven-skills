"""Contract checks for byworkflow open-stage Grilling and internal markdown links."""
from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BYWORKFLOW = ROOT / "plugins" / "byworkflow"
MD_LINK = re.compile(r"\[[^\]]+\]\(([^)#]*)(?:#([^)]+))?\)")
HEADING = re.compile(r"^#{1,6}\s+(.+?)\s*$", re.M)


def slugify_heading(text: str) -> str:
    slug = re.sub(r"`([^`]*)`", r"\1", text)
    slug = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", slug)
    slug = slug.strip().lower()
    slug = re.sub(r"[^\w\s-]", "", slug)
    slug = slug.replace(" ", "-")
    return slug


class ByworkflowContractsTest(unittest.TestCase):
    def test_open_direction_entry_points_link_to_upfront_grill(self) -> None:
        targets = (
            BYWORKFLOW / "skills/experience-design/SKILL.md",
            BYWORKFLOW / "skills/task-owner/references/review-presentation.md",
            BYWORKFLOW / "skills/task-owner/references/production.md",
            BYWORKFLOW / "skills/manager/SKILL.md",
            BYWORKFLOW / "skills/manager/references/project.md",
        )
        for path in targets:
            text = path.read_text(encoding="utf-8")
            self.assertIn(
                "direction.md#grill",
                text,
                f"{path.relative_to(ROOT)} must preserve the upfront Grill link to direction.md#grill",
            )

    def test_dispatch_goal_lock_boundary_present(self) -> None:
        for rel in (
            "skills/task-owner/SKILL.md",
            "skills/task-owner/references/direction.md",
            "skills/task-owner/references/production.md",
            "skills/manager/SKILL.md",
        ):
            text = (BYWORKFLOW / rel).read_text(encoding="utf-8")
            self.assertIn("Goal: open (Grill first)", text, f"{rel} missing open-Goal dispatch tag")
            self.assertIn("Goal: locked", text, f"{rel} missing locked-Goal dispatch tag")

    def test_manager_links_to_task_owner_for_retained_work(self) -> None:
        manager = (BYWORKFLOW / "skills/manager/SKILL.md").read_text(encoding="utf-8")
        self.assertIn("../task-owner/SKILL.md", {path for path, _ in MD_LINK.findall(manager)})

    def test_dispatch_packet_authority_and_consumers(self) -> None:
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        production = production_path.read_text(encoding="utf-8")
        self.assertIn("4 raw slots", production)
        self.assertNotIn("GrillSummary", production)
        self.assertIn("### Dispatch packets", production)

        for consumer in (
            BYWORKFLOW / "agents/worker.md",
            BYWORKFLOW / "skills/manager/SKILL.md",
            BYWORKFLOW / "skills/task-owner/references/direction.md",
            BYWORKFLOW / "skills/experience-design/SKILL.md",
            BYWORKFLOW / "skills/task-owner/references/review-presentation.md",
        ):
            body = consumer.read_text(encoding="utf-8")
            resolved_links = {
                ((consumer.parent / raw_target).resolve() if raw_target else consumer.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(body)
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (production_path.resolve(), "topology"),
                resolved_links,
                f"{consumer.relative_to(ROOT)} must link to single-authority production.md#topology",
            )

        project = (BYWORKFLOW / "skills/manager/references/project.md").read_text(encoding="utf-8")
        self.assertIn("skips upfront user Grill", project)

    def test_pillar_sizing_and_state_matrix_contract(self) -> None:
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        production = production_path.read_text(encoding="utf-8")
        self.assertNotIn("3,000+", production)
        anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(production)}
        self.assertIn("state-matrix", anchors, "production.md must define the #state-matrix anchor")

        expected_links = (
            (BYWORKFLOW / "skills/task-owner/references/direction.md", production_path.resolve(), "state-matrix"),
            (production_path, production_path.resolve(), "state-matrix"),
            (BYWORKFLOW / "skills/qa/SKILL.md", production_path.resolve(), "state-matrix"),
        )
        for src, expected_target, expected_anchor in expected_links:
            body = src.read_text(encoding="utf-8")
            resolved_links = {
                ((src.parent / raw_target).resolve() if raw_target else src.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(body)
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (expected_target, expected_anchor),
                resolved_links,
                f"{src.relative_to(ROOT)} must link to {expected_target.relative_to(ROOT)}#{expected_anchor}",
            )

    def test_fresh_context_and_pre_code_red_team_anchors_wired(self) -> None:
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        production = production_path.read_text(encoding="utf-8")
        anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(production)}
        for required_anchor in ("fresh-execution-context", "pre-code-red-team"):
            self.assertIn(
                required_anchor,
                anchors,
                f"production.md must define the #{required_anchor} anchor",
            )

        expected_links = (
            (BYWORKFLOW / "skills/task-owner/SKILL.md", production_path.resolve(), "fresh-execution-context"),
            (BYWORKFLOW / "skills/task-owner/SKILL.md", production_path.resolve(), "pre-code-red-team"),
            (production_path, production_path.resolve(), "fresh-execution-context"),
            (production_path, production_path.resolve(), "pre-code-red-team"),
            (
                BYWORKFLOW / "skills/experience-design/SKILL.md",
                (BYWORKFLOW / "skills/qa/references/walkthrough.md").resolve(),
                "",
            ),
        )
        for src, expected_target, expected_anchor in expected_links:
            body = src.read_text(encoding="utf-8")
            resolved_links = {
                ((src.parent / raw_target).resolve() if raw_target else src.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(body)
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (expected_target, expected_anchor),
                resolved_links,
                f"{src.relative_to(ROOT)} must link to {expected_target.relative_to(ROOT)}#{expected_anchor}",
            )

    def test_high_signal_friction_and_draft_guard_contract(self) -> None:
        closure = (BYWORKFLOW / "skills/task-owner/references/closure.md").read_text(encoding="utf-8")
        manager = (BYWORKFLOW / "skills/manager/SKILL.md").read_text(encoding="utf-8")
        self.assertTrue(closure.startswith("# Followup closure\n"))
        self.assertEqual(closure.count("\n## Architecture impact\n"), 1)
        self.assertEqual(closure.count("\n## Followup routing\n"), 1)

        retro = closure.split("**Terminal micro-retro.**", 1)[1]
        self.assertIn("high-signal post-delivery friction", retro.lower())
        self.assertIn("post-delivery escape", retro.lower())
        self.assertIn("human revert", retro.lower())
        self.assertIn("confirmed cross-day rework", retro.lower())
        self.assertIn("diagnostic-only", retro.lower())
        self.assertNotIn("critical >= 1", retro)
        self.assertNotIn("high >= 5", retro)
        self.assertIn("self-improvement", retro.lower())

        after_delivery = manager.split("\n## After delivery\n", 1)[1]
        self.assertIn("high-signal post-delivery friction", after_delivery.lower())
        self.assertIn("post-delivery escape", after_delivery.lower())
        self.assertIn("human revert", after_delivery.lower())
        self.assertIn("confirmed cross-day rework", after_delivery.lower())
        self.assertNotIn("critical >= 1", after_delivery)
        self.assertNotIn("high >= 5", after_delivery)
        self.assertIn("non-self-improvement", after_delivery.lower())
        self.assertIn("autonomous improvement", after_delivery.lower())
        self.assertIn("DO NOT AUTO-MERGE", after_delivery)

    def test_anti_blanket_cap_and_convergence_qa_contract(self) -> None:
        wfa = (BYWORKFLOW / "skills/writing-for-agents/SKILL.md").read_text(encoding="utf-8")
        gov = (BYWORKFLOW / "skills/task-owner/references/governed-changes.md").read_text(encoding="utf-8")
        verifier = (BYWORKFLOW / "agents/verifier.md").read_text(encoding="utf-8")
        evidence = (BYWORKFLOW / "skills/task-owner/references/evidence.md").read_text(encoding="utf-8")

        for label, text in (("writing-for-agents", wfa), ("governed-changes", gov), ("verifier", verifier)):
            self.assertIn("static mechanical cap", text.lower(), f"{label} must guard against unapproved static mechanical caps")
            self.assertIn("shrink-only", text.lower(), f"{label} must cover prose shrink-only gates")
            self.assertIn("explicit user approval", text.lower(), f"{label} must require explicit user approval for new caps")
        self.assertIn("blocking finding", verifier.lower())

        self.assertIn("convergence-driven", evidence.lower())
        self.assertIn("stop-loss immediately", evidence.lower())
        self.assertNotIn("hard cap: 3", evidence.lower())
        self.assertNotIn("across two fixes", evidence.lower())

    def test_visual_checks_route_to_walkthrough_without_verifier_dispatch(self) -> None:
        skills = BYWORKFLOW / "skills"
        owner = skills / "task-owner/references/evidence.md"
        evidence = owner.read_text(encoding="utf-8")
        policy = evidence.partition("## Visual checks\n")[2].partition("\n## ")[0]
        walkthrough = skills / "qa/references/walkthrough.md"
        self.assertIn(("../../qa/references/walkthrough.md", ""), MD_LINK.findall(policy))
        for text in (policy, walkthrough.read_text(encoding="utf-8")):
            self.assertNotIn("verifier-dispatch", {anchor for _, anchor in MD_LINK.findall(text)})
        self.assertIn(("production.md", "pre-code-red-team"), MD_LINK.findall(evidence))
        self.assertIn(("evidence.md", "verifier-dispatch"),
                      MD_LINK.findall((owner.parent / "runtimes.md").read_text(encoding="utf-8")))
        for entry in ("task-owner/SKILL.md", "task-owner/references/review-presentation.md",
                      "experience-design/SKILL.md", "qa/SKILL.md", "qa/references/walkthrough.md"):
            path = skills / entry
            links = MD_LINK.findall(path.read_text(encoding="utf-8"))
            self.assertIn((owner.resolve(), "visual-checks"),
                          {((path.parent / target).resolve(), anchor) for target, anchor in links}, entry)

    def test_blocking_guard_checks_reach_the_same_acceptance_rule(self) -> None:
        evidence = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        for entry in ("skills/code-production/SKILL.md", "skills/qa/SKILL.md", "agents/verifier.md"):
            with self.subTest(entry=entry):
                path = BYWORKFLOW / entry
                links = MD_LINK.findall(path.read_text(encoding="utf-8"))
                self.assertIn(
                    (evidence.resolve(), "blocking-guards"),
                    {((path.parent / target).resolve(), anchor) for target, anchor in links},
                    f"{entry} must link to the blocking guard checks in {evidence.relative_to(ROOT)}",
                )

    def test_codebase_first_pruning_and_falsification_contracts(self) -> None:
        wfa_path = BYWORKFLOW / "skills/writing-for-agents/SKILL.md"
        wfa = wfa_path.read_text(encoding="utf-8")
        wfa_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(wfa)}
        self.assertIn("pruning", wfa_anchors)
        self.assertIn("references/prompt-audit.md", wfa)

        evidence_path = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        evidence = evidence_path.read_text(encoding="utf-8")
        evidence_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(evidence)}
        self.assertIn(
            "finding-filter-and-falsification",
            evidence_anchors,
            "evidence.md must host single-authority #finding-filter-and-falsification inside skills/",
        )

        # Ensure skills-installed consumers (including skills-only hosts) resolve the shared
        # falsification authority inside plugins/byworkflow/skills/ without escaping to agents/.
        skills_root = (BYWORKFLOW / "skills").resolve()
        for consumer in (
            evidence_path,
            BYWORKFLOW / "skills/qa/SKILL.md",
            BYWORKFLOW / "agents/verifier.md",
        ):
            body = consumer.read_text(encoding="utf-8")
            resolved_links = {
                ((consumer.parent / raw_target).resolve() if raw_target else consumer.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(body)
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (evidence_path.resolve(), "finding-filter-and-falsification"),
                resolved_links,
                f"{consumer.relative_to(ROOT)} must link to evidence.md#finding-filter-and-falsification",
            )
            if skills_root in consumer.resolve().parents:
                for target, _anchor in resolved_links:
                    if target == (BYWORKFLOW / "agents/verifier.md").resolve():
                        self.fail(
                            f"{consumer.relative_to(ROOT)} must not link outside skills/ to agents/verifier.md"
                        )

        verifier = (BYWORKFLOW / "agents/verifier.md").read_text(encoding="utf-8")
        verifier_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(verifier)}
        self.assertIn("checklist", verifier_anchors)
        self.assertIn("soundness--reality", verifier_anchors)
        self.assertIn("**Git history lens.**", verifier)
        verdict_block = re.search(
            r"^\*\*Verdict\.\*\*\n(.*?)(?=^#{1,6} |\Z)", verifier, re.MULTILINE | re.DOTALL
        )
        self.assertIsNotNone(verdict_block, "verifier.md must keep standalone **Verdict.** block")
        self.assertEqual(
            {"approve", "needs-attention", "recommend-cancel"},
            set(re.findall(r"^- `([a-z-]+)`: ", verdict_block.group(1), re.MULTILINE)),
        )

    def test_reader_upgrades_structural_links_and_sections(self) -> None:
        exp_path = BYWORKFLOW / "skills/experience-design/SKILL.md"
        ui_research_path = BYWORKFLOW / "skills/experience-design/references/ui-research.md"
        self.assertTrue(ui_research_path.exists(), "experience-design/references/ui-research.md must exist")

        exp_links = {
            ((exp_path.parent / raw_target).resolve() if raw_target else exp_path.resolve(), anchor)
            for raw_target, anchor in MD_LINK.findall(exp_path.read_text(encoding="utf-8"))
            if not raw_target.startswith(("http://", "https://", "mailto:"))
        }
        self.assertIn(
            (ui_research_path.resolve(), ""),
            exp_links,
            "experience-design/SKILL.md must link to references/ui-research.md",
        )

        qa_anchors = {
            slugify_heading(m.group(1))
            for m in HEADING.finditer((BYWORKFLOW / "skills/qa/SKILL.md").read_text(encoding="utf-8"))
        }
        self.assertIn("codifying-e2e-journeys", qa_anchors)

        remediation_path = BYWORKFLOW / "skills/docs-audit/references/remediation.md"
        wfa_path = (BYWORKFLOW / "skills/writing-for-agents/SKILL.md").resolve()
        rem_links = {
            ((remediation_path.parent / raw_target).resolve() if raw_target else remediation_path.resolve(), anchor)
            for raw_target, anchor in MD_LINK.findall(remediation_path.read_text(encoding="utf-8"))
            if not raw_target.startswith(("http://", "https://", "mailto:"))
        }
        self.assertIn((wfa_path, "pruning"), rem_links)
        self.assertIn((wfa_path, "leading-words"), rem_links)

    def test_record_only_undo_and_inline_derivation_option_contract(self) -> None:
        task_owner = (BYWORKFLOW / "skills/task-owner/SKILL.md").read_text(encoding="utf-8")
        manager = (BYWORKFLOW / "skills/manager/SKILL.md").read_text(encoding="utf-8")
        direction = (BYWORKFLOW / "skills/task-owner/references/direction.md").read_text(encoding="utf-8")

        self.assertIn("reversible undo steps in records", task_owner)
        self.assertNotIn("gaps, and undo in plain words", task_owner)
        self.assertIn("reversible undo steps in records", manager)
        self.assertNotIn("risks, unknowns, and undo in plain words", manager)
        self.assertIn("inside the main direction question—never as a separate standalone question", direction)

    def test_inbox_first_self_contained_delivery_contract(self) -> None:
        task_owner = (BYWORKFLOW / "skills/task-owner/SKILL.md").read_text(encoding="utf-8")
        manager = (BYWORKFLOW / "skills/manager/SKILL.md").read_text(encoding="utf-8")

        closure_section = task_owner.split("\n## Records and closure\n", 1)[1].split("\n## Checklist\n", 1)[0].lower()
        after_delivery = manager.split("\n## After delivery\n", 1)[1].lower()

        for label, section in (("task-owner closure", closure_section), ("manager after delivery", after_delivery)):
            self.assertIn("self-contained primary delivery", section, f"{label} must mandate self-contained primary delivery")
            self.assertIn("not linked report files", section, f"{label} must assume the user does not open linked report files")
            self.assertIn("decision-shaping conclusion", section, f"{label} must inline decision-shaping conclusions")
            self.assertIn("counterexample", section, f"{label} must inline key figures or counterexamples")
            self.assertIn("decision cards", section, f"{label} must cover interactive decision cards alongside replies")
            self.assertIn("backing evidence archive", section, f"{label} must treat linked report files as backing evidence archives only")
            self.assertIn("never hiding", section, f"{label} must forbid hiding conclusions or open choices behind file links")

    def test_architecture_refactor_before_after_visual_contract(self) -> None:
        review_path = BYWORKFLOW / "skills/task-owner/references/review-presentation.md"
        audit_path = BYWORKFLOW / "skills/codebase-audit/SKILL.md"
        review = review_path.read_text(encoding="utf-8")
        audit = audit_path.read_text(encoding="utf-8")

        self.assertIn("before-vs-after", review.lower())
        self.assertIn("cross-module refactor", review.lower())
        self.assertIn("not small fixes or routine edits", review.lower())
        self.assertIn("raw `<svg>`", review.lower())

        audit_links = {
            ((audit_path.parent / raw_target).resolve() if raw_target else audit_path.resolve(), anchor)
            for raw_target, anchor in MD_LINK.findall(audit)
            if not raw_target.startswith(("http://", "https://", "mailto:"))
        }
        self.assertIn(
            (review_path.resolve(), "presentation-contract"),
            audit_links,
            "codebase-audit/SKILL.md must link to review-presentation.md#presentation-contract",
        )
        self.assertIn("skip for small fixes or routine edits", audit.lower())

    def test_visual_first_subtractive_critique_and_precode_artboard_contracts(self) -> None:
        exp_path = BYWORKFLOW / "skills/experience-design/SKILL.md"
        red_lines_path = BYWORKFLOW / "skills/experience-design/references/red-lines.md"
        walkthrough_path = BYWORKFLOW / "skills/qa/references/walkthrough.md"
        review_path = BYWORKFLOW / "skills/task-owner/references/review-presentation.md"
        direction_path = BYWORKFLOW / "skills/task-owner/references/direction.md"
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"

        exp = exp_path.read_text(encoding="utf-8")
        walkthrough = walkthrough_path.read_text(encoding="utf-8")
        red_lines = red_lines_path.read_text(encoding="utf-8")
        review = review_path.read_text(encoding="utf-8")
        direction = direction_path.read_text(encoding="utf-8")
        production = production_path.read_text(encoding="utf-8")

        walkthrough_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(walkthrough)}
        self.assertIn("subtractive-critique", walkthrough_anchors)
        self.assertIn("never a bare text-only copy list", exp.lower())
        self.assertIn("never a bare text-only copy list", review.lower())
        self.assertIn("disclaimer footnotes", red_lines.lower())
        self.assertIn("modals, button counts", direction.lower())
        self.assertIn("never by injecting disclaimer copy", production.lower())

        for consumer in (exp_path, review_path):
            resolved_links = {
                ((consumer.parent / raw_target).resolve() if raw_target else consumer.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(consumer.read_text(encoding="utf-8"))
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (walkthrough_path.resolve(), "subtractive-critique"),
                resolved_links,
                f"{consumer.relative_to(ROOT)} must link to walkthrough.md#subtractive-critique",
            )

    def test_stage1_unshackled_from_image_gen_ban_and_fixed_recipes(self) -> None:
        review = (BYWORKFLOW / "skills/task-owner/references/review-presentation.md").read_text(encoding="utf-8")
        language = (BYWORKFLOW / "skills/experience-design/references/language.md").read_text(encoding="utf-8")
        evidence = (BYWORKFLOW / "skills/task-owner/references/evidence.md").read_text(encoding="utf-8")
        verifier = (BYWORKFLOW / "agents/verifier.md").read_text(encoding="utf-8")

        self.assertNotIn("no image-gen", review.lower())
        self.assertNotIn("across every family", review.lower())
        self.assertIn("1–3 independent candidates", review)
        self.assertNotIn("two to four characters", language.lower())
        self.assertNotIn("1.6 to 1.8", language)
        self.assertIn("rather than filling a mandatory per-dimension scorecard table", evidence.lower())
        self.assertIn("skip multi-row boilerplate scorecards", verifier.lower())

    def test_qa_report_aligned_with_three_state_single_line_verdict(self) -> None:
        evidence_path = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        verifier_path = BYWORKFLOW / "agents/verifier.md"
        report_path = BYWORKFLOW / "skills/qa/references/report.md"

        evidence = evidence_path.read_text(encoding="utf-8")
        verifier = verifier_path.read_text(encoding="utf-8")
        report = report_path.read_text(encoding="utf-8")

        for state in ("`MEETS BAR`", "`BELOW BAR`", "`UNVERIFIED`"):
            self.assertIn(state, evidence)
            self.assertIn(state, verifier)
            self.assertIn(state, report)
        self.assertNotIn("- `N/A`:", evidence)

        report_links = {
            ((report_path.parent / raw_target).resolve() if raw_target else report_path.resolve(), anchor)
            for raw_target, anchor in MD_LINK.findall(report)
            if not raw_target.startswith(("http://", "https://", "mailto:"))
        }
        self.assertIn(
            (evidence_path.resolve(), "highest-standard-bar"),
            report_links,
            "qa/references/report.md must link to evidence.md#highest-standard-bar",
        )

        self.assertIn("one concise **highest-standard verdict** line", report.lower())
        self.assertIn("blocking gaps or unverified dimensions", report.lower())
        self.assertIn("skip per-dimension scorecard tables", report.lower())
        self.assertNotIn("four verdict states", report.lower())
        self.assertNotIn("scoring every applicable dimension", report.lower())
        self.assertNotIn("highest-standard judgment", report.lower())
        self.assertNotIn("`N/A`", report)
        self.assertIn("real PASS", report)
        self.assertIn("stand-in PASS", report)
        self.assertIn("executor_fallback", report)
        self.assertIn("2. **Items**:", report)

    def test_dynamic_backpressure_rebound_and_surplus_contracts(self) -> None:
        manager_path = BYWORKFLOW / "skills/manager/SKILL.md"
        project_path = BYWORKFLOW / "skills/manager/references/project.md"
        retired_surplus_path = BYWORKFLOW / "skills/manager/references/surplus-quota.md"
        surplus_path = BYWORKFLOW / "skills/surplus-quota/SKILL.md"
        surplus_openai_path = BYWORKFLOW / "skills/surplus-quota/agents/openai.yaml"
        codebase_pb_path = BYWORKFLOW / "skills/surplus-quota/references/codebase-playbooks.md"
        evals_pb_path = BYWORKFLOW / "skills/surplus-quota/references/evals-and-workflow.md"
        research_pb_path = BYWORKFLOW / "skills/surplus-quota/references/research-and-knowledge.md"

        self.assertFalse(
            retired_surplus_path.exists(),
            "manager/references/surplus-quota.md must stay retired in favor of single-authority skills/surplus-quota/SKILL.md",
        )
        for required in (
            surplus_path,
            surplus_openai_path,
            codebase_pb_path,
            evals_pb_path,
            research_pb_path,
        ):
            self.assertTrue(required.exists(), f"missing surplus-quota file: {required.relative_to(ROOT)}")

        manager = manager_path.read_text(encoding="utf-8")
        surplus = surplus_path.read_text(encoding="utf-8")
        project = project_path.read_text(encoding="utf-8")
        openai_yaml = surplus_openai_path.read_text(encoding="utf-8")

        self.assertIn("allow_implicit_invocation: true", openai_yaml)
        self.assertNotIn("at most five active tasks", manager.lower())
        self.assertIn("objective physical and engineering backpressure", manager.lower())
        self.assertNotIn("2–3 concurrent tracks", surplus.lower())
        self.assertNotIn("4–5 concurrent tracks", surplus.lower())
        self.assertIn("confirmed quota rebound", surplus.lower())
        self.assertIn("expiring free bonus credits", surplus.lower())
        self.assertIn("pool-affinity verification", surplus.lower())
        self.assertIn("rolling-weekly pool", surplus.lower())
        self.assertIn("never send dummy ping", surplus.lower())
        self.assertIn("95% or more", surplus.lower())
        self.assertIn("98% or more", surplus.lower())
        self.assertIn("zone 1", surplus.lower())
        self.assertIn("zone 2", surplus.lower())
        self.assertIn("zone 3", surplus.lower())
        self.assertIn("automatic regression circuit breaker", surplus.lower())
        self.assertIn("durable record", surplus.lower())
        self.assertIn("act-first, report-after limits", surplus.lower())
        self.assertIn("caller-prover", surplus.lower())

        for consumer in (manager_path, project_path):
            resolved_links = {
                ((consumer.parent / raw_target).resolve() if raw_target else consumer.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(consumer.read_text(encoding="utf-8"))
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (surplus_path.resolve(), ""),
                resolved_links,
                f"{consumer.relative_to(ROOT)} must link to single-authority skills/surplus-quota/SKILL.md",
            )

        surplus_links = {
            ((surplus_path.parent / raw_target).resolve() if raw_target else surplus_path.resolve(), anchor)
            for raw_target, anchor in MD_LINK.findall(surplus)
            if not raw_target.startswith(("http://", "https://", "mailto:"))
        }
        self.assertIn(
            ((BYWORKFLOW / "skills/task-owner/references/repo-integration.md").resolve(), "merge-authorization"),
            surplus_links,
            "surplus-quota/SKILL.md must link Zone 1 merges to repo-integration.md#merge-authorization",
        )
        for ref_path in (codebase_pb_path, evals_pb_path, research_pb_path):
            self.assertIn(
                (ref_path.resolve(), ""),
                surplus_links,
                f"surplus-quota/SKILL.md must link to {ref_path.relative_to(ROOT)}",
            )

    def test_cross_scenario_exploration_single_owner_and_surplus_f03_b04_contracts(self) -> None:
        exploration_path = BYWORKFLOW / "skills/task-owner/references/exploration.md"
        task_owner_path = BYWORKFLOW / "skills/task-owner/SKILL.md"
        direction_path = BYWORKFLOW / "skills/task-owner/references/direction.md"
        manager_path = BYWORKFLOW / "skills/manager/SKILL.md"
        project_path = BYWORKFLOW / "skills/manager/references/project.md"
        surplus_path = BYWORKFLOW / "skills/surplus-quota/SKILL.md"
        codebase_pb_path = BYWORKFLOW / "skills/surplus-quota/references/codebase-playbooks.md"
        evals_pb_path = BYWORKFLOW / "skills/surplus-quota/references/evals-and-workflow.md"
        research_pb_path = BYWORKFLOW / "skills/surplus-quota/references/research-and-knowledge.md"
        wfa_path = BYWORKFLOW / "skills/writing-for-agents/SKILL.md"
        gov_path = BYWORKFLOW / "skills/task-owner/references/governed-changes.md"

        self.assertTrue(exploration_path.exists(), "missing shared exploration authority")
        exploration = exploration_path.read_text(encoding="utf-8")
        exploration_anchors = {
            slugify_heading(m.group(1))
            for m in re.finditer(r"^#{1,6}\s+(.+)$", exploration, flags=re.M)
        }
        for required_anchor in (
            "clean-room-upstream-discovery",
            "reference-checks-and-triage",
            "domain-scoped-boldness-and-noise-only-brake",
        ):
            self.assertIn(required_anchor, exploration_anchors, f"exploration.md missing #{required_anchor}")

        self.assertIn(("evidence.md", "owner-acceptance"), MD_LINK.findall(exploration))
        for playbook in (codebase_pb_path, evals_pb_path, research_pb_path):
            self.assertIn(
                ("../../task-owner/references/exploration.md", "reference-checks-and-triage"),
                MD_LINK.findall(playbook.read_text(encoding="utf-8")),
                playbook.name,
            )

        for consumer in (
            task_owner_path,
            direction_path,
            manager_path,
            project_path,
            surplus_path,
            codebase_pb_path,
            evals_pb_path,
            research_pb_path,
        ):
            resolved_targets = {
                ((consumer.parent / raw_target).resolve() if raw_target else consumer.resolve())
                for raw_target, _ in MD_LINK.findall(consumer.read_text(encoding="utf-8"))
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                exploration_path.resolve(),
                resolved_targets,
                f"{consumer.relative_to(ROOT)} must link to single-owner task-owner/references/exploration.md",
            )

        surplus = surplus_path.read_text(encoding="utf-8")
        surplus_lower = surplus.lower()

        # Barbell allocation: high-convexity offensive primary, narrowed signal-gated defensive end,
        # and strict preservation of Zone 2 / Zone 3 authority boundaries.
        self.assertIn("barbell", surplus_lower)
        self.assertIn("high-convexity", surplus_lower)
        self.assertIn("offensive", surplus_lower)
        self.assertIn("defensive", surplus_lower)
        self.assertIn("p0/p1", surplus_lower)
        self.assertIn("filler patrol", surplus_lower)

        # Expiring-surplus pumping is gated by objective backpressure (not host/pool idle or zero active workers,
        # and decoupled from resident Manager control-plane state), while rolling-weekly keeps the cross-host
        # active-session guard strictly for first-session natural ignition.
        for retired in (
            "while the host is genuinely idle",
            "is genuinely idle across hosts",
            "idle expiring-surplus",
            "exempt from the normal pool idle interval",
            "staying silent while active",
            "abundant positive balance",
            "never suppress",
            "never block",
        ):
            self.assertNotIn(retired, surplus_lower, f"surplus-quota must not revive retired wording `{retired}`")
        manager_lower = manager_path.read_text(encoding="utf-8").lower()
        self.assertNotIn("idle expiring-surplus", manager_lower)
        self.assertIn("expiring-surplus wakeup", manager_lower)
        self.assertIn("rolling-weekly ignition wakeup", manager_lower)

        expiring_bullet = surplus_lower.split("**expiring-surplus pumping", 1)[1].split(
            "**rolling-weekly first-session wakeup", 1
        )[0]
        rolling_bullet = surplus_lower.split("**rolling-weekly first-session wakeup", 1)[1].split("\n- ", 1)[0]

        for required in (
            "evaluates eligibility and issues one crash-safe deduplicated wakeup",
            "even while workers are already active on that account and model pool",
            "decoupled from resident manager control-plane state",
            "without requiring zero active workers or a pool-idle interval",
            "live host hardware headroom",
            "recovery readiness",
            "short-window headroom below its cutoff",
            "weekly usage below the expiring [stop threshold](#observable-stop)",
            "fresh authorized positive bonus balance",
            "open quality brake",
            "per-pool and per-target cooldowns",
            "persistent adaptive backoff",
            "staying silent during cooldown/backoff or once headroom drops below threshold",
        ):
            self.assertIn(required, expiring_bullet, f"expiring-surplus bullet missing `{required}`")
        self.assertNotIn("may issue one", expiring_bullet)
        self.assertNotIn("no active session already using", expiring_bullet)

        for required in (
            "evaluates eligibility and issues one crash-safe deduplicated wakeup only when",
            "objective host hardware headroom",
            "recovery readiness",
            "short-window headroom below its cutoff",
            "open quality brake",
            "per-pool/target cooldowns and persistent adaptive backoff",
            "no active session already using that account and model pool across hosts",
            "unknown or unmapped account aliases as shared",
            "staying silent once any session uses that pool",
        ):
            self.assertIn(required, rolling_bullet, f"rolling-weekly bullet missing `{required}`")

        # Observable stop thresholds stay pinned per window class (95% short-window, 95% normal weekly, 98% expiring).
        stop_section = surplus_lower.split("### observable stop\n", 1)[1].split("\n## ", 1)[0]
        self.assertRegex(stop_section, r"- \*\*short session windows[^:\n]*:\*\* \*\*95% or more of the shorter session window used\*\*")
        self.assertRegex(stop_section, r"- \*\*normal weekly windows:\*\* \*\*95% or more of the included weekly allowance used")
        self.assertRegex(stop_section, r"- \*\*expiring weekly windows\*\*[^:\n]*: \*\*98% or more of the included weekly allowance used")

        # B04: independent short-window hard cutoff alongside 95% normal / 98% expiring weekly thresholds.
        self.assertIn("short-window cutoff", surplus_lower)
        self.assertIn("shorter session window used", surplus_lower)

        # B03 hard floor: expiring_free admission contract semantics remain unchanged.
        self.assertIn("bound to the slot's account identity and optional expiry", surplus)
        self.assertIn(
            "explicitly attested as expiring free credits, unrevoked, unexpired, account-matched",
            surplus,
        )

        # Structural reachability between governed-changes.md and writing-for-agents/SKILL.md#pruning.
        gov_links = {
            ((gov_path.parent / raw_target).resolve() if raw_target else gov_path.resolve(), anchor)
            for raw_target, anchor in MD_LINK.findall(gov_path.read_text(encoding="utf-8"))
            if not raw_target.startswith(("http://", "https://", "mailto:"))
        }
        self.assertIn(
            (wfa_path.resolve(), "pruning"),
            gov_links,
            "governed-changes.md must link to writing-for-agents/SKILL.md#pruning",
        )

    def test_surplus_code_verification_starts_with_an_invariant(self) -> None:
        skill = BYWORKFLOW / "skills/surplus-quota"
        playbook = "references/codebase-playbooks.md"
        anchor = "2-invariant-first-verification"
        entry = (skill / "SKILL.md").read_text(encoding="utf-8")
        sections = {}
        for section in re.split(r"^## ", (skill / playbook).read_text(encoding="utf-8"), flags=re.M)[1:]:
            heading, _, body = section.partition("\n")
            sections[slugify_heading(heading)] = body.lower()

        with self.subTest(route=playbook):
            self.assertIn((playbook, anchor), MD_LINK.findall(entry))
            self.assertIn("local deterministic", entry.lower())
        with self.subTest(section=anchor):
            self.assertIn(anchor, sections, f"missing {playbook}#{anchor}")
            verification = sections[anchor]
            self.assertRegex(
                verification,
                r"(?s)\bmodel\b.*?\binvariants\b.*?\blocal deterministic engines\b"
                r".*?\breplay\b.*?\bred to green\b.*?\bci\b",
            )
            for term in (
                "state machine", "truth table", "recovery", "property-based",
                "sampling", "exhaustive", "mutation testing", "static analysis",
                "secret scanning", "counterexample", "seed", "strict types",
                "controlled interleaving", "await", "existing suite", "normal case",
            ):
                self.assertRegex(verification, rf"\b{term}\b")

        legacy = re.compile(
            r"\b(?:bugs?|security|risk|bypass|fault[- ]injection)[ -]+hunt(?:s|ing|ers?)?\b", re.I
        )
        for path in sorted(skill.rglob("*.md")):
            with self.subTest(path=path.relative_to(ROOT)):
                body = " ".join(path.read_text(encoding="utf-8").split())
                self.assertEqual(legacy.findall(body), [], "use invariant-first verification")

    def test_surplus_quota_frontmatter_includes_chinese_trigger_alias(self) -> None:
        surplus_text = (BYWORKFLOW / "skills/surplus-quota/SKILL.md").read_text(encoding="utf-8")
        frontmatter = re.match(r"^---\r?\n((?:[^\n]*\n)*?)---\r?\n", surplus_text)
        self.assertIsNotNone(frontmatter, "surplus-quota/SKILL.md must carry YAML frontmatter")
        desc_line = next(
            (line for line in frontmatter.group(1).splitlines() if line.startswith("description:")),
            "",
        )
        self.assertIn("(alias: 余量冲刺)", desc_line)

    def test_experience_design_c9_privacy_layering_and_motion_gate_contracts(self) -> None:
        exp = (BYWORKFLOW / "skills/experience-design/SKILL.md").read_text(encoding="utf-8").lower()
        red_lines = (BYWORKFLOW / "skills/experience-design/references/red-lines.md").read_text(encoding="utf-8").lower()
        walkthrough = (BYWORKFLOW / "skills/qa/references/walkthrough.md").read_text(encoding="utf-8").lower()

        # C9 three-tier privacy/explanation layering & persistent error/irreversible facts
        self.assertIn("policy rules", exp)
        self.assertIn("dedicated privacy/settings screens, and `/privacy`", exp)
        self.assertIn("never in main-flow bubbles, card subtitles, popups, or button footnotes", exp)
        self.assertIn("hidden by default and appear in place on explicit tap/expand without auto-dismissing", exp)
        self.assertIn("auto-dismissing hints are strictly limited to harmless, zero-consequence confirmations", exp)
        self.assertIn("error recovery, irreversible deletion, real charges, and pre-permission facts stay brief and persistent in place", exp)

        # Shipped-product friction-backed structure vs live-gated pure motion/tactile polish
        self.assertIn("concrete user friction", exp)
        self.assertIn("never novelty for its own sake", exp)
        self.assertIn("no upfront utilitarian proof", exp)
        self.assertIn("real device or live rendered surface", exp)
        self.assertIn("`reduced-motion`", exp)
        self.assertIn("zero regret or anxiety", exp)

        # Backing enforcement in red-lines and QA walkthrough
        self.assertIn("dedicated privacy settings, and policy pages", red_lines)
        self.assertIn("main-flow privacy or disclaimer leakage", walkthrough)
        self.assertIn("misused ephemeral feedback", walkthrough)

    def test_native_worker_authority_and_isolation_routes(self) -> None:
        owner = BYWORKFLOW / "skills/task-owner"
        role = (owner / "SKILL.md").read_text(encoding="utf-8").lower()
        production = (owner / "references/production.md").read_text(encoding="utf-8").lower()
        topology = production.partition("## topology\n")[2].partition("\n## ")[0]
        grant = next((p for p in role.partition("\n## ")[0].split("\n\n") if "native subagent" in p), "")
        self.assertRegex(grant, r"\bauthoriz(?:e[ds]?|ation)\b")
        self.assertIn(("references/production.md", "topology"), MD_LINK.findall(grant))
        self.assertRegex(grant, r"\b(three|3)\b")
        for cue in ("independent", "read-only", "disjoint", "interface", "parallel", "serial"):
            self.assertIn(cue, grant)
        self.assertIn(("", "dispatch-packets"), MD_LINK.findall(topology))
        self.assertIn(("repo-integration.md", "applicability-and-boundary"), MD_LINK.findall(topology))
        reuse = next((p for p in topology.split("\n\n") if "prompt-cache" in p), "")
        self.assertIn(("evidence.md", "verifier-dispatch"), MD_LINK.findall(reuse))
        for cue in ("clean read-only", "same target", "same evidence", "independent judges", "fresh"):
            self.assertIn(cue, reuse)
        evidence = (owner / "references/evidence.md").read_text(encoding="utf-8")
        self.assertIn("prompt-cache reuse never waives fresh-context isolation", evidence.lower())

    def test_cross_agent_dispatch_hygiene_triad_and_anti_bloat_contracts(self) -> None:
        direction_path = BYWORKFLOW / "skills/task-owner/references/direction.md"
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        evidence_path = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        verifier_path = BYWORKFLOW / "agents/verifier.md"
        worker_path = BYWORKFLOW / "agents/worker.md"
        task_owner_path = BYWORKFLOW / "skills/task-owner/SKILL.md"
        manager_path = BYWORKFLOW / "skills/manager/SKILL.md"
        qa_path = BYWORKFLOW / "skills/qa/SKILL.md"

        direction = direction_path.read_text(encoding="utf-8")
        production = production_path.read_text(encoding="utf-8")
        evidence = evidence_path.read_text(encoding="utf-8")
        verifier = verifier_path.read_text(encoding="utf-8")
        worker = worker_path.read_text(encoding="utf-8")
        task_owner = task_owner_path.read_text(encoding="utf-8")
        manager = manager_path.read_text(encoding="utf-8")

        def resolved_links(src: Path) -> set[tuple[Path, str]]:
            return {
                ((src.parent / t).resolve() if t else src.resolve(), a)
                for t, a in MD_LINK.findall(src.read_text(encoding="utf-8"))
                if not t.startswith(("http://", "https://", "mailto:"))
            }

        # Category 2: Single-authority dispatch-packet guards in production.md + pointers from consumers
        prod_low = production.lower()
        for cue in (
            "hard field separation",
            "verbatim user words",
            "active concurrent writers",
            "investigation starting points",
            "zero examples on any open dimension",
            "first-step receipt check",
            "unattributed examples",
        ):
            self.assertIn(cue, prod_low, f"production.md missing canonical dispatch-packet clause: {cue}")
        self.assertIn((production_path.resolve(), "dispatch-packets"), resolved_links(direction_path))
        self.assertIn((production_path.resolve(), "topology"), resolved_links(manager_path))
        self.assertIn("unattributed examples", worker.lower())

        # Category 2: Zero-spoiler review envelope & scoped auth/state-write triad
        self.assertIn("zero-spoiler review envelope", evidence.lower())
        self.assertIn("zero-spoiler review envelope", verifier.lower())
        self.assertIn("brand or identity", verifier.lower())

        evidence_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(evidence)}
        self.assertIn("auth-and-state-write-triad", evidence_anchors)
        triad_block = evidence.partition("### Auth and state-write triad\n")[2].partition("\n### ")[0].lower()
        for cue in (
            "access-controlled state-writing",
            "unauthorized",
            "authenticated positive",
            "persistence readback",
            "unauthenticated or local-only",
            "`unverified`",
        ):
            self.assertIn(cue, triad_block)
        for consumer_path in (verifier_path, qa_path):
            self.assertIn(
                (evidence_path.resolve(), "auth-and-state-write-triad"),
                resolved_links(consumer_path),
                f"{consumer_path.relative_to(ROOT)} must link to evidence.md#auth-and-state-write-triad",
            )

        # Category 3: Single-authority lifecycle & receipt hygiene + consumer links
        self.assertIn("polling status or activity in a loop", prod_low)
        self.assertIn("never reuse an existing hot session across independent prs", prod_low)
        self.assertIn("confirmable interrupt", prod_low)
        self.assertIn("fresh session for any new independent pr", manager.lower())
        self.assertIn((production_path.resolve(), "re-evaluation"), resolved_links(manager_path))
        self.assertIn(
            "publish the user-visible final answer before sending any internal completion receipt",
            task_owner.lower(),
        )

        # Category 4: Anti-bloat & proportional verification (single owners + pointers + zero mechanical caps)
        self.assertIn("credible harm and recoverability", direction.lower())
        self.assertIn("one-step-reversible routine maintenance", direction.lower())
        self.assertIn((direction_path.resolve(), "intent"), resolved_links(manager_path))
        self.assertIn("simplest sufficient means", task_owner.lower())
        self.assertIn((task_owner_path.resolve(), "records-and-closure"), resolved_links(evidence_path))
        self.assertIn((task_owner_path.resolve(), "records-and-closure"), resolved_links(manager_path))
        self.assertIn("outside user or quota stops, red-line breaches, or premise invalidation", manager.lower())
        self.assertIn("never on elapsed wall-clock duration", manager.lower())

        # Guard against accidentally introducing static mechanical duration/word/line/step caps
        mech_cap_re = re.compile(
            r"\b(?:max|at most|no more than|within)\s+\d+\s+(?:minutes?|mins?|seconds?|words?|lines?|steps?|chars?|characters?)\b",
            re.I,
        )
        for label, text in (
            ("direction.md", direction),
            ("production.md", production),
            ("evidence.md", evidence),
            ("closure.md", (BYWORKFLOW / "skills/task-owner/references/closure.md").read_text(encoding="utf-8")),
            ("repo-integration.md", (BYWORKFLOW / "skills/task-owner/references/repo-integration.md").read_text(encoding="utf-8")),
            ("manager/SKILL.md", manager),
            ("manager/references/project.md", (BYWORKFLOW / "skills/manager/references/project.md").read_text(encoding="utf-8")),
            ("task-owner/SKILL.md", task_owner),
            ("agents/worker.md", worker),
        ):
            self.assertEqual(mech_cap_re.findall(text), [], f"{label} must not introduce static mechanical caps")

    def test_mission_type_dispatch_boundary_links_and_single_authority(self) -> None:
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        direction_path = BYWORKFLOW / "skills/task-owner/references/direction.md"
        manager_path = BYWORKFLOW / "skills/manager/SKILL.md"
        task_owner_path = BYWORKFLOW / "skills/task-owner/SKILL.md"
        worker_path = BYWORKFLOW / "agents/worker.md"

        production = production_path.read_text(encoding="utf-8")
        manager = manager_path.read_text(encoding="utf-8")

        def resolved_links(src: Path) -> set[tuple[Path, str]]:
            return {
                ((src.parent / t).resolve() if t else src.resolve(), a)
                for t, a in MD_LINK.findall(src.read_text(encoding="utf-8"))
                if not t.startswith(("http://", "https://", "mailto:"))
            }

        anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(production)}
        self.assertIn("dispatch-packets", anchors, "production.md must define the #dispatch-packets anchor")

        # Single-authority wiring: every dispatch consumer links directly to production.md#dispatch-packets
        for consumer_path in (manager_path, direction_path, task_owner_path, worker_path):
            self.assertIn(
                (production_path.resolve(), "dispatch-packets"),
                resolved_links(consumer_path),
                f"{consumer_path.relative_to(ROOT)} must link to production.md#dispatch-packets",
            )

        # Retired phrase that previously invited Managers to author granular acceptance checklists
        self.assertNotIn("dispatched acceptance", manager.lower())

    def test_grill_empty_frontier_executes_without_redundant_goal_recap(self) -> None:
        direction = (BYWORKFLOW / "skills/task-owner/references/direction.md").read_text(encoding="utf-8")
        grilling = (BYWORKFLOW / "skills/grilling/SKILL.md").read_text(encoding="utf-8")
        for doc_name, text in (("direction.md", direction), ("grilling/SKILL.md", grilling)):
            self.assertIn("without a separate Goal-recap confirmation round", text, f"{doc_name} missing skip-recap clause")
            self.assertIn("effective action request", text, f"{doc_name} must scope direct execution to effective action requests")
        self.assertNotIn("Is this the outcome you want this task to deliver?", direction)

    def test_agent_invoked_protocol_acceptance_contract(self) -> None:
        evidence_path = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        qa_path = BYWORKFLOW / "skills/qa/SKILL.md"
        verifier_path = BYWORKFLOW / "agents/verifier.md"

        evidence = evidence_path.read_text(encoding="utf-8")
        anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(evidence)}
        self.assertIn("agent-invoked-protocols", anchors)

        section = evidence.partition("### Agent-invoked protocols\n")[2].partition("\n## ")[0].lower()
        for cue in (
            "server-side safe defaults",
            "discovery surface",
            "competing rules",
            "paired cold real-model probe",
            "natural positive scenario",
            "negative abstention control",
            "never a hard pass-rate target",
            "legacy fallbacks can be retired",
        ):
            self.assertIn(cue, section, f"evidence.md#agent-invoked-protocols missing clause: {cue}")

        for consumer_path in (qa_path, verifier_path):
            resolved_links = {
                ((consumer_path.parent / raw_target).resolve() if raw_target else consumer_path.resolve(), anchor)
                for raw_target, anchor in MD_LINK.findall(consumer_path.read_text(encoding="utf-8"))
                if not raw_target.startswith(("http://", "https://", "mailto:"))
            }
            self.assertIn(
                (evidence_path.resolve(), "agent-invoked-protocols"),
                resolved_links,
                f"{consumer_path.relative_to(ROOT)} must link to evidence.md#agent-invoked-protocols",
            )

    def test_three_speed_event_driven_feedback_contract(self) -> None:
        direction = (BYWORKFLOW / "skills/task-owner/references/direction.md").read_text(encoding="utf-8").lower()
        evidence = (BYWORKFLOW / "skills/task-owner/references/evidence.md").read_text(encoding="utf-8").lower()
        manager = (BYWORKFLOW / "skills/manager/SKILL.md").read_text(encoding="utf-8").lower()

        for name, text in (("direction.md", direction), ("evidence.md", evidence), ("manager/SKILL.md", manager)):
            self.assertIn("natural calendar cycles", text, f"{name} must restrict calendar windows to natural calendar cycles")
        self.assertIn("sample-based stopping criteria", direction)
        self.assertIn("isolated deployment canary", evidence)
        self.assertIn("sample-based sequential early-stopping", evidence)
        self.assertIn("zero-polling high-risk runtime anomaly alert", manager)
        self.assertIn("sequential futility early-stopping", manager)

    def test_fresh_context_parallel_waves_and_batch_dispatch_contracts(self) -> None:
        task_owner_path = BYWORKFLOW / "skills/task-owner/SKILL.md"
        closure_path = BYWORKFLOW / "skills/task-owner/references/closure.md"
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        repo_integration_path = BYWORKFLOW / "skills/task-owner/references/repo-integration.md"
        manager_path = BYWORKFLOW / "skills/manager/SKILL.md"
        project_path = BYWORKFLOW / "skills/manager/references/project.md"

        task_owner = task_owner_path.read_text(encoding="utf-8")
        closure = closure_path.read_text(encoding="utf-8")
        production = production_path.read_text(encoding="utf-8")
        repo_integration = repo_integration_path.read_text(encoding="utf-8")
        manager = manager_path.read_text(encoding="utf-8")
        project = project_path.read_text(encoding="utf-8")

        def resolved_links_in(src: Path, snippet: str) -> set[tuple[Path, str]]:
            return {
                ((src.parent / t).resolve() if t else src.resolve(), a)
                for t, a in MD_LINK.findall(snippet)
                if not t.startswith(("http://", "https://", "mailto:"))
            }

        def section_body(text: str, heading: str) -> str:
            marker = f"\n{heading}\n"
            self.assertIn(marker, text, f"Missing heading {heading}")
            after = text.split(marker, 1)[1]
            level = len(heading.split(" ", 1)[0])
            match = re.search(rf"^#{{1,{level}}}\s+", after, flags=re.M)
            return after[: match.start()] if match else after

        # 1. Required single-authority anchors exist and retired anchor is removed
        production_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(production)}
        for required_anchor in ("topology", "fresh-execution-context", "multi-unit-delivery", "integration"):
            self.assertIn(required_anchor, production_anchors, f"production.md missing #{required_anchor}")

        project_anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(project)}
        self.assertIn("batch-parallel-dispatch", project_anchors)
        self.assertNotIn("freed-slot-refill", project_anchors)

        # 2. Section-scoped consumer wiring and entry placement
        delivery_first_para = section_body(task_owner, "## Delivery").strip().split("\n\n", 1)[0]
        self.assertIn(
            (production_path.resolve(), "fresh-execution-context"),
            resolved_links_in(task_owner_path, delivery_first_para),
            "task-owner/SKILL.md must surface #fresh-execution-context in the opening paragraph of Delivery",
        )

        closure_defaults = closure.split("**Defaults for authorized or selected candidates:**", 1)[1]
        self.assertNotIn("in the same turn (using needed prs)", closure_defaults.lower())
        self.assertIn(
            (production_path.resolve(), "fresh-execution-context"),
            resolved_links_in(closure_path, closure_defaults),
            "closure.md continuation defaults must link to production.md#fresh-execution-context",
        )

        integration_seq = section_body(repo_integration, "## Integration sequence")
        self.assertIn(
            (production_path.resolve(), "integration"),
            resolved_links_in(repo_integration_path, integration_seq),
            "repo-integration.md#integration-sequence must link to production.md#integration",
        )

        for heading in ("## Taking work", "## After delivery"):
            self.assertIn(
                (project_path.resolve(), "batch-parallel-dispatch"),
                resolved_links_in(manager_path, section_body(manager, heading)),
                f"manager/SKILL.md {heading} must link to project.md#batch-parallel-dispatch",
            )

        self.assertIn(
            (project_path.resolve(), "batch-parallel-dispatch"),
            resolved_links_in(project_path, section_body(project, "## Mandate-covered followups")),
            "project.md#mandate-covered-followups must link to #batch-parallel-dispatch",
        )
        self.assertIn(
            (production_path.resolve(), "multi-unit-delivery"),
            resolved_links_in(project_path, section_body(project, "## Task sizing")),
            "project.md#task-sizing must link to production.md#multi-unit-delivery",
        )

        # 3. Retired freed-slot framing/anchor must not recur across active skills or agents
        for md in sorted((BYWORKFLOW / "skills").rglob("*.md")) + sorted((BYWORKFLOW / "agents").rglob("*.md")):
            low = md.read_text(encoding="utf-8").lower()
            for retired in ("#freed-slot-refill", "freed-slot", "freed slots", "refilling slots"):
                self.assertNotIn(
                    retired,
                    low,
                    f"{md.relative_to(ROOT)} must not revive retired framing `{retired}`",
                )

    def test_data_attention_plane_handoffs_and_coalesced_refill_contracts(self) -> None:
        evidence_path = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        runtimes_path = BYWORKFLOW / "skills/task-owner/references/runtimes.md"
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        task_owner_path = BYWORKFLOW / "skills/task-owner/SKILL.md"
        manager_path = BYWORKFLOW / "skills/manager/SKILL.md"
        project_path = BYWORKFLOW / "skills/manager/references/project.md"

        evidence = evidence_path.read_text(encoding="utf-8")
        runtimes = runtimes_path.read_text(encoding="utf-8")
        production = production_path.read_text(encoding="utf-8")
        task_owner = task_owner_path.read_text(encoding="utf-8")
        manager = manager_path.read_text(encoding="utf-8")
        project = project_path.read_text(encoding="utf-8")

        def resolved_links_in(src: Path, snippet: str) -> set[tuple[Path, str]]:
            return {
                ((src.parent / t).resolve() if t else src.resolve(), a)
                for t, a in MD_LINK.findall(snippet)
                if not t.startswith(("http://", "https://", "mailto:"))
            }

        def section_body(text: str, heading: str) -> str:
            marker = f"\n{heading}\n"
            self.assertIn(marker, text, f"Missing heading {heading}")
            after = text.split(marker, 1)[1]
            level = len(heading.split(" ", 1)[0])
            match = re.search(rf"^#{{1,{level}}}\s+", after, flags=re.M)
            return after[: match.start()] if match else after

        # 1. Claim-Check zero-spoiler artifact handoffs in evidence.md & runtimes.md
        verifier_dispatch = section_body(evidence, "## Verifier dispatch")
        self.assertIn(
            (runtimes_path.resolve(), "verification-carrier"),
            resolved_links_in(evidence_path, verifier_dispatch),
            "evidence.md#verifier-dispatch must link to runtimes.md#verification-carrier",
        )
        for cue in (
            "claim-check",
            "sha-256",
            "zero-spoiler envelope path",
            "structured verdict path",
            "raw child activity transcripts",
        ):
            self.assertIn(cue, verifier_dispatch.lower(), f"evidence.md#verifier-dispatch missing `{cue}`")

        verification_carrier = section_body(runtimes, "## Verification carrier")
        for cue in (
            "claim-check",
            "sha-256",
            "structured verdict path",
            "raw child activity transcripts",
            "unchanged candidate and envelope hashes",
        ):
            self.assertIn(cue, verification_carrier.lower(), f"runtimes.md#verification-carrier missing `{cue}`")

        # 2. Cross-engine reactive turn-yield in runtimes.md & production.md
        wait_and_wake = section_body(runtimes, "## Wait and wake")
        for cue in (
            "every agent engine and runtime",
            "event-driven",
            "end the turn with zero further tool calls",
            "never busy-polling",
            "activity transcripts",
        ):
            self.assertIn(cue, wait_and_wake.lower(), f"runtimes.md#wait-and-wake missing `{cue}`")

        topology = section_body(production, "## Topology")
        self.assertIn(
            (runtimes_path.resolve(), "wait-and-wake"),
            resolved_links_in(production_path, topology),
            "production.md#topology must link to runtimes.md#wait-and-wake",
        )
        for cue in (
            "attached subscriptions",
            "cross-engine reactive turn-yield",
            "every event-driven runtime",
            "end the turn with zero further tool calls",
        ):
            self.assertIn(cue, topology.lower(), f"production.md#topology missing `{cue}`")

        # 3. One-way closure ledger & work-conserving coalesced refill
        closure_sec = section_body(task_owner, "## Records and closure")
        for cue in (
            "detached unattended routine task",
            "single `task-owner` behavioral acceptance",
            "claim release",
            "one-way durable closure ledger",
            "`no_reply`",
            "attached worker and verifier subscriptions",
            "foreground user-initiated",
            "`needs_human`",
            "`failed`",
            "`blocked`",
            "`staged_handoff`",
            "high-signal post-delivery friction",
        ):
            self.assertIn(cue, closure_sec.lower(), f"task-owner/SKILL.md#records-and-closure missing `{cue}`")

        batch_dispatch = section_body(project, "## Batch parallel dispatch")
        self.assertIn(
            (task_owner_path.resolve(), "records-and-closure"),
            resolved_links_in(project_path, batch_dispatch),
            "project.md#batch-parallel-dispatch must link to task-owner/SKILL.md#records-and-closure",
        )
        for cue in (
            "detached (unsubscribed)",
            "one-way durable closure ledger",
            "`no_reply`",
            "work-conserving short-window coalesced refill",
            "zero polling",
            "zero wait-for-zero straggler barrier",
            "remain attached to their owning `task-owner`",
        ):
            self.assertIn(cue, batch_dispatch.lower(), f"project.md#batch-parallel-dispatch missing `{cue}`")

        manager_dispatching = section_body(manager, "## Dispatching")
        self.assertIn(
            (project_path.resolve(), "batch-parallel-dispatch"),
            resolved_links_in(manager_path, manager_dispatching),
            "manager/SKILL.md#dispatching must link to project.md#batch-parallel-dispatch",
        )
        self.assertIn("detached", manager_dispatching.lower())
        self.assertIn("one-way durable closure ledger", manager_dispatching.lower())

        manager_after = section_body(manager, "## After delivery")
        for cue in (
            "single task owner",
            "claim release",
            "one-way durable closure ledger",
            "`no_reply`",
            "immediate bypass wakeup",
            "`needs_human`",
            "`failed`",
            "`blocked`",
            "`staged_handoff`",
        ):
            self.assertIn(cue, manager_after.lower(), f"manager/SKILL.md#after-delivery missing `{cue}`")

        # Ensure runtimes.md introduces no static mechanical caps
        mech_cap_re = re.compile(
            r"\b(?:max|at most|no more than|within)\s+\d+\s+(?:minutes?|mins?|seconds?|words?|lines?|steps?|chars?|characters?)\b",
            re.I,
        )
        self.assertEqual(mech_cap_re.findall(runtimes), [], "runtimes.md must not introduce static mechanical caps")

    def test_three_tier_review_boundary_calibration_contracts(self) -> None:
        evidence_path = BYWORKFLOW / "skills/task-owner/references/evidence.md"
        production_path = BYWORKFLOW / "skills/task-owner/references/production.md"
        repo_integration_path = BYWORKFLOW / "skills/task-owner/references/repo-integration.md"

        evidence = evidence_path.read_text(encoding="utf-8")
        production = production_path.read_text(encoding="utf-8")
        repo_integration = repo_integration_path.read_text(encoding="utf-8")

        def resolved_links_in(src: Path, snippet: str) -> set[tuple[Path, str]]:
            return {
                ((src.parent / t).resolve() if t else src.resolve(), a)
                for t, a in MD_LINK.findall(snippet)
                if not t.startswith(("http://", "https://", "mailto:"))
            }

        def section_body(text: str, heading: str) -> str:
            marker = f"\n{heading}\n"
            self.assertIn(marker, text, f"Missing heading {heading}")
            after = text.split(marker, 1)[1]
            level = len(heading.split(" ", 1)[0])
            match = re.search(rf"^#{{1,{level}}}\s+", after, flags=re.M)
            return after[: match.start()] if match else after

        owner_acceptance = section_body(evidence, "## Owner acceptance").lower()
        self.assertRegex(
            owner_acceptance,
            r"highest-consequence path or state[^.\n]*diff size and hotfix urgency never downgrade risk",
            "evidence.md#owner-acceptance must bind classification to highest-consequence path without hotfix/diff downgrades",
        )
        self.assertRegex(
            owner_acceptance,
            r"modifying credential, login/auth, billing/quota guardrail, provider auth-health or quota-alert filtering,"
            r" irreversible-deletion or durable write-ahead/archive-deletion guard, or cross-host execution control paths",
            "evidence.md#owner-acceptance must lock the narrowed high-risk path list while retaining irreversible-deletion",
        )
        self.assertRegex(
            owner_acceptance,
            r"all high-risk changes require one read-only cross-family post-code review regardless of labels"
            r"[^.\n]*pre-code red-team never replaces it",
            "evidence.md#owner-acceptance must require post-code cross-family review on high-risk changes without red-team substitution",
        )
        self.assertNotIn(
            "auth/alert-health filtering",
            owner_acceptance,
            "evidence.md#owner-acceptance must use narrowed provider auth-health/quota-alert wording",
        )

        pre_code_rt = section_body(production, "### Pre-code red-team").lower()
        self.assertRegex(
            pre_code_rt,
            r"for high-risk changes,\s+upfront red-team complements rather than replaces the required post-code cross-family review",
            "production.md#pre-code-red-team must state upfront red-team complements rather than replaces high-risk post-code review",
        )
        self.assertRegex(
            pre_code_rt,
            r"that do not alter [^.\n]*persisted/wire contracts[^.\n]*cross-host control[^.\n]*"
            r"global runtime/browser api hooks[^.\n]*cross-session/async lifecycle state[^.\n]*skip this step",
            "production.md#pre-code-red-team must exclude global runtime/browser hooks and cross-session/async lifecycle state from skipping",
        )

        integration_seq = section_body(repo_integration, "## Integration sequence")
        self.assertIn(
            (evidence_path.resolve(), "owner-acceptance"),
            resolved_links_in(repo_integration_path, integration_seq),
            "repo-integration.md#integration-sequence must link to evidence.md#owner-acceptance",
        )
        self.assertRegex(
            integration_seq.lower(),
            r"push and create or update the pr with [^\n.]*—\s+the \[3-tier risk classification\]\(evidence\.md#owner-acceptance\)"
            r"\s*\([^)]*highest-consequence[^)]*(?:review|red-team)[^)]*\)",
            "repo-integration.md#integration-sequence must require the 3-tier risk classification and rationale in PR descriptions",
        )

        # Verify sanitized paired replay fixture exists and covers all three contrasting boundary pairs
        fixture_path = ROOT / "scripts/fixtures/byworkflow_3tier_replay_cases.json"
        self.assertTrue(fixture_path.is_file(), "Sanitized 3-tier replay fixture must exist under scripts/fixtures/")
        fixture_data = json.loads(fixture_path.read_text(encoding="utf-8"))
        cases = fixture_data.get("cases")
        self.assertIsInstance(cases, list)
        pairs: dict[str, list[dict[str, object]]] = {}
        for case in cases:
            pairs.setdefault(str(case["pair"]), []).append(case)
        for required_pair in (
            "notification_vs_provider_health",
            "ordinary_ui_vs_global_hook",
            "outbox_redteam_vs_irreversible_delete",
        ):
            self.assertGreaterEqual(
                len(pairs.get(required_pair, [])),
                2,
                f"3-tier replay fixture must include a contrasting pair for {required_pair}",
            )

    def test_ai_evals_calibration_error_discovery_and_isolation_contracts(self) -> None:
        ai_evals_path = BYWORKFLOW / "skills/ai-evals/SKILL.md"
        openai_yaml_path = BYWORKFLOW / "skills/ai-evals/agents/openai.yaml"
        ai_evals = ai_evals_path.read_text(encoding="utf-8")

        def section_body(text: str, heading: str) -> str:
            marker = f"\n{heading}\n"
            self.assertIn(marker, text, f"Missing heading {heading}")
            after = text.split(marker, 1)[1]
            level = len(heading.split(" ", 1)[0])
            match = re.search(rf"^#{{1,{level}}}\s+", after, flags=re.M)
            return after[: match.start()] if match else after

        # 1. Single-skill containment & adapter short_description length bound (25-64 chars)
        for forbidden_skill in (
            "error-discovery",
            "validate-evaluator",
            "build-review-interface",
            "write-judge-prompt",
            "eval-audit",
            "evals-start",
        ):
            self.assertFalse(
                (BYWORKFLOW / "skills" / forbidden_skill).exists(),
                f"ai-evals upgrades must stay inside skills/ai-evals rather than adding skills/{forbidden_skill}",
            )
        short_desc_match = re.search(r'^\s*short_description:\s*"([^"]+)"\s*$', openai_yaml_path.read_text(encoding="utf-8"), re.M)
        self.assertIsNotNone(short_desc_match, "ai-evals/agents/openai.yaml must declare quoted short_description")
        short_desc_len = len(short_desc_match.group(1))
        self.assertGreaterEqual(short_desc_len, 25, "ai-evals openai.yaml short_description too short (<25 chars)")
        self.assertLessEqual(short_desc_len, 64, "ai-evals openai.yaml short_description exceeds 64-char authoring limit")

        # 2. Structural anchors and internal link wiring
        anchors = {slugify_heading(m.group(1)) for m in HEADING.finditer(ai_evals)}
        self.assertIn("2-error-discovery-and-lightweight-trace-review", anchors)
        self.assertIn(
            ("", "2-error-discovery-and-lightweight-trace-review"),
            MD_LINK.findall(section_body(ai_evals, "## 6. Single-variable iteration and plateau triage")),
            "Iteration section must link to #2-error-discovery-and-lightweight-trace-review",
        )

        # 3. Section-scoped relational checks on Judge design & Calibration/Power (§1)
        audit_sec = section_body(ai_evals, "## 1. Audit the eval before trusting or climbing").lower()
        self.assertRegex(
            audit_sec,
            r"`critique`[^.\n]*\bbefore\b[^.\n]*`pass`/`fail`",
            "Grader prompt discipline must require critique strictly before Pass/Fail",
        )
        self.assertRegex(
            audit_sec,
            r"few-shot[^.\n]*strictly from `train`[^.\n]*never from `dev` or `held-out test`",
            "Grader prompt discipline must isolate few-shot examples to train only",
        )
        self.assertRegex(
            audit_sec,
            r"opaque ids[^.\n]*\bnever\b[^.\n]*readable markers[^.\n]*sanity_\*",
            "Blind sentinels must require opaque random IDs and prohibit readable sanity_* markers",
        )
        self.assertRegex(
            audit_sec,
            r"rogan-gladen[^.\n]*\(p_obs \+ tnr - 1\) / \(tpr \+ tnr - 1\)[^.\n]*tpr \+ tnr > 1"
            r"[^.\n]*bootstrap 95% ci[^.\n]*jointly resampling both calibration and evaluation",
            "Calibration must pair Rogan-Gladen (TPR+TNR>1) with joint calibration+evaluation Bootstrap 95% CI",
        )
        self.assertRegex(
            audit_sec,
            r"verify calibration transfers[^.\n]*re-calibrate per affected variant or slice",
            "Calibration must verify transfer or re-calibrate per affected variant/slice",
        )
        self.assertRegex(
            audit_sec,
            r"paired delta ci half-width[^.\n]*clustering dependent repetitions by case",
            "Power guidance must preserve paired delta CI half-width with case-level clustering",
        )
        self.assertRegex(audit_sec, r"false-red[^.\n]*false-green", "Power guidance must explain false-red and false-green traps")
        self.assertRegex(audit_sec, r"low true failure prevalence[^.\n]*ppv", "Calibration must cover low-prevalence PPV")

        # 4. Section-scoped checks on Error discovery & Disposable viewer (§2)
        discovery_sec = section_body(ai_evals, "## 2. Error discovery and lightweight trace review").lower()
        self.assertRegex(
            discovery_sec,
            r"representatives across those dimensions[^.\n]*random baseline[^.\n]*deduplicated",
            "Error discovery must combine deduplicated dimension-stratified and random baseline sampling",
        )
        self.assertRegex(
            discovery_sec,
            r"human defines the taxonomy first.*never let ai invent the taxonomy autonomously",
            "Error discovery must keep taxonomy human-defined",
        )
        self.assertRegex(
            discovery_sec,
            r"distinct records[^.\n]*never raw annotation counts",
            "Error discovery must count by distinct records rather than raw annotations",
        )
        self.assertRegex(
            discovery_sec,
            r"random baseline slice or design-weighted sampling",
            "Error discovery must separate discovery counts from unbiased/design-weighted population prevalence",
        )
        self.assertRegex(
            discovery_sec,
            r"single-file html[^\n]*scratch directory[^\n]*delete it once the review closes[^\n]*never[^\n]*persistent web annotation platform",
            "Disposable HTML viewer must live in scratch, be deleted after review, and avoid persistent platforms",
        )

        # 5. Held-out paired promotion gate (§4) and scoped completion bounds
        split_sec = section_body(ai_evals, "## 4. Train and held-out test split").lower()
        self.assertRegex(
            split_sec,
            r"paired held-out test delta[^.\n]*paired case-clustered confidence intervals",
            "Held-out promotion gate must require paired case-clustered delta CIs",
        )
        done_tail = ai_evals.rsplit("\n\n", 1)[-1].lower()
        self.assertIn("standalone error discovery", done_tail)
        self.assertIn("comparative or hillclimbing evals", done_tail)

        # 6. Preserved exact user-input prompts (original 3 + conditional discovery handoff)
        for exact_prompt in (
            '"Here are the sampled traces (<N> distinct records). Which failure modes do you see, and what categories should we track before scanning the rest?"',
            '"Here are the proposed eval cases (<N> cases). Are they representative, and should any be added, changed, or removed?"',
            '"Here are the pilot outputs and grades. Would you score any differently, and do you approve running the full eval (<N> cases × <R> reps)?"',
            '"This change modifies the eval harness or grader (<files>). Review the diff and confirm whether to update the eval and re-baseline?"',
        ):
            self.assertIn(exact_prompt, ai_evals, f"ai-evals/SKILL.md must preserve exact user prompt: {exact_prompt}")

        # 7. Zero static mechanical caps (including case/sample/label/round caps and hardcoded split ratios)
        mech_cap_re = re.compile(
            r"\b(?:max|at most|no more than|within|at least|minimum(?: of)?)\s+\d+\s+"
            r"(?:minutes?|mins?|seconds?|words?|lines?|steps?|chars?|characters?|"
            r"cases?|samples?|examples?|labels?|rounds?|traces?)\b"
            r"|\b\d+\s*[-–]\s*\d+\s+(?:cases?|samples?|examples?|labels?|rounds?|traces?)\b"
            r"|\b60\s*[-–]\s*70%|\b30\s*[-–]\s*40%",
            re.I,
        )
        self.assertEqual(mech_cap_re.findall(ai_evals), [], "ai-evals/SKILL.md must not introduce static mechanical caps or hardcoded ratios")
        self.assertNotIn("watch_annotations", ai_evals.lower())

    def test_relative_markdown_links_and_anchors_resolve(self) -> None:
        heading_cache: dict[Path, set[str]] = {}

        def anchors_for(target: Path) -> set[str]:
            if target not in heading_cache:
                body = target.read_text(encoding="utf-8")
                heading_cache[target] = {slugify_heading(m.group(1)) for m in HEADING.finditer(body)}
            return heading_cache[target]

        for md in sorted(BYWORKFLOW.rglob("*.md")):
            if md.name == "CHANGELOG.md":
                continue
            body = md.read_text(encoding="utf-8")
            for match in MD_LINK.finditer(body):
                raw_target, anchor = match.group(1), match.group(2)
                if raw_target.startswith(("http://", "https://", "mailto:")):
                    continue
                if not raw_target and not anchor:
                    continue
                resolved = (md.parent / raw_target).resolve() if raw_target else md.resolve()
                self.assertTrue(
                    resolved.exists(),
                    f"Broken link in {md.relative_to(ROOT)}: {raw_target}",
                )
                if anchor and resolved.suffix == ".md":
                    self.assertIn(
                        anchor,
                        anchors_for(resolved),
                        f"Missing anchor #{anchor} in {resolved.relative_to(ROOT)} referenced by {md.relative_to(ROOT)}",
                    )


if __name__ == "__main__":
    unittest.main()
