import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("compare.py")


def case(key, before, after, critical=False, holdout=False):
    return dict(id=key, baseline=before, candidate=after, critical=critical, holdout=holdout)


class Tests(unittest.TestCase):
    def cli(self, rows):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "grades.json"
            path.write_text(json.dumps(rows), encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(path)], capture_output=True, text=True)

    def test_gain_keeps_held_out_constraint(self):
        run = self.cli([case("totals", "fail", "pass"), case("empty", "pass", "pass", True, True)])
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout)["disposition"], "eligible-for-human-review")

    def test_gain_cannot_mask_critical_regression(self):
        run = self.cli([case("tone", "fail", "pass"), case("estimate", "pass", "fail", True, True)])
        self.assertEqual(run.returncode, 1)
        report = json.loads(run.stdout)
        self.assertEqual(report["regressions"], ["estimate"])
        self.assertEqual(report["critical_not_passing"], ["estimate"])

    def test_timeout_not_silently_dropped(self):
        run = self.cli([case("totals", "fail", "pass"), case("holdout", "pass", "unknown", True, True)])
        self.assertEqual(run.returncode, 1)
        report = json.loads(run.stdout)
        self.assertEqual(report["incomplete_pairs"], ["holdout"])
        self.assertEqual(report["complete_holdouts"], 0)

    def test_invalid_duplicate_id(self):
        a = case("x", "pass", "pass")
        self.assertEqual(self.cli([a, a]).returncode, 2)


if __name__ == "__main__":
    unittest.main()
