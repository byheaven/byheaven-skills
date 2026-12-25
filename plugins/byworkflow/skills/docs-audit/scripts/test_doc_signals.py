"""Behavioral tests for the docs-audit read-only signal probe."""

from __future__ import annotations

import os
from pathlib import Path
import subprocess
import tempfile
import time
import unittest

from doc_signals import scan_tree


def _write(path: Path, content: str, age_days: int = 0) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    if age_days > 0:
        old = time.time() - age_days * 86400
        os.utime(path, (old, old))


def _wiki(target: str) -> str:
    return "\x5b\x5b" + target + "\x5d\x5d"


class DocSignalsKnowledgeBaseTests(unittest.TestCase):
    def test_qualified_wikilinks_require_the_correct_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(root / "docs/guide.md", "# Setup\n")
            _write(root / "assets/Plan.pdf", "")
            missing = {"wrong/guide", "wrong/guide.md", "wrong/plan.pdf"}
            valid = ("docs/guide.md#Setup", "docs/guide", "guide.md", "guide",
                     "assets/Plan.pdf", "ASSETS/plan.pdf", "plan.pdf")
            _write(root / "index.md", "\n".join(_wiki(t) for t in (*valid, *sorted(missing))))

            result = scan_tree(root, scopes=[], extra_excludes=[], stale_draft_days=30, min_pin_lag=50, use_git=False)
            self.assertCountEqual(
                [(link["kind"], link["target"]) for link in result["signals"]["broken_links"]],
                [("wikilink-missing", target) for target in missing],
            )
            self.assertEqual(result["inventory"]["uncreated_bare_wikilinks"], 0)

    def test_detects_mismatches_broken_links_and_skips_compat_stubs_and_bare_topic_nodes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write(
                root / "pages/current-guide.md",
                "---\nstage: current\n---\n# Launch Guide\n\n"
                f"Valid link: {_wiki('pages/target-note#Real Section')}\n"
                f"Archived target link: {_wiki('archive/old-note')}\n"
                f"Bare uncreated topic stub: {_wiki('Uncreated Topic')}\n"
                f"Broken path-qualified link: {_wiki('pages/does-not-exist')}\n"
                f"Broken heading link: {_wiki('pages/target-note#Missing Heading')}\n"
                f"Inline code ignored: `{_wiki('pages/fake-inline')}`\n"
                "```md\n"
                f"{_wiki('pages/fake-fenced')}\n"
                "```\n"
                "## Decisions\n\n"
                f"Historical ref ignored: {_wiki('pages/retired-history-link')}\n",
            )
            _write(root / "pages/target-note.md", "# Target\n\n## Real Section\nBody.\n")
            _write(root / "archive/old-note.md", "---\nstage: archived\n---\n# Old\n" + _wiki("pages/dead-in-archive"))
            # Intentional compact compatibility pointer should NOT be flagged
            _write(
                root / "pages/compat-redirect.md",
                "---\nstage: archived\nsuperseded_by: https://example.invalid/new\n---\nMoved to new home.\n",
                age_days=90,
            )
            # Lingering archived doc without superseded_by MUST be flagged
            _write(root / "pages/lingering-old.md", "---\nstage: archived\n---\n# Lingering\nBody.\n", age_days=45)
            _write(root / "pages/stale-idea.md", "---\nstage: draft\n---\n# Stale Idea\n", age_days=60)
            _write(root / "pages/fresh-idea.md", "---\nstage: draft\n---\n# Fresh Idea\n", age_days=2)
            _write(root / "pages/tasks/finished.md", "---\nstatus: done\n---\n# Done Task\n", age_days=10)
            _write(
                root / "pages/tasks/recurring.md",
                "---\nstatus: done\nrecurrence: weekly\n---\n# Recurring\n",
                age_days=10,
            )

            res = scan_tree(root, scopes=[], extra_excludes=[], stale_draft_days=30, min_pin_lag=50, use_git=False)
            self.assertEqual(res["surface_kind"], "wikilink-knowledge-base")
            self.assertEqual(res["inventory"]["compat_stubs_skipped"], 1)
            self.assertEqual(res["inventory"]["uncreated_bare_wikilinks"], 1)
            self.assertEqual(res["counts"]["stage_archived_in_active"], 1)
            self.assertEqual(res["signals"]["stage_archived_in_active"][0]["path"], "pages/lingering-old.md")
            self.assertEqual(res["counts"]["done_tasks_in_active"], 1)
            self.assertEqual(res["counts"]["stale_drafts"], 1)

            broken = res["signals"]["broken_links"]
            broken_targets = {(b["kind"], b["target"]) for b in broken}
            self.assertEqual(
                broken_targets,
                {
                    ("wikilink-missing", "pages/does-not-exist"),
                    ("wikilink-heading", "pages/target-note#Missing Heading"),
                },
            )

    def test_detects_exact_duplicates_and_skips_per_package_readme_title_collisions(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            body = "# Billing Architecture\n\n" + ("Shared specification sentence. " * 6) + "\n"
            _write(root / "docs/a.md", body)
            _write(root / "docs/b.md", body)
            _write(root / "docs/c.md", "# Billing Architecture\n\nDifferent content body here.\n")
            _write(root / "AGENTS.md", "# Repository Guidance\n\n" + ("Guidance line. " * 8) + "\n")
            (root / "CLAUDE.md").symlink_to("AGENTS.md")
            _write(root / "packages/p1/README.md", "# Service Package\n\nSub 1.\n")
            _write(root / "packages/p2/README.md", "# Service Package\n\nSub 2.\n")

            res = scan_tree(root, scopes=[], extra_excludes=[], stale_draft_days=30, min_pin_lag=50, use_git=False)
            self.assertEqual(res["counts"]["exact_duplicates"], 1)
            self.assertEqual(res["signals"]["exact_duplicates"][0]["files"], ["docs/a.md", "docs/b.md"])
            self.assertEqual(res["counts"]["title_collisions"], 1)
            self.assertEqual(res["signals"]["title_collisions"][0]["files"], ["docs/a.md", "docs/b.md", "docs/c.md"])


class DocSignalsGitRepoTests(unittest.TestCase):
    def test_detects_verified_at_lag_broken_md_links_query_strings_and_unreferenced_mockups(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            subprocess.run(["git", "init", "-q"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.email", "test@local.invalid"], cwd=root, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=root, check=True)

            _write(root / "docs/live.md", "# Live\n\nInitial.\n")
            _write(root / "docs/preview.html", "<html></html>\n")
            subprocess.run(["git", "add", "."], cwd=root, check=True)
            subprocess.run(["git", "commit", "-qm", "init"], cwd=root, check=True)
            first_sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()

            for i in range(3):
                _write(root / f"src/file_{i}.txt", f"change {i}\n")
                subprocess.run(["git", "add", "."], cwd=root, check=True)
                subprocess.run(["git", "commit", "-qm", f"c{i}"], cwd=root, check=True)

            _write(
                root / "docs/product.md",
                f"---\nverified-at: {first_sha}\n---\n# Product\n\n"
                "Good link: [live](live.md)\n"
                "Good query link: [preview](preview.html?raw=true)\n"
                "Bad link: [missing](missing.md)\n"
                "Bad machine path: [local](/tmp/private-screenshot.png)\n"
                "Referenced mockup: design/mockups/used-mockup\n",
            )
            _write(
                root / "docs/broken-pin.md",
                "---\nverified-at: deadbeef1234\n---\n# Broken Pin\n",
            )
            _write(root / "design/mockups/used-mockup/README.md", "# Used\n")
            _write(root / "design/mockups/stale-mockup/README.md", "# Stale\n", age_days=40)

            res = scan_tree(root, scopes=[], extra_excludes=[], stale_draft_days=30, min_pin_lag=2, use_git=True)
            self.assertEqual(res["surface_kind"], "git-repository")
            self.assertEqual(res["counts"]["stale_verified_pins"], 2)
            statuses = {item["path"]: item["status"] for item in res["signals"]["stale_verified_pins"]}
            self.assertEqual(statuses, {"docs/broken-pin.md": "unreachable", "docs/product.md": "lagging"})
            self.assertEqual(res["counts"]["broken_links"], 2)
            self.assertEqual(res["counts"]["broken_link_files"], 1)
            broken_kinds = {item["kind"] for item in res["signals"]["broken_links"]}
            self.assertEqual(broken_kinds, {"markdown-link", "markdown-local-path"})
            self.assertEqual(res["counts"]["unreferenced_artifact_dirs"], 1)
            self.assertEqual(res["signals"]["unreferenced_artifact_dirs"][0]["path"], "design/mockups/stale-mockup")


if __name__ == "__main__":
    unittest.main()
