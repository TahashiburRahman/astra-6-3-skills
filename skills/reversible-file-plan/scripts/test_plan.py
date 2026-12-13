import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("plan.py")


class Tests(unittest.TestCase):
    def cli(self, inventory, moves):
        with tempfile.TemporaryDirectory() as d:
            file = Path(d) / "records.json"
            file.write_text(json.dumps({"inventory": inventory, "moves": moves}))
            result = subprocess.run([sys.executable, str(SCRIPT), str(file)], cwd=d,
                                    capture_output=True, text=True)
            self.assertEqual(list(Path(d).iterdir()), [file])
            return result

    def test_chain_and_reverse(self):
        result = self.cli(["A.jpg", "B.jpg"], [["A.jpg", "B.jpg"], ["B.jpg", "C.jpg"]])
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout),
                         {"dry_run": True, "forward": [["B.jpg", "C.jpg"], ["A.jpg", "B.jpg"]],
                          "reverse": [["B.jpg", "A.jpg"], ["C.jpg", "B.jpg"]]})

    def test_guardrails(self):
        for inv, moves in [
            (["A", "B"], [["A", "B"], ["B", "A"]]),
            (["A", "B"], [["A", "b"]]),
            (["A"], [["A", "../escape"]]),
            (["A"], [["A", "a"]]),
            (["A"], [["A", "COM1.txt"]]),
            (["Café", "Cafe\u0301"], []),
            (["A", "B"], [["A", "C"], ["B", "c"]]),
        ]:
            with self.subTest(inv=inv, moves=moves):
                result = self.cli(inv, moves)
                self.assertEqual(result.returncode, 2)
                self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
