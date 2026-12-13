import itertools
from pathlib import Path
import subprocess
import sys
import unittest
from xml.etree import ElementTree

SCRIPT=Path(__file__).with_name("circles.py")


class Tests(unittest.TestCase):
    def call(self,*args):
        return subprocess.run([sys.executable,str(SCRIPT),*args],capture_output=True,text=True)

    def test_reproducible_geometry(self):
        args=("--seed","42","--reserve","20","20","120","60","--count","16")
        a=self.call(*args)
        self.assertEqual(a.returncode,0,a.stderr)
        self.assertEqual(a.stdout,self.call(*args).stdout)
        circles=[tuple(int(c.get(k)) for k in ("cx","cy","r"))
                 for c in ElementTree.fromstring(a.stdout)
                 if c.tag.endswith("circle")]
        self.assertEqual(len(circles),16)
        for x,y,r in circles:
            near_x=max(20,min(x,140)); near_y=max(20,min(y,80))
            self.assertGreaterEqual((x-near_x)**2+(y-near_y)**2,(r+6)**2)
            self.assertTrue(r+8 <= x <= 400-r-8 and r+8 <= y <= 300-r-8)
        for (x,y,r),(u,v,s) in itertools.combinations(circles,2):
            self.assertGreaterEqual((x-u)**2+(y-v)**2,(r+s+6)**2)

    def test_underfill_is_explicit(self):
        a=self.call("--width","32","--height","32","--reserve","0","0","32","32")
        self.assertEqual(a.returncode,1)
        self.assertIn("Underfilled: placed 0",a.stderr)

    def test_invalid_rect(self):
        self.assertEqual(self.call("--reserve","0","0","800","300").returncode,2)


if __name__=="__main__":
    unittest.main()
