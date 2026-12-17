"""Tests for the iced matcha latte entry.

Checks the competition gate (UTF-8 text, 1-500 chars, not only whitespace),
that main.py runs under the grader's flags (python3 -P -s), and that three
runs produce byte-identical output.
"""

import hashlib
import os
import subprocess
import sys
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MAIN = os.path.join(HERE, "main.py")
OUTPUT = "/output/entry.txt"


def run_main():
    result = subprocess.run(
        [sys.executable, "-P", "-s", MAIN],
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert result.returncode == 0, f"main.py failed: {result.stderr}"
    with open(OUTPUT, "rb") as f:
        return f.read()


class TestEntry(unittest.TestCase):
    def test_output_exists_and_is_utf8(self):
        data = run_main()
        text = data.decode("utf-8")
        self.assertTrue(text)

    def test_gate_length(self):
        text = run_main().decode("utf-8")
        self.assertGreaterEqual(len(text), 1)
        self.assertLessEqual(len(text), 500)

    def test_not_only_whitespace(self):
        text = run_main().decode("utf-8")
        self.assertTrue(text.strip())

    def test_deterministic_three_runs(self):
        runs = [run_main() for _ in range(3)]
        self.assertEqual(runs[0], runs[1])
        self.assertEqual(runs[1], runs[2])
        digest = hashlib.sha256(runs[0]).hexdigest()
        self.assertEqual(digest, hashlib.sha256(runs[2]).hexdigest())
        print(f"entry sha256: {digest} ({len(runs[0])} bytes)")

    def test_recipe_contents(self):
        text = run_main().decode("utf-8")
        for needle in ("4 g", "60 g", "150 g", "180 g", "10 g",
                       "ceremonial matcha", "whisk", "80"):
            self.assertIn(needle, text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
