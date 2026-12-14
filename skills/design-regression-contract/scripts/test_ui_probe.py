"""Unit checks require only stdlib; opt-in smoke uses an existing local browser."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from ui_probe import read_matrix


class Probe(unittest.TestCase):
    def fixture(self, directory):
        root = Path(directory)
        (root / "index.html").write_text("""<!doctype html><style>
body{background:white;color:black}button{margin:30px}
button:focus-visible{outline:2px solid black;outline-offset:2px}
#rail{position:fixed;left:38px;top:32px;width:70px;height:3px;}
</style><button id="go">Continue</button><div id="rail"></div>
<img src="https://offline-fixture.invalid/no.png"><p id="copy">Test</p>""")
        config = root / "matrix.json"
        config.write_text(json.dumps({"entry":"index.html","cases":[
            {"id":"small","width":390,"height":560,"target":"#go","contrast":["#copy"]}
        ]}))
        return config

    def test_input_validation(self):
        with tempfile.TemporaryDirectory() as d:
            config=self.fixture(d)
            self.assertEqual(read_matrix(config)[1].name,"index.html")
            data=json.loads(config.read_text())
            for entry in ["../outside.html",str(config.parent / "index.html")]:
                data["entry"]=entry
                config.write_text(json.dumps(data))
                with self.assertRaises(ValueError):
                    read_matrix(config)

    @unittest.skipUnless(os.environ.get("ASTRA_TEST_CHROMIUM"),"opt-in existing Chromium")
    def test_local_smoke(self):
        with tempfile.TemporaryDirectory() as d:
            config=self.fixture(d)
            out=Path(d)/"receipt.json"; shots=Path(d)/"shots"
            subprocess.run([sys.executable,str(Path(__file__).with_name("ui_probe.py")),str(config),
                            "--browser",os.environ["ASTRA_TEST_CHROMIUM"],"--out",str(out),
                            "--screenshots",str(shots)],check=True)
            case=json.loads(out.read_text())["cases"][0]
            self.assertTrue(case["targetActive"])
            self.assertEqual(case["tabPath"],["body","#go"])
            self.assertTrue(case["outline"]["present"])
            self.assertEqual(case["contrast"][0]["ratio"],21)
            self.assertEqual(case["overflowPx"],0)
            self.assertIn("https://offline-fixture.invalid",case["blocked"])
            self.assertTrue((shots/"small.png").is_file())


if __name__=="__main__":
    unittest.main()
