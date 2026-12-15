from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import json
import unittest

from build_packs import ROOT, package_entries, write_pack


class RepositoryPackCoverage(unittest.TestCase):
    def test_named_packs_cover_all_repository_skills(self):
        specs = json.loads((ROOT / "packs.json").read_text(encoding="utf-8"))
        on_disk = {
            path.parent.name
            for path in (ROOT / "skills").glob("*/SKILL.md")
            if path.is_file()
        }
        packed = {skill for spec in specs.values() for skill in spec["skills"]}

        self.assertEqual(
            sorted(on_disk - packed), [],
            "Skill entrypoints missing from named packs",
        )
        self.assertEqual(
            sorted(packed - on_disk), [],
            "Named pack members without matching skill entrypoints",
        )


class Bundles(unittest.TestCase):
    def setUp(self):
        self.temp=TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root=Path(self.temp.name)
        for name in ("included","excluded"):
            path=self.root/"skills"/name
            path.mkdir(parents=True)
            (path/"SKILL.md").write_text(name)
            (path/".local-secret-mock.txt").write_text("fake")
        (self.root/"VERSION").write_text("0.18.0\n")
        (self.root/"plugin.json").write_text(json.dumps({
            "name": "astra-skills-lab",
            "author": {"name": "Tahashibur Rahman"},
            "extensions": {"com.openai": {"interface": {"developerName": "Tahashibur Rahman"}}},
        }))
        (self.root/"LICENSE").write_text("synthetic license fixture")
        self.spec={"description":"A fictional tool pack","skills":["included"]}

    def test_exact_allowlist_manifest_license_and_reproducibility(self):
        entries=package_entries(self.root,"astra-test",self.spec)
        a,b=(self.root/name for name in ("a.zip","b.zip"))
        write_pack(a,entries)
        write_pack(b,entries)
        self.assertEqual(a.read_bytes(),b.read_bytes())
        with ZipFile(a) as z:
            self.assertEqual(z.namelist(),["LICENSE","plugin.json","skills/included/SKILL.md"])
            self.assertEqual(json.loads(z.read("plugin.json"))["version"],"0.18.0")
            manifest = json.loads(z.read("plugin.json"))
            self.assertEqual(manifest["author"]["name"], "Tahashibur Rahman")
            self.assertEqual(manifest["extensions"]["com.openai"]["interface"]["developerName"],
                             "Tahashibur Rahman")
            credit = "Original developer: Tahashibur Rahman."
            interface = manifest["extensions"]["com.openai"]["interface"]
            for value in (manifest["description"], interface["shortDescription"], interface["longDescription"]):
                self.assertTrue(value.startswith(credit))
            self.assertIn(b"license",z.read("LICENSE"))

    def test_reject_missing_license_and_unlisted_paths(self):
        with self.assertRaises(ValueError):
            package_entries(self.root,"astra-test",{**self.spec,"skills":["../other"]})
        (self.root/"LICENSE").unlink()
        with self.assertRaises(ValueError):
            package_entries(self.root,"astra-test",self.spec)

    def test_symlink_refused(self):
        (self.root/"skills"/"included"/"outside.txt").symlink_to(self.root/"VERSION")
        with self.assertRaises(ValueError):
            package_entries(self.root,"astra-test",self.spec)

    def test_no_overwrite(self):
        out=self.root/"existing.zip"
        out.write_text("preserve")
        with self.assertRaises(FileExistsError):
            write_pack(out,{})
        self.assertEqual(out.read_text(),"preserve")


if __name__=="__main__":
    unittest.main()
