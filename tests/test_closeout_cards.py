"""Tests for closeout-stack's task-card checker: every card needs its five fields, no made-up filler.

Run from the repo root: python3 -m unittest discover tests
"""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "skills/closeout-stack/scripts/cards_check.py"
CARD = "### Fix login\nOwner: Sam\nDue: Friday\nSteps: test, fix, ship\nWhy: Sam asked\nDone signal: merged, suite green\n"


class CardsCheck(unittest.TestCase):
    def check(self, text):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "handoff.md"
            f.write_text(text, encoding="utf-8")
            r = subprocess.run([sys.executable, str(SCRIPT), str(f)], capture_output=True, text=True)
        return r.returncode, r.stdout

    def test_complete_card_passes_and_is_named(self):
        code, out = self.check("# Handoff\n\n## Cards\n" + CARD)
        self.assertEqual(code, 0, out)
        self.assertIn("Fix login", out)

    def test_missing_or_filler_field_fails(self):
        for bad in (CARD.replace("Owner: Sam\n", ""), CARD.replace("Friday", "TBD"), CARD.replace("Friday", "<date>")):
            with self.subTest(bad=bad):
                self.assertEqual(self.check("## Cards\n" + bad)[0], 1)

    def test_an_honest_gap_passes(self):
        self.assertEqual(self.check("## Cards\n" + CARD.replace("Friday", "not recorded, ask Sam"))[0], 0)

    def test_no_section_fails_and_no_open_tasks_passes(self):
        self.assertEqual(self.check("# Handoff\n")[0], 1)
        self.assertEqual(self.check("## Cards\nNo open tasks.\n")[0], 0)

    def test_unreadable_file_is_not_a_pass(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "/nonexistent/handoff.md"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 2)

    def test_the_skill_template_passes_only_when_filled(self):
        text = (ROOT / "skills/closeout-stack/references/templates.md").read_text(encoding="utf-8")
        card = re.search(r"```text\n(### <task name>\n.*?)```", text, re.S)[1]
        self.assertEqual(self.check("## Cards\n" + card)[0], 1)
        self.assertEqual(self.check("## Cards\n" + re.sub(r"<[^>]*>", "filled in", card))[0], 0)

    def test_selftest(self):
        r = subprocess.run([sys.executable, str(SCRIPT), "--selftest"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr)


if __name__ == "__main__":
    unittest.main()
