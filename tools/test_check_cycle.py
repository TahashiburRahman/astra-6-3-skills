"""CLI regression tests for skill selection and complete result reporting."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest


class CheckCycleTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "tools").mkdir()
        self.cli = self.root / "tools" / "check_cycle.py"
        shutil.copyfile(Path(__file__).with_name(self.cli.name), self.cli)
        (self.root / "VERSION").write_text("2.2.0\n", encoding="utf-8")
        (self.root / "plugin.json").write_text(json.dumps({
            "name": "astra-skills-lab", "version": "2.2.0", "description": "Fixture plugin",
        }), encoding="utf-8")
        self.make_skill("alpha")
        self.make_skill("beta")

    def make_skill(self, name):
        folder = self.root / "skills" / name
        folder.mkdir(parents=True)
        (folder / "SKILL.md").write_text(
            f"---\nname: {name}\ndescription: Use when testing the validator.\n---\nBody.\n",
            encoding="utf-8",
        )
        (folder / "examples.md").write_text("## First\n\n## Second\n", encoding="utf-8")
        return folder

    def checker(self, name, source):
        scripts = self.root / "skills" / name / "scripts"
        scripts.mkdir()
        (scripts / "test_fixture.py").write_text(source, encoding="utf-8")

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(self.cli), *args], cwd=self.root,
                              capture_output=True, text=True, timeout=10)

    def test_root_and_overlapping_skill_run_each_checker_once(self):
        self.checker("alpha", 'with open("ran", "a") as receipt: receipt.write("run\\n")\n')
        result = self.run_cli("skills/alpha", "skills", "skills/alpha", str(self.root / "skills"))
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(result.stdout.count("PASS alpha\n"), 1)
        self.assertEqual(result.stdout.count("PASS beta\n"), 1)
        self.assertEqual((self.root / "skills/alpha/ran").read_text(encoding="utf-8"), "run\n")
        self.assertIn("2 checked, 2 passed, 0 failed; manifest: passed", result.stdout)

    def test_single_skill_does_not_check_other_directories(self):
        (self.root / "skills/alpha/SKILL.md").unlink()
        result = self.run_cli("skills/beta")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("PASS beta", result.stdout)
        self.assertNotIn("alpha", result.stdout)
        self.assertIn("1 checked, 1 passed, 0 failed; manifest: passed", result.stdout)

    def test_reports_structural_script_and_manifest_failures_and_continues(self):
        (self.root / "VERSION").write_text("2.2.1\n", encoding="utf-8")
        (self.root / "skills/alpha/examples.md").write_text("## Just one\n", encoding="utf-8")
        self.checker("beta", 'raise SystemExit("checker failure")\n')
        self.make_skill("gamma")
        result = self.run_cli("skills/alpha", "skills/beta", "skills/gamma")
        self.assertEqual(result.returncode, 1)
        self.assertIn("FAIL plugin manifest/version: version mismatch", result.stdout)
        self.assertIn("FAIL alpha: need two or three example headings", result.stdout)
        self.assertIn("FAIL beta: scripts/test_fixture.py exited with status 1", result.stdout)
        self.assertIn("checker failure", result.stdout)
        self.assertIn("PASS gamma", result.stdout)
        self.assertIn("3 checked, 1 passed, 2 failed; manifest: failed", result.stdout)

    def test_no_args_checks_manifest_only(self):
        result = self.run_cli()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("0 checked, 0 passed, 0 failed; manifest: passed", result.stdout)


if __name__ == "__main__":
    unittest.main()
