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

    def patch(self, *selectors, expect="Old & text", replace="Updated <text> ✓", shape=7, slide=2):
        return self.run_cli("patch", self.input, self.output, "--slide", slide,
                            "--shape-id", shape, "--expect", expect, "--replace", replace, *selectors)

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

    def assert_only_payload(self, old, new):
        original = self.input.read_bytes()
        self.assertFalse(self.output.read_bytes() == original)
        with ZipFile(self.output) as z:
            self.assertEqual(z.namelist(), list(self.parts))
            self.assertEqual(z.comment, b"keep this ZIP comment")
            for name, payload in self.parts.items():
                if name == "ppt/slides/slide1.xml":
                    self.assertEqual(payload.count(old), 1)
                    payload = payload.replace(old, new, 1)
                self.assertEqual(z.read(name), payload, name)

    def test_bullet_exact_mixed_format_run_and_direct_listing(self):
        bulleted = (
            '<a:p><a:pPr lvl="1"><a:buChar char="•"/></a:pPr>'
            '<a:r><a:rPr b="1"/><a:t>Retain bold</a:t></a:r>'
            '<a:r><a:rPr i="1"/><a:t>Old item</a:t></a:r></a:p>'
        ).encode()
        raw = slide().replace(b"</p:txBody>", bulleted + b"</p:txBody>")
        self.parts["ppt/slides/slide1.xml"] = raw
        self.write()
        self.assertEqual(self.patch(expect="Old item").returncode, 2)
        self.assertFalse(self.output.exists())
        listed = self.run_cli("list", self.input, "--slide", 2, "--details")
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(json.loads(listed.stdout)["eligible_runs"][-1],
                         {"shape_id": "7", "name": "Deadline", "paragraph": 2, "run": 2,
                          "text": "Old item"})
        result = self.patch("--paragraph", 2, "--run", 2, expect="Old item")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["paragraph"], 2)
        self.assert_only_payload(b"Old item", "Updated &lt;text&gt; ✓".encode())

    def table(self, merged=False, ragged=False):
        def cell(value, attrs=""):
            return ('<a:tc' + attrs + '><a:txBody><a:bodyPr/><a:lstStyle/><a:p>'
                    '<a:r><a:t>' + value + '</a:t></a:r></a:p></a:txBody><a:tcPr/></a:tc>')
        row1 = cell("Leave heading") + ("" if ragged else cell("Leave neighbor"))
        row2 = cell("Leave row") + cell("Old cell", ' hMerge="1"' if merged else "")
        frame = (
            '<p:graphicFrame><p:nvGraphicFramePr><p:cNvPr id="8" name="Sales Table"/>'
            '<p:cNvGraphicFramePr/><p:nvPr/></p:nvGraphicFramePr><p:xfrm/>'
            f'<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/table"><a:tbl><a:tblPr/>'
            '<a:tblGrid><a:gridCol w="100"/><a:gridCol w="100"/></a:tblGrid>'
            f'<a:tr h="100">{row1}</a:tr><a:tr h="100">{row2}</a:tr>'
            '</a:tbl></a:graphicData></a:graphic></p:graphicFrame>'
        )
        return slide().replace(b"</p:spTree>", frame.encode() + b"</p:spTree>")

    def test_patch_table_cell_without_editing_neighbors(self):
        self.parts["ppt/slides/slide1.xml"] = self.table()
        self.write()
        self.assertEqual(self.patch(shape=8, expect="Old cell").returncode, 2)
        self.assertFalse(self.output.exists())
        listed = self.run_cli("list", self.input, "--slide", 2, "--details")
        self.assertEqual(listed.returncode, 0, listed.stderr)
        self.assertEqual(json.loads(listed.stdout)["eligible_runs"][-1],
                         {"shape_id": "8", "name": "Sales Table", "row": 2, "column": 2,
                          "paragraph": 1, "run": 1, "text": "Old cell"})
        result = self.patch("--row", 2, "--column", 2, shape=8, expect="Old cell",
                            replace="62 & 15")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["column"], 2)
        self.assert_only_payload(b"Old cell", b"62 &amp; 15")

    def test_refuses_invalid_selectors_and_stale_cell(self):
        self.parts["ppt/slides/slide1.xml"] = self.table()
        self.write()
        for flags, shape, value in [
            (["--row", 2], 8, "Old cell"),
            (["--row", 2, "--column", 3], 8, "Old cell"),
            (["--row", 0, "--column", 1], 8, "Old cell"),
            (["--row", 2, "--column", 2], 8, "Stale cell"),
            (["--row", 2, "--column", 2, "--paragraph", 1], 8, "Old cell"),
            (["--paragraph", 1, "--run", 2], 7, "Old & text"),
            (["--row", 1, "--column", 1], 7, "Old & text"),
        ]:
            with self.subTest(flags=flags, shape=shape):
                self.assertEqual(self.patch(*flags, shape=shape, expect=value).returncode, 2)
                self.assertFalse(self.output.exists())

    def test_refuses_merged_ragged_and_duplicate_id_tables(self):
        # The span anchor covers an apparently unmerged target. The
        # inconsistent metadata must not make that cell patchable.
        malformed_span = self.table().replace(b"<a:tc><a:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:t>Leave row",
                                              b'<a:tc gridSpan="2"><a:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:t>Leave row')
        self.assertIn(b'gridSpan="2"', malformed_span)
        for raw in (self.table(merged=True), self.table(ragged=True), malformed_span,
                    self.table().replace(b'id="8"', b'id="07"')):
            self.parts["ppt/slides/slide1.xml"] = raw
            self.write()
            target_id = 7 if b'id="07"' in raw else 8
            result = self.patch("--row", 2, "--column", 2, shape=target_id, expect="Old cell")
            self.assertEqual(result.returncode, 2)
            self.assertFalse(self.output.exists())

    def test_refuses_field_and_group_text(self):
        field = slide().replace(b"<a:r><a:rPr", b"<a:fld><a:rPr").replace(b"</a:r>", b"</a:fld>")
        grouped = slide().replace(b"<p:sp>", b'<p:grpSp><p:nvGrpSpPr><p:cNvPr id="12" name="group"/></p:nvGrpSpPr><p:sp>').replace(b"</p:sp>", b"</p:sp></p:grpSp>")
        for raw in (field, grouped):
            self.parts["ppt/slides/slide1.xml"] = raw
            self.write()
            self.assertEqual(self.patch("--paragraph", 1, "--run", 1).returncode, 2)
            self.assertFalse(self.output.exists())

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
