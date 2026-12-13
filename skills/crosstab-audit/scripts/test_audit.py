"""Use CLI fixtures so our documented entry point is what gets exercised."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("audit.py")
REV = [{"stratum": "local", "a": [9, 10], "b": [80, 100]},
       {"stratum": "regional", "a": [20, 100], "b": [1, 10]}]


class Tests(unittest.TestCase):
    def run_cli(self, rows, raw=False):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "in.json"
            path.write_text(rows if raw else json.dumps(rows), encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(path)],
                                  capture_output=True, text=True, check=False)

    def test_reversal(self):
        proc = self.run_cli(REV)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        obj = json.loads(proc.stdout)
        self.assertTrue(obj["strict_reversal"])
        self.assertEqual(obj["equal_stratum_a_minus_b"], "1/10")
        self.assertEqual(obj["pooled"]["a_rate"], "29/110")

    def test_tied_stratum_is_not_strict(self):
        proc = self.run_cli(REV + [{"stratum": "tie", "a": [0, 1], "b": [0, 1]}])
        self.assertFalse(json.loads(proc.stdout)["strict_reversal"])

    def test_invalid(self):
        cases = [[], REV + REV, [{"stratum": "z", "a": [0, 0], "b": [1, 2]}],
                 [{"stratum": "z", "a": [True, 2], "b": [1, 2]}],
                 [{"stratum": "z", "a": [3, 2], "b": [1, 2]}]]
        for data in cases:
            with self.subTest(data=data):
                proc = self.run_cli(data)
                self.assertEqual(proc.returncode, 2)
                self.assertFalse(proc.stdout)
        self.assertEqual(self.run_cli('[{"a":1,"a":2}]', raw=True).returncode, 2)


if __name__ == "__main__":
    unittest.main()
