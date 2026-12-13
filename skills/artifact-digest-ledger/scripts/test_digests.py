import hashlib,json,subprocess,sys,tempfile,unittest
from pathlib import Path
SCRIPT=Path(__file__).with_name("digests.py")


class Tests(unittest.TestCase):
    def cli(self,root,*cols):
        return subprocess.run([sys.executable,str(SCRIPT),"--root",str(root),*cols],capture_output=True,text=True)

    def test_sorted_digest(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            (d/"z.txt").write_bytes(b"a")
            (d/"a.txt").write_bytes(b"")
            r=self.cli(d,"z.txt","a.txt")
            self.assertEqual(r.returncode,0,r.stderr)
            vals=json.loads(r.stdout)
            self.assertEqual(vals[0]["bytes"],0)
            self.assertEqual(vals[1]["sha256"],hashlib.sha256(b"a").hexdigest())

    def test_refuse_partial_and_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            d=Path(tmp)
            (d/"real.txt").write_bytes(b"fake")
            (d/"alias.txt").symlink_to(d/"real.txt")
            for name in ("alias.txt","../escape","real.txt","missing"):
                r=self.cli(d,"real.txt",name)
                self.assertEqual(r.returncode,2)
                self.assertFalse(r.stdout)


if __name__=="__main__":
    unittest.main()
