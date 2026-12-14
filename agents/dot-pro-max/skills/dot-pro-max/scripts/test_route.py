import json
from pathlib import Path
import subprocess
import sys
import unittest

SCRIPT = Path(__file__).with_name("route.py")


class Routing(unittest.TestCase):
    def test_frozen_cases(self):
        cases = (
            (["question", "--parallel-slots", "6"], "quick", []),
            (["docs", "--parallel-slots", "8"], "quick", []),
            (["plan"], "quick", []),
            (["research", "--verify", "--parallel-slots", "1"], "verify", ["researcher"]),
            (["build", "--parallel-slots", "10"], "verify", ["builder", "qa_tester"]),
            (["release", "--parallel-slots", "8"], "verify", ["qa_tester", "defensive_reviewer"]),
            (["release"], "verify", []),
            (["release", "--parallel-slots", "2", "--solo"], "verify", []),
            (["docs", "--verify", "--parallel-slots", "3"], "verify", ["qa_tester", "docs_writer"]),
            (["question", "--council"], "council", []),
            (["plan", "--council", "--parallel-slots", "1"], "council", ["evidence_first"]),
            (["release", "--council", "--parallel-slots", "30"], "council",
             ["evidence_first", "edge_case_first", "alternate_method", "smallest_usable", "acceptance_first"]),
        )
        for args, mode, helpers in cases:
            with self.subTest(args=args):
                output = subprocess.check_output([sys.executable, SCRIPT, *args], text=True)
                actual = json.loads(output)
                self.assertEqual((actual["mode"], actual["suggested_helpers"]), (mode, helpers))
                self.assertEqual(actual["independent_review_available"], bool(helpers))
                self.assertEqual(actual["release_checklist_required"], args[0] == "release")
                self.assertFalse(actual["authorizes_external_action"])

    def test_negative_slots(self):
        result = subprocess.run([sys.executable, SCRIPT, "release", "--parallel-slots", "-1"],
                                capture_output=True)
        self.assertEqual(result.returncode, 2)


if __name__ == "__main__":
    unittest.main(verbosity=2)
