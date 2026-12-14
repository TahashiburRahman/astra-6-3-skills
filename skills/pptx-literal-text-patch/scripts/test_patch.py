"""Run the exact CLI on small synthetic PPTX packages."""
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZIP_DEFLATED, ZipFile

SCRIPT = Path(__file__).with_name("patch.py")
P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
RR = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
PT = "application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"


def slide(text="Old &amp; text", *, second_run=False, extra_shape=False):
    extra = "<a:r><a:t>suffix</a:t></a:r>" if second_run else ""
    shape = (
        '<p:sp><p:nvSpPr><p:cNvPr id="7" name="Deadline"/>'
        '<p:cNvSpPr/><p:nvPr/></p:nvSpPr><p:spPr/><p:txBody>'
        f'<a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr b="1"/><a:t>{text}</a:t></a:r>{extra}'
        '</a:p></p:txBody></p:sp>'
    )
    return (f'<p:sld xmlns:p="{P}" xmlns:a="{A}"><p:cSld><p:spTree>'
            '<p:nvGrpSpPr/><p:grpSpPr/><!-- untouched formatting -->\n  '
            f'{shape}{shape if extra_shape else ""}</p:spTree></p:cSld></p:sld>').encode()


class PatchCli(unittest.TestCase):
    def setUp(self):
        t = TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.env = Path(t.name)
        self.input = self.env / "original.pptx"
        self.output = self.env / "output.pptx"
        self.parts = {
            "[Content_Types].xml": (
                f'<Types xmlns="{CT}"><Override PartName="/ppt/presentation.xml" ContentType="{PT}"/></Types>'
            ).encode(),
            "ppt/presentation.xml": (
                f'<p:presentation xmlns:p="{P}" xmlns:r="{R}"><p:sldIdLst>'
                '<p:sldId id="256" r:id="rId8"/><p:sldId id="257" r:id="rId3"/>'
                '</p:sldIdLst></p:presentation>'
            ).encode(),
            "ppt/_rels/presentation.xml.rels": (
                f'<Relationships xmlns="{RR}"><Relationship Id="rId3" Target="slides/slide1.xml" Type="{R}/slide"/>'
                f'<Relationship Id="rId8" Target="slides/slide2.xml" Type="{R}/slide"/></Relationships>'
            ).encode(),
            "ppt/slides/slide1.xml": slide(),
            "ppt/slides/slide2.xml": slide("different"),
            "ppt/notesSlides/notesSlide1.xml": b"Keep notes exactly\r\n",
            "ppt/media/image1.png": b"opaque asset bytes",
            "docProps/core.xml": b"<properties/>",
        }

    def write(self):
        with ZipFile(self.input, "w", ZIP_DEFLATED) as z:
            z.comment = b"keep this ZIP comment"
            for name, payload in self.parts.items():
                z.writestr(name, payload)

    def run_cli(self, *args):
        return subprocess.run([sys.executable, str(SCRIPT), *map(str, args)],
                              capture_output=True, text=True, encoding="utf-8")

    def patch(self, expect="Old & text", replace="Updated <text> ✓", shape=7, slide=2):
        return self.run_cli("patch", self.input, self.output, "--slide", slide,
                            "--shape-id", shape, "--expect", expect, "--replace", replace)

    def test_slide_order_and_exact_bytes(self):
        self.write()
        original = self.input.read_bytes()
        listing = self.run_cli("list", self.input, "--slide", 2)
        self.assertEqual(listing.returncode, 0, listing.stderr)
        self.assertEqual(json.loads(listing.stdout)["eligible_shapes"],
                         [{"shape_id": "7", "name": "Deadline", "text": "Old & text"}])
        run = self.patch()
        self.assertEqual(run.returncode, 0, run.stderr)
        self.assertEqual(json.loads(run.stdout)["changed_part"], "ppt/slides/slide1.xml")
        self.assertEqual(original, self.input.read_bytes())
        with ZipFile(self.output) as z:
            self.assertEqual(z.comment, b"keep this ZIP comment")
            self.assertEqual(z.namelist(), list(self.parts))
            for name, value in self.parts.items():
                if name == "ppt/slides/slide1.xml":
                    value = value.replace(b"Old &amp; text", "Updated &lt;text&gt; ✓".encode())
                self.assertEqual(z.read(name), value, name)

    def test_refuses_stale_and_existing_output(self):
        self.write()
        result = self.patch(expect="stale")
        self.assertIn("expected text does not match", result.stderr)
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.output.exists())
        self.output.write_bytes(b"existing output")
        result = self.patch()
        self.assertIn("output already exists", result.stderr)
        self.assertEqual(self.output.read_bytes(), b"existing output")

    def test_refuses_multiple_runs_and_duplicate_shape_ids(self):
        for raw in (slide(second_run=True), slide(extra_shape=True)):
            self.parts["ppt/slides/slide1.xml"] = raw
            self.write()
            self.assertNotEqual(self.patch().returncode, 0)
            self.assertFalse(self.output.exists())

    def test_refuses_dtd_signed_macro_and_unsupported_path(self):
        for name, payload in (
            ("ppt/slides/slide1.xml", b"<!DOCTYPE sld>" + slide()),
            ("_xmlsignatures/sig1.xml", b"signature placeholder"),
            ("ppt/vbaProject.bin", b"macro placeholder"),
            ("../outside.xml", b"not a valid package path"),
        ):
            with self.subTest(name=name):
                old = self.parts.copy()
                self.parts[name] = payload
                self.write()
                self.parts = old
                self.assertNotEqual(self.patch().returncode, 0)
                self.assertFalse(self.output.exists())

    def test_invalid_slide_shape_and_replacement(self):
        self.write()
        for options in (dict(slide=3), dict(shape=8), dict(replace="\tvalue"),
                        dict(replace="new\nline"), dict(replace="Old & text")):
            with self.subTest(options=options):
                self.assertNotEqual(self.patch(**options).returncode, 0)
                self.assertFalse(self.output.exists())


if __name__ == "__main__":
    unittest.main()
