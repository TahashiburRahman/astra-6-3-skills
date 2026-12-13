import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("preflight.py")


class Tests(unittest.TestCase):
    def cli(self, raw, *flags):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "sample"
            p.write_bytes(raw)
            return subprocess.run([sys.executable, str(SCRIPT), str(p), *flags],
                                  capture_output=True, text=True)

    def test_bom_and_multiline(self):
        r = self.cli(b'\xef\xbb\xbfid\tnote\r\n001\t"one\r\ntwo"\r\n', "--delimiter", "tab")
        self.assertEqual(r.returncode, 0, r.stderr)
        result = json.loads(r.stdout)
        self.assertEqual(result["records"], 1)
        self.assertEqual(result["leading_zero_cells_by_column"], [1, 0])
        self.assertNotIn("001", r.stdout)

    def test_mismatch_and_normalized_collision(self):
        r = self.cli(b'Cat, cat ,\na,b,c\nx\n')
        self.assertEqual(r.returncode, 1, r.stderr)
        result = json.loads(r.stdout)
        self.assertEqual(result["blank_header_positions"], [3])
        self.assertEqual(result["duplicate_header_positions"], [[1, 2]])
        self.assertEqual(result["bad_width_first_10_records"], [3])

    def test_bad_quote_and_bad_encoding(self):
        for raw in (b'a,b\n1,"unfinished', b'\xff'):
            r = self.cli(raw)
            self.assertEqual(r.returncode, 2)
            self.assertEqual(r.stdout, "")


if __name__ == "__main__":
    unittest.main()
