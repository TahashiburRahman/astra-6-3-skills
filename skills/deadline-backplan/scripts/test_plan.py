"""Exercise the published command and dependency/clock failure cases."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("plan.py")


class Tests(unittest.TestCase):
    def invoke(self, tasks, deadline="2026-08-01T17:00:00+06:00"):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / "case.json"
            file.write_text(json.dumps({"deadline": deadline, "as_of": "2026-08-01T08:30:00Z", "tasks": tasks}))
            return subprocess.run([sys.executable, str(SCRIPT), str(file)], capture_output=True, text=True)

    def test_parallel_and_timezone(self):
        out = self.invoke([{"id": "review", "minutes": 30, "after": ["write", "design"]},
                           {"id": "write", "minutes": 90}, {"id": "design", "minutes": 40}])
        self.assertEqual(out.returncode, 0, out.stderr)
        data = json.loads(out.stdout)
        self.assertEqual(data["remaining_margin_minutes"], 30)
        self.assertEqual({r["id"]: r["latest_start_utc"][11:16] for r in data["tasks"]},
                         {"design": "09:50", "write": "09:00", "review": "10:30"})

    def test_late(self):
        data = json.loads(self.invoke([{"id": "solo", "minutes": 151}]).stdout)
        self.assertEqual(data["remaining_margin_minutes"], -1)

    def test_reject_cycle_missing_and_ambiguous_clock(self):
        cases = [
            self.invoke([{"id": "x", "minutes": 0, "after": ["x"]}]),
            self.invoke([{"id": "x", "minutes": 1, "after": ["unknown"]}]),
            self.invoke([{"id": "x", "minutes": 1}], "2026-08-01T17:00:00"),
        ]
        for out in cases:
            self.assertEqual(out.returncode, 2)
            self.assertFalse(out.stdout)


if __name__ == "__main__":
    unittest.main()
