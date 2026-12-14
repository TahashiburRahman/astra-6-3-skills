import json
from pathlib import Path
import tempfile
import unittest
from zipfile import ZipFile

import patch

PKG = patch.PKGREL
REL = patch.DOCREL
M = patch.MAIN

def fixture(p):
    rela = lambda body: f'<Relationships xmlns="{PKG}">{body}</Relationships>'
    wbs = f'<workbook xmlns="{M}" xmlns:r="{REL}"><sheets><sheet name="Target" r:id="s9"/><sheet name="Witness" r:id="s2"/></sheets></workbook>'
    rels = rela(f'<Relationship Id="s2" Type="{REL}/worksheet" Target="worksheets/witness.xml"/><Relationship Id="rtext" Type="{REL}/sharedStrings" Target="sharedStrings.xml"/><Relationship Id="s9" Type="{REL}/worksheet" Target="/xl/worksheets/target.xml"/>')
    def ws(row):
        return f'<worksheet xmlns="{M}" xmlns:mc="urn:m" xmlns:vendor="urn:v" mc:Ignorable="vendor"><sheetData><row r="2">{row}</row></sheetData></worksheet>'
    target = ws('<c r="A2" t="s" s="7"><v>0</v></c><c r="B2"><v>1.25E2</v></c><c r="C2"><f>1+1</f><v>2</v></c><c r="D2" t="inlineStr"><is><r><t xml:space="preserve"> hi </t></r><r><t>world</t></r></is></c>')
    with ZipFile(p, "w") as z:
        z.writestr("_rels/.rels", rela(f'<Relationship Id="wb" Type="{REL}/officeDocument" Target="xl/workbook.xml"/>'))
        z.writestr("xl/workbook.xml", wbs)
        z.writestr("xl/_rels/workbook.xml.rels", rels)
        z.writestr("xl/sharedStrings.xml", f'<sst xmlns="{M}"><si><r><t>shared </t></r><r><t>label</t></r></si></sst>')
        z.writestr("xl/worksheets/witness.xml", ws('<c r="A2" t="s"><v>0</v></c>'))
        z.writestr("xl/worksheets/target.xml", target)
        z.writestr("opaque/test.dat", b'\x00\xff')
        z.comment = b'preserve this zip comment'

def change(cell, t, old, n, new):
    return {"sheet":"Target", "cell":cell,
            "expected":{"type":t, "value":old}, "replace":{"type":n, "value":new}}

class PatchTest(unittest.TestCase):
    def setUp(self):
        t = tempfile.TemporaryDirectory()
        self.addCleanup(t.cleanup)
        self.src, self.request, self.out = (Path(t.name)/name for name in ("input.xlsx", "edits.json", "out.xlsx"))
        fixture(self.src)

    def apply_changes(self, edits):
        self.request.write_text(json.dumps({"edits":edits}))
        patch.apply(self.src, self.request, self.out)

    def test_exact_text_cross_kind_and_preserved_package(self):
        before = self.src.read_bytes()
        self.apply_changes([change("A2", "string", "shared label", "string", " বাংলা \r\n"),
                            change("B2", "number", 125, "boolean", False),
                            change("D2", "string", " hi world", "number", 2)])
        self.assertEqual(self.src.read_bytes(), before)
        with ZipFile(self.out) as dst, ZipFile(self.src) as src:
            self.assertEqual(src.namelist(), dst.namelist())
            self.assertEqual(src.comment, dst.comment)
            part = "xl/worksheets/target.xml"
            for name in src.namelist():
                if name != part:
                    self.assertEqual(src.read(name), dst.read(name), name)
            self.assertIn(b'mc:Ignorable="vendor"',dst.read(part))
            _, doc = patch.xml(dst, part, M, "worksheet")
            row = patch.only(patch.only(doc, "sheetData"), "row")
            a,b,c,d = patch.children(row, "c")
            self.assertEqual(a.getAttribute("s"), "7")
            self.assertEqual(patch.read_value(a, []), ("string", " বাংলা \r\n"))
            self.assertEqual(patch.read_value(b, []), ("boolean", False))
            self.assertEqual(patch.plain(patch.only(c, "f")), "1+1")
            self.assertEqual(patch.read_value(d, []), ("number", 2))

    def test_stale_is_atomic(self):
        with self.assertRaisesRegex(ValueError, "stale"):
            self.apply_changes([change("A2", "string", "shared label", "string", "new"),
                                change("B2", "number", 126, "number", 130)])
        self.assertFalse(self.out.exists())

    def test_formula_absent_and_duplicate(self):
        for changes, message in [
            ([change("C2", "number", 2, "number", 9)], "formula"),
            ([change("C3", "number", 1, "number", 9)], "not found"),
            ([change("B2", "number", 125, "number", 2)] * 2, "duplicate"),
        ]:
            with self.subTest(message=message), self.assertRaisesRegex(ValueError, message):
                self.apply_changes(changes)
            self.assertFalse(self.out.exists())

    def test_existing_output_unchanged(self):
        self.out.write_bytes(b"existing")
        with self.assertRaisesRegex(ValueError, "already exists"):
            self.apply_changes([change("B2", "number", 125, "number", 9)])
        self.assertEqual(self.out.read_bytes(), b"existing")

if __name__ == "__main__":
    unittest.main()
