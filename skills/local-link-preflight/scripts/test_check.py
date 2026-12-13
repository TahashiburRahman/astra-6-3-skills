import json,subprocess,sys,tempfile,unittest
from pathlib import Path
SCRIPT=Path(__file__).with_name("check.py")


class Tests(unittest.TestCase):
    def cli(self,text):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)
            (p/"README.md").write_text(text)
            (p/"a b.md").write_text("fictional")
            return subprocess.run([sys.executable,str(SCRIPT),"--root",str(p),"README.md"],
                                  capture_output=True,text=True)

    def test_good_encoding_and_skips(self):
        r=self.cli("[ok](a%20b.md) [hash](#hi) [external](https://example.invalid)\n"
                   "```md\n[ignored](oops.md)\n```")
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),{"checked":1,"skipped":2,"issues":[]})

    def test_missing_and_escape(self):
        r=self.cli("[miss](missing.md)\n[e](../secret.md)")
        self.assertEqual(r.returncode,1,r.stderr)
        self.assertEqual([q["status"] for q in json.loads(r.stdout)["issues"]],
                         ["missing","escaping-root"])


if __name__=="__main__":
    unittest.main()
