import json, subprocess, sys, unittest
from pathlib import Path
SCRIPT=Path(__file__).with_name("ratio.py")


class Tests(unittest.TestCase):
    def run_cli(self,*args):
        return subprocess.run([sys.executable,str(SCRIPT),*args],capture_output=True,text=True)

    def test_black_white_and_same(self):
        for a,b,w in [("000000","ffffff",21.0),("FFFFFF","#000000",21.0),("8f8f8f","8F8F8F",1.0)]:
            r=self.run_cli(a,b)
            self.assertEqual(r.returncode,0,r.stderr)
            self.assertAlmostEqual(json.loads(r.stdout)["ratio"],w)

    def test_do_not_round_before_check(self):
        r=self.run_cli("777777","ffffff","--minimum","4.5")
        self.assertEqual(r.returncode,1)
        self.assertFalse(json.loads(r.stdout)["passes"])

    def test_alpha_and_nonfinite_refused(self):
        for args in [("77777788","ffffff"),("777777","ffffff","--minimum","NaN")]:
            self.assertEqual(self.run_cli(*args).returncode,2)


if __name__=="__main__":
    unittest.main()
