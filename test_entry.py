#!/usr/bin/env python3
"""Tests for the fridge-at-3AM entry. Stdlib only, deterministic."""

import os
import sys
import tempfile
import unittest
from pathlib import Path

# Run cleanly under `python3 -P -s`, which does not add the script dir to path.
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main  # noqa: E402


class TestEntry(unittest.TestCase):
    def test_line_is_valid_entry(self):
        # 1..160 chars, UTF-8 encodable, not only whitespace, single line.
        self.assertTrue(1 <= len(main.LINE) <= 160)
        self.assertTrue(main.LINE.strip())
        self.assertEqual(main.LINE, main.LINE.encode("utf-8").decode("utf-8"))
        self.assertNotIn("\n", main.LINE)

    def test_fridge_and_3am_anchor_present(self):
        low = main.LINE.lower()
        self.assertIn("3am", low)
        # the fridge is the speaker: "my light" marks it as the fridge.
        self.assertIn("my light", low)

    def test_3am_anchor_is_early_and_no_stray_whitespace(self):
        # criterion 1 wants the time anchored in the first few words.
        first_eight = " ".join(main.LINE.split()[:8]).lower()
        self.assertIn("3am", first_eight)
        # a clean single line: no leading/trailing whitespace, no blank line.
        self.assertEqual(main.LINE, main.LINE.strip())
        self.assertTrue(1 <= len(main.LINE) <= 160)

    def test_write_is_deterministic_and_exact(self):
        with tempfile.TemporaryDirectory() as d:
            # nested path proves the parent directory is created.
            target = Path(d) / "nested" / "entry.txt"
            os.environ["ENTRY_OUTPUT"] = str(target)
            try:
                main.write_entry(main.output_path())
                first = target.read_text(encoding="utf-8")
                main.write_entry(main.output_path())
                second = target.read_text(encoding="utf-8")
            finally:
                del os.environ["ENTRY_OUTPUT"]

            self.assertEqual(first, second)
            self.assertEqual(first, main.LINE + "\n")
            # exactly one line of content.
            self.assertEqual(first.count("\n"), 1)
            self.assertEqual(first.splitlines(), [main.LINE])
            # file is valid UTF-8 with the exact bytes expected.
            self.assertEqual(
                target.read_bytes(), (main.LINE + "\n").encode("utf-8")
            )

    def test_default_path_is_output_entry(self):
        os.environ.pop("ENTRY_OUTPUT", None)
        self.assertEqual(main.output_path(), Path("/output/entry.txt"))


if __name__ == "__main__":
    unittest.main()
