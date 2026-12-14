import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile

import preflight as s


class Preflight(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.folder = Path(self.temp.name)

    def run_scan(self, path, code):
        before = hashlib.sha256(path.read_bytes()).digest()
        run = subprocess.run([sys.executable, str(Path(s.__file__)), str(path)],
                             capture_output=True, text=True, timeout=10)
        self.assertEqual(run.returncode, code, run.stdout)
        self.assertEqual(run.stderr, "")
        self.assertNotIn("DO_NOT_EMIT", run.stdout)
        self.assertEqual(hashlib.sha256(path.read_bytes()).digest(), before)
        return json.loads(run.stdout)

    def office(self, ext, entries):
        required, kind = (
            ("word/document.xml", "wordprocessingml.document") if ext == "docx"
            else ("xl/workbook.xml", "spreadsheetml.sheet")
        )
        ct = (f'<Types xmlns="{s.CONTENT}"><Override PartName="/{required}" '
              f'ContentType="application/vnd.openxmlformats-officedocument.{kind}.main+xml"/></Types>')
        path = self.folder / ("file." + ext)
        with ZipFile(path, "w") as z:
            z.writestr("[Content_Types].xml", ct)
            for name, data in entries.items():
                z.writestr(name, data)
        return path

    def test_word_visible_preview_misses_author_comment_and_deletion(self):
        path = self.office("docx", {
            "word/document.xml": f'<document xmlns="{s.WORD}"><body><p><r><t>Published title</t></r>'
            '<del><r><delText>DO_NOT_EMIT private draft</delText></r></del></p></body></document>',
            "word/comments.xml": f'<comments xmlns="{s.WORD}"><comment><p><r><t>DO_NOT_EMIT</t>'
            '</r></p></comment></comments>',
            "docProps/core.xml": f'<coreProperties xmlns="{s.CORE}" xmlns:dc="{s.DC}">'
            '<dc:creator>DO_NOT_EMIT</dc:creator><lastModifiedBy>DO_NOT_EMIT</lastModifiedBy></coreProperties>',
        })
        result = self.run_scan(path, 1)
        self.assertEqual(result["findings"], {"office_author_fields": 2, "word_comments": 1,
                                              "word_revision_markers": 1})

    def test_excel_flags_two_hidden_sheet_states_and_both_comment_types(self):
        path = self.office("xlsx", {
            "xl/workbook.xml": f'<workbook xmlns="{s.SHEET}"><sheets><sheet name="Published"/>'
            '<sheet name="DO_NOT_EMIT" state="hidden"/><sheet state="veryHidden"/></sheets></workbook>',
            "xl/comments/comment1.xml": f'<comments xmlns="{s.SHEET}"><commentList><comment ref="A1"/>'
            '</commentList></comments>',
            "xl/threadedComments/threadedComment1.xml": f'<ThreadedComments xmlns="{s.THREAD}">'
            '<threadedComment ref="B2"/></ThreadedComments>',
        })
        self.assertEqual(self.run_scan(path, 1)["findings"],
                         {"excel_comments": 2, "excel_hidden_sheets": 2})

    def test_empty_result_is_not_clearance(self):
        path = self.office("xlsx", {"xl/workbook.xml": f'<workbook xmlns="{s.SHEET}"/>'})
        self.assertEqual(self.run_scan(path, 0),
                         {"status": "no_supported_signal_seen", "findings": {}, "clearance": False})

    def test_dtd_refused_without_echoing_contents(self):
        path = self.office("docx", {"word/document.xml":
            f'<!DOCTYPE document [<!ENTITY x "DO_NOT_EMIT">]><document xmlns="{s.WORD}"/>'})
        self.assertEqual(self.run_scan(path, 2)["status"], "not_scanned")

    def test_encrypted_office_container_refused(self):
        path = self.folder / "encrypted.xlsx"
        path.write_bytes(bytes.fromhex("D0CF11E0A1B11AE1"))
        self.assertEqual(self.run_scan(path, 2)["status"], "not_scanned")

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "optional local pypdf is missing")
    def test_pdf_flags_author_and_pending_redaction_without_unmasking(self):
        from pypdf import PdfWriter
        from pypdf.generic import DictionaryObject, NameObject, TextStringObject, ArrayObject, NumberObject
        w = PdfWriter()
        w.add_blank_page(width=120, height=120)
        w.add_metadata({"/Author": "DO_NOT_EMIT"})
        annot = DictionaryObject()
        for key, value in {"/Type": NameObject("/Annot"), "/Subtype": NameObject("/Redact"),
                           "/Contents": TextStringObject("DO_NOT_EMIT"),
                           "/Rect": ArrayObject([NumberObject(i) for i in (2, 2, 20, 20)])}.items():
            annot[NameObject(key)] = value
        w.add_annotation(0, annot)
        path = self.folder / "paper.pdf"
        with path.open("wb") as f:
            w.write(f)
        self.assertEqual(self.run_scan(path, 1)["findings"],
                         {"pdf_author_fields": 1, "pdf_pending_redaction_annotations": 1})

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "optional local pypdf is missing")
    def test_encrypted_pdf_refused(self):
        from pypdf import PdfWriter
        w = PdfWriter()
        w.add_blank_page(width=120, height=120)
        w.encrypt("synthetic")
        path = self.folder / "encrypted.pdf"
        with path.open("wb") as f:
            w.write(f)
        self.assertEqual(self.run_scan(path, 2)["reason"], "encrypted PDF unsupported")


if __name__ == "__main__":
    unittest.main()
