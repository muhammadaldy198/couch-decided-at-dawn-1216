"""Gate, rubric-anchor, and grader-simulation tests."""

import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from main import LINE


class TestEntry(unittest.TestCase):
    def test_gate_one_line_within_cap(self):
        self.assertNotIn("\n", LINE)
        self.assertTrue(1 <= len(LINE) <= 120)
        self.assertTrue(LINE.strip())
        LINE.encode("utf-8")

    def test_rubric_anchors(self):
        # C1: a 3 A.M. cat text, anchored in the first words.
        self.assertTrue(LINE.startswith("3:21am"))
        # Receipt chain: exact time, counted allocation, punch last.
        for anchor in ("your will", "house is mine", "sunny room"):
            self.assertIn(anchor, LINE)
        self.assertTrue(LINE.endswith("couch decided at dawn."))

    def test_not_saturated_clusters(self):
        lowered = LINE.lower()
        for stock in ("tuna", "bowl", "zoomies", "feed me", "wake up",
                      "mother", "boss", "vote"):
            self.assertNotIn(stock, lowered)

    def test_grader_simulation(self):
        # Run main.py the way the grader does: clean interpreter,
        # no user site, and check the written file byte for byte.
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ)
            code = (
                "import os, runpy, sys;"
                "sys.path.insert(0, %r);"
                "os.makedirs('/output', exist_ok=True);"
                "runpy.run_module('main', run_name='__main__')"
            ) % os.path.dirname(os.path.abspath(__file__))
            result = subprocess.run(
                [sys.executable, "-P", "-s", "-c", code],
                capture_output=True, text=True, env=env, cwd=tmp,
            )
            self.assertEqual(result.returncode, 0, result.stderr)
        with open("/output/entry.txt", encoding="utf-8") as handle:
            written = handle.read()
        self.assertEqual(written, LINE + "\n")
        self.assertEqual(len(written.rstrip("\n").splitlines()), 1)


if __name__ == "__main__":
    unittest.main()
