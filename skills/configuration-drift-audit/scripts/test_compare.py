import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("compare.py")


class Tests(unittest.TestCase):
    def run_cli(self, raw):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "snapshot.json"
            p.write_text(raw, encoding="utf-8")
            return subprocess.run([sys.executable, str(SCRIPT), str(p)], text=True, capture_output=True)

    def test_missing_null_and_type(self):
        data = {"expected": {"app": {"mode": "fake-alpha", "verbose": False, "value": None}},
                "observed": {"app": {"mode": "fake-beta", "verbose": 0}},
                "paths": [["app", "mode"], ["app", "verbose"], ["app", "value"]]}
        out = self.run_cli(json.dumps(data))
        self.assertEqual(out.returncode, 1, out.stderr)
        self.assertEqual([r["status"] for r in json.loads(out.stdout)],
                         ["value-changed", "type-changed", "missing-observed"])
        self.assertNotIn("fake-", out.stdout)

    def test_match(self):
        data = {"expected": {"k": None}, "observed": {"k": None}, "paths": [["k"]]}
        self.assertEqual(self.run_cli(json.dumps(data)).returncode, 0)

    def test_refuse_ambiguous_input(self):
        for raw in ('{"paths":[],"paths":[],"expected":{},"observed":{}}',
                    '{"expected":{"x":NaN},"observed":{},"paths":[["x"]]}'):
            out = self.run_cli(raw)
            self.assertEqual(out.returncode, 2)
            self.assertEqual(out.stdout, "")


if __name__ == "__main__":
    unittest.main()
