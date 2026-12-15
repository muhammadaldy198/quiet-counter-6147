import os
import tempfile
import unittest

import main


class TestEntry(unittest.TestCase):
    def test_gate(self):
        self.assertEqual(main.check(main.LINE), main.LINE)
        self.assertTrue(1 <= len(main.LINE) <= 160)
        self.assertNotIn("\n", main.LINE)

    def test_anchors(self):
        self.assertIn("3am", main.LINE)
        first8 = " ".join(main.LINE.split()[:8])
        self.assertIn("mustard", first8)

    def test_rejects(self):
        for bad in ["", "a\nb", " x", "x" * 161]:
            with self.assertRaises(ValueError):
                main.check(bad)

    def test_write(self):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, "out", "entry.txt")
            os.environ["ENTRY_OUTPUT"] = p
            try:
                self.assertEqual(main.main(), 0)
            finally:
                del os.environ["ENTRY_OUTPUT"]
            with open(p, "rb") as f:
                data = f.read()
            self.assertEqual(data.decode("utf-8"), main.LINE)


if __name__ == "__main__":
    unittest.main()
