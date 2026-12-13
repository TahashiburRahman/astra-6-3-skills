import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("check.py")


class Tests(unittest.TestCase):
    def cli(self, raw, *args):
        with tempfile.TemporaryDirectory() as temp:
            path=Path(temp)/"fake.srt"
            path.write_bytes(raw.encode("utf-8-sig"))
            return subprocess.run([sys.executable,str(SCRIPT),str(path),*args],capture_output=True,text=True)

    def test_adjacent_tagged_cues(self):
        r=self.cli("1\r\n00:00:00,000 --> 00:00:01,000\r\n<b>hey</b>\r\n\r\n2\r\n00:00:01,000 --> 00:00:02,000\r\nyes","--max-cps","3")
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout)["cues"],2)

    def test_overlap_density_and_privacy(self):
        r=self.cli("1\n00:00:00,000 --> 00:00:03,000\nHello\n\n2\n00:00:02,500 --> 00:00:03,000\nFictional phrase","--max-cps","5")
        self.assertEqual(r.returncode,1)
        flags=json.loads(r.stdout)["issues"][0]["flags"]
        self.assertIn("overlap-or-unsorted",flags)
        self.assertIn("dense-cue",flags)
        self.assertNotIn("Fictional",r.stdout)

    def test_bad_timestamp(self):
        self.assertEqual(self.cli("1\n00:61:00,000 --> 00:00:01,000\nhey").returncode,2)


if __name__ == "__main__":
    unittest.main()
