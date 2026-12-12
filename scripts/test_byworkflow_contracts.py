"""Contract checks for byworkflow open-stage Grilling and internal markdown links."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BYWORKFLOW = ROOT / "plugins" / "byworkflow"
MD_LINK = re.compile(r"\[[^\]]+\]\(([^)#]+)(?:#([^)]+))?\)")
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
                resolved = (md.parent / raw_target).resolve()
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
