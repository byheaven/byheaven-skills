"""Contract checks for byworkflow open-stage Grilling and internal markdown links."""
from __future__ import annotations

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

    def test_stage1_blind_vs_post_grill_and_autonomous_prework_preserved(self) -> None:
        production = (BYWORKFLOW / "skills/task-owner/references/production.md").read_text(encoding="utf-8")
        self.assertIn("4 raw slots", production)
        self.assertIn("1-page Grill direction summary", production)

        worker = (BYWORKFLOW / "agents/worker.md").read_text(encoding="utf-8")
        self.assertIn("4 raw slots", worker)
        self.assertIn("1-page Grill direction summary", worker)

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
        self.assertIn("high-signal friction", retro.lower())
        self.assertIn("critical >= 1", retro)
        self.assertIn("high >= 5", retro)
        self.assertIn("self-improvement", retro.lower())

        after_delivery = manager.split("\n## After delivery\n", 1)[1]
        self.assertIn("high-signal friction", after_delivery.lower())
        self.assertIn("non-self-improvement", after_delivery.lower())
        self.assertIn("autonomous improvement", after_delivery.lower())
        self.assertIn("DO NOT AUTO-MERGE", after_delivery)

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
