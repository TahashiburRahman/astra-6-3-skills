import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("crop.py")


class Tests(unittest.TestCase):
    def cli(self, boxes, targets):
        with tempfile.TemporaryDirectory() as d:
            f = Path(d) / "crop.json"
            f.write_text(json.dumps({"canvas":[1600,1200],"protect":boxes,"targets":targets}))
            return subprocess.run([sys.executable,str(SCRIPT),str(f)],capture_output=True,text=True)

    def test_edge_fit_and_exact_ratio(self):
        r = self.cli([[600,0,20,10]], {"wide":[1920,1080]})
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)["wide"]["crop"],[0,0,1600,900])

    def test_alternatives_are_reported_separately(self):
        r = self.cli([[5,20,10,10],[1490,20,10,10]], {"portrait":[9,16],"wide":[16,9]})
        self.assertEqual(r.returncode,1)
        obj=json.loads(r.stdout)
        self.assertEqual(obj["portrait"],{"status":"recomposition-required"})
        self.assertEqual(obj["wide"]["status"],"fit")

    def test_invalid_box_rejected(self):
        r=self.cli([[1599,10,3,4]], {"wide":[16,9]})
        self.assertEqual(r.returncode,2)
        self.assertFalse(r.stdout)


if __name__ == "__main__":
    unittest.main()
