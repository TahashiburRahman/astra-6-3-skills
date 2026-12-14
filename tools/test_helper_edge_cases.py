"""Repeatable synthetic CLI edge matrix for retained file and path helpers."""
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

REPO = Path(__file__).resolve().parents[1]
UNICODE = "বাংলা-é"
FILES = {
    "caption-timing-preflight": "check",
    "data-shape-preflight": "preflight",
    "local-link-preflight": "check",
    "reversible-file-plan": "plan",
}
CORPUS = {
    "caption-timing-preflight": ("srt", f"1\n00:00:01,000 --> 00:00:02,000\n{UNICODE}\n"),
    "data-shape-preflight": ("csv", f"name,code\n{UNICODE},0001\n"),
    "reversible-file-plan": ("json", {"inventory": [UNICODE], "moves": [[UNICODE, "renamed"]]}),
}


class HelperEdgeCases(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.outer = Path(tmp.name)
        self.root = self.outer / "root"
        self.root.mkdir()

    def put(self, name, data):
        path = self.root / name
        if isinstance(data, bytes):
            path.write_bytes(data)
        else:
            path.write_text(data if isinstance(data, str) else json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return path

    def symlink(self, path, target, is_dir=False):
        try:
            path.symlink_to(target, target_is_directory=is_dir)
        except (OSError, NotImplementedError) as err:
            self.skipTest(f"symlinks unavailable: {err}")

    def cli(self, skill, *args, rc=0):
        path = REPO / "skills" / skill / "scripts" / (FILES[skill] + ".py")
        result = subprocess.run([sys.executable, str(path), *map(str, args)],
                                cwd=self.outer, capture_output=True, text=True,
                                encoding="utf-8", errors="replace", timeout=3,
                                env={**os.environ, "PYTHONIOENCODING": "utf-8"})
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode, rc, (result.stderr, result.stdout[:200]))
        if rc == 2:
            self.assertEqual(result.stdout, "")
            self.assertTrue(result.stderr.strip())
        return result.stdout

    def test_direct_file_empty_wrong_and_unicode(self):
        for skill, (suffix, input_data) in CORPUS.items():
            good = self.put(f"{UNICODE}.{suffix}", input_data)
            with self.subTest(skill=skill, case="Unicode"):
                json.loads(self.cli(skill, good))
            for label, path in (
                ("empty", self.put("empty", "")),
                ("missing", self.root / "absent"),
                ("directory", self.root),
                ("invalid UTF-8", self.put("malformed", b"\xff")),
            ):
                with self.subTest(skill=skill, case=label):
                    self.cli(skill, path, rc=2)

    def test_direct_file_explicit_symlink(self):
        for skill, (suffix, data) in CORPUS.items():
            with self.subTest(skill=skill):
                target = self.put(f"target.{suffix}", data)
                link = self.root / f"link.{suffix}"
                self.symlink(link, target)
                self.assertEqual(self.cli(skill, target), self.cli(skill, link))
                link.unlink()
                self.symlink(link, self.root / "missing")
                self.cli(skill, link, rc=2)
                link.unlink()

    @unittest.skipUnless(hasattr(os, "mkfifo"), "FIFO unavailable")
    def test_file_helpers_reject_non_regular_inputs(self):
        fifo = self.root / "pipe.md"
        os.mkfifo(fifo)
        for skill in (*CORPUS, "local-link-preflight"):
            with self.subTest(skill=skill):
                args = (fifo,) if skill in CORPUS else ("--root", self.root, fifo.name)
                self.cli(skill, *args, rc=2)

    def test_oversized_or_large_direct_file_input(self):
        deep = self.put("deep.json", "[" * 10_000 + "0" + "]" * 10_000)
        for skill, (suffix, _) in CORPUS.items():
            if suffix == "json":
                with self.subTest(skill=skill):
                    self.cli(skill, deep, rc=2)
        large_cue = self.put("large.srt", "1\n00:00:01,000 --> 00:00:02,000\n" + "a" * 130_000)
        self.cli("caption-timing-preflight", large_cue, "--max-line", "40", rc=1)
        large_field = self.put("large.csv", "column\n" + "a" * (csv.field_size_limit() + 1))
        self.cli("data-shape-preflight", large_field, rc=2)

    def test_surrogate_output(self):
        # JSON escapes can create non-Unicode scalars even when the file is UTF-8.
        path = self.put("escaped.json", r'{"inventory":["\ud800"],"moves":[["\ud800","renamed"]]}')
        self.cli("reversible-file-plan", path, rc=2)

    def test_links(self):
        skill = "local-link-preflight"
        def run(name, rc=0):
            return json.loads(self.cli(skill, "--root", self.root, name, rc=rc))
        self.assertEqual(run(self.put("empty.md", "").name), {"checked": 0, "skipped": 0, "issues": []})
        path = self.put(f"{UNICODE}.md", f"[local]({UNICODE}.txt)\n" + "ignored\n" * 200_000)
        self.put(f"{UNICODE}.txt", "")
        self.assertEqual(run(path.name)["checked"], 1)
        broken = self.put("missing.md", "[bad](absent.txt)")
        self.assertEqual(run(broken.name, 1)["issues"][0]["status"], "missing")
        self.cli(skill, "--root", self.root, "absent.md", rc=2)
        self.cli(skill, "--root", self.root, f"{UNICODE}.txt", rc=2)

    def test_links_symlink_containment(self):
        skill = "local-link-preflight"
        outside = self.outer / "outside.md"
        outside.write_text("[secret](ignore.txt)", encoding="utf-8")
        alias = self.root / "external.md"
        self.symlink(alias, outside)
        self.cli(skill, "--root", self.root, alias.name, rc=2)
        path = self.put("report.md", "[external](external.md)")
        result = json.loads(self.cli(skill, "--root", self.root, path.name, rc=1))
        self.assertEqual(result["issues"][0]["status"], "escaping-root")
        safe = self.put("safe.md", "")
        link = self.root / "safe-alias.md"
        self.symlink(link, safe)
        self.assertEqual(json.loads(self.cli(skill, "--root", self.root, link.name))["checked"], 0)

if __name__ == "__main__":
    unittest.main()
