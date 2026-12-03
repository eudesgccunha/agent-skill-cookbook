"""Run scripts/check.py on small fixture guides."""

import pathlib
import subprocess
import sys
import tempfile
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parent.parent / "scripts/check.py"
STATUS = "> Last verified: 2026-12-03 · Level: read · Basis: fixture\n"
CATALOG = f"# Catalog\n\n{STATUS}\n| `tdd` | x |\n"
SCENARIO = (
    f"# Task\n\n{STATUS}\nGoal: x.\n\nUse `tdd`.\n\n"
    "Harness notes: x.\n\nDone when x.\n"
)


class CheckTests(unittest.TestCase):
    def run_check(self, pages, *args):
        files = {"skills/README.md": CATALOG, "scenarios/task.md": SCENARIO}
        files.update(pages)
        with tempfile.TemporaryDirectory() as root:
            for name, text in files.items():
                path = pathlib.Path(root, name)
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text, encoding="utf-8")
            done = subprocess.run(
                [sys.executable, str(SCRIPT), "--root", root, *args],
                capture_output=True, text=True, timeout=60, check=False,
            )
        return done.returncode, done.stdout

    def assert_fails(self, pages, word, *args):
        code, out = self.run_check(pages, *args)
        self.assertEqual(code, 1, out)
        self.assertIn(word, out)

    def test_good_guide_passes(self):
        code, out = self.run_check({})
        self.assertEqual(code, 0, out)

    def test_broken_link(self):
        self.assert_fails({"a.md": f"# A\n\n{STATUS}\n[x](no.md)\n"}, "BROKEN")

    def test_missing_anchor(self):
        self.assert_fails({"a.md": f"# A\n\n{STATUS}\n[x](#no)\n"}, "ANCHOR")

    def test_heading_inside_code_fence_is_not_an_anchor(self):
        page = f"# A\n\n{STATUS}\n```\n## Hidden\n```\n\n[x](#hidden)\n"
        self.assert_fails({"a.md": page}, "ANCHOR")

    def test_second_status_line_is_checked(self):
        second = STATUS.replace("read", "guess")
        self.assert_fails({"a.md": f"# A\n\n{STATUS}\n## B\n\n{second}"}, "LEVEL")

    def test_malformed_status_line(self):
        page = f"# A\n\n{STATUS}\n> Last verified: yesterday\n"
        self.assert_fails({"a.md": page}, "STATUS")

    def test_old_section_line_is_stale(self):
        old = STATUS.replace("2026-12-03", "2000-01-01")
        self.assert_fails(
            {"a.md": f"# A\n\n{STATUS}\n## B\n\n{old}"},
            "STALE", "--max-age-days", "3650",
        )

    def test_scenario_needs_done_when(self):
        page = SCENARIO.replace("Done when x.\n", "")
        self.assert_fails({"scenarios/other.md": page}, "SCENARIO")

    def test_unknown_skill_in_a_scenario(self):
        page = SCENARIO.replace("`tdd`", "`made-up-skill`")
        self.assert_fails({"scenarios/other.md": page}, "SKILL")


if __name__ == "__main__":
    unittest.main()
