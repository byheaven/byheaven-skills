"""Exercise the release workflow's version selection and generated files."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).with_name("extract-release-notes.sh").resolve()


class ExtractReleaseNotesTest(unittest.TestCase):
    def test_selects_the_tag_suffix_and_replaces_both_outputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            changelog = root / "changes.md"
            notes = root / "notes.md"
            title = root / "title.txt"
            changelog.write_text(
                "## [2.0.10] - 2026-01-03\n\nLater version.\n\n"
                "## [2.0.1](compare) (2026-01-02)\n\n**-n** preserves blank lines.\n\nMore.\n\n"
                "## [1.0.0] - 2026-01-01\n\nOriginal notes.\n",
                encoding="utf-8",
            )

            def extract(tag):
                env = dict(os.environ, CHANGELOG_FILE=str(changelog),
                           OUTPUT_FILE=str(notes), TITLE_FILE=str(title))
                return subprocess.run(["bash", str(SCRIPT), tag], cwd=root, env=env,
                                      capture_output=True, text=True, timeout=10)

            result = extract("demo-1.0.0-2.0.1")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(notes.read_text(), "**-n** preserves blank lines.\n\nMore.\n")
            self.assertEqual(title.read_text(), "-n\n")

            result = extract("v1.0.0")
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(notes.read_text(), "Original notes.\n")
            self.assertEqual(title.read_text(), "")

            result = extract("3.0.0")
            self.assertNotEqual(result.returncode, 0)
            self.assertFalse(notes.exists())
            self.assertFalse(title.exists())
