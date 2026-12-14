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
        result = json.loads(run.stdout)
        self.assertIs(result["clearance"], False)
        self.assertIn("not evidence of safe sharing", result["scope_notice"])
        return result

    def office(self, ext, entries):
        required, kind = s.OFFICE_KIND["." + ext]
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

    def test_word_direct_hidden_and_extended_properties(self):
        path = self.office("docx", {
            "word/document.xml": f'<w:document xmlns:w="{s.WORD}"><w:body><w:p>'
                '<w:r><w:rPr><w:vanish/></w:rPr><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:vanish w:val="0"/></w:rPr><w:t>visible</w:t></w:r>'
                '<w:r><w:rPr><w:vanish/></w:rPr><w:br/></w:r></w:p></w:body></w:document>',
            "docProps/app.xml": f'<Properties xmlns="{s.EXTENDED}"><Company>DO_NOT_EMIT</Company>'
                '<Manager>DO_NOT_EMIT</Manager></Properties>',
            "docProps/custom.xml": f'<Properties xmlns="{s.CUSTOM}"><property name="DO_NOT_EMIT"/>'
                '</Properties>',
        })
        self.assertEqual(self.run_scan(path, 1)["findings"], {
            "word_direct_hidden_text_runs": 1, "office_company_fields": 1,
            "office_manager_fields": 1, "office_custom_property_entries": 1,
        })

    def test_word_inherited_vanish_and_direct_override(self):
        path = self.office("docx", {
            "word/document.xml": f'<w:document xmlns:w="{s.WORD}"><w:body>'
                '<w:p><w:pPr><w:pStyle w:val="DO_NOT_EMIT_child"/></w:pPr>'
                '<w:hyperlink><w:r><w:t>DO_NOT_EMIT</w:t></w:r></w:hyperlink>'
                '<w:r><w:rPr><w:vanish w:val="off"/></w:rPr><w:t>visible</w:t></w:r>'
                '<w:r><w:rPr><w:vanish/></w:rPr><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:rStyle w:val="Invisible"/></w:rPr><w:t>visible by toggle</w:t></w:r>'
                '</w:p><w:p><w:r><w:rPr><w:rStyle w:val="Invisible"/></w:rPr>'
                '<w:t>DO_NOT_EMIT</w:t></w:r></w:p></w:body></w:document>',
            "word/styles.xml": f'<w:styles xmlns:w="{s.WORD}">'
                '<w:style w:type="paragraph" w:styleId="DO_NOT_EMIT_parent">'
                '<w:name w:val="DO_NOT_EMIT"/><w:rPr><w:vanish/></w:rPr></w:style>'
                '<w:style w:type="paragraph" w:styleId="DO_NOT_EMIT_child">'
                '<w:basedOn w:val="DO_NOT_EMIT_parent"/><w:rPr><w:vanish w:val="false"/></w:rPr></w:style>'
                '<w:style w:type="character" w:styleId="Invisible">'
                '<w:basedOn w:val="HiddenChar"/><w:rPr/></w:style>'
                '<w:style w:type="character" w:styleId="HiddenChar">'
                '<w:rPr><w:vanish w:val="on"/></w:rPr></w:style></w:styles>',
        })
        self.assertEqual(self.run_scan(path, 1)["findings"], {
            "word_direct_hidden_text_runs": 1, "word_style_hidden_text_runs": 2,
        })

    def test_word_vanish_defaults_and_unresolved_styles(self):
        path = self.office("docx", {
            "word/document.xml": f'<w:document xmlns:w="{s.WORD}"><w:body><w:p>'
                '<w:r><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:rStyle w:val="DO_NOT_EMIT_cycle"/></w:rPr><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:rStyle w:val="Missing"/></w:rPr><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:rStyle w:val="Duplicate"/></w:rPr><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:vanish w:val="DO_NOT_EMIT"/></w:rPr><w:t>DO_NOT_EMIT</w:t></w:r>'
                '<w:r><w:rPr><w:rStyle w:val="Missing"/><w:vanish w:val="0"/></w:rPr>'
                '<w:t>visible</w:t></w:r></w:p></w:body></w:document>',
            "word/styles.xml": f'<w:styles xmlns:w="{s.WORD}">'
                '<w:docDefaults><w:rPrDefault><w:rPr><w:vanish/></w:rPr></w:rPrDefault></w:docDefaults>'
                '<w:style w:type="character" w:styleId="DO_NOT_EMIT_cycle">'
                '<w:basedOn w:val="DO_NOT_EMIT_cycle"/></w:style>'
                '<w:style w:type="character" w:styleId="Duplicate"/>'
                '<w:style w:type="character" w:styleId="Duplicate"/></w:styles>',
        })
        self.assertEqual(self.run_scan(path, 1)["findings"], {
            "word_style_hidden_text_runs": 1, "word_unresolved_hidden_text_runs": 4,
        })

    def test_excel_hidden_rows_and_column_ranges(self):
        path = self.office("xlsx", {
            "xl/workbook.xml": f'<workbook xmlns="{s.SHEET}"/>',
            "xl/worksheets/sheet1.xml": f'<worksheet xmlns="{s.SHEET}"><cols>'
                '<col min="2" max="4" hidden="1"/><col min="5" max="5" hidden="0"/></cols><sheetData>'
                '<row r="1" hidden="true"><c t="inlineStr"><is><t>DO_NOT_EMIT</t></is></c></row>'
                '<row r="2" hidden="false"/></sheetData></worksheet>',
        })
        self.assertEqual(self.run_scan(path, 1)["findings"], {
            "excel_explicit_hidden_column_ranges": 1, "excel_explicit_hidden_rows": 1,
        })

    def test_powerpoint_notes_hidden_slides_and_both_comment_kinds(self):
        path = self.office("pptx", {
            "ppt/presentation.xml": f'<presentation xmlns="{s.PRESENT}"/>',
            "ppt/slides/slide1.xml": f'<sld xmlns="{s.PRESENT}" show="0"/>',
            "ppt/slides/slide2.xml": f'<sld xmlns="{s.PRESENT}" show="true"/>',
            "ppt/notesSlides/notesSlide1.xml": f'<notes xmlns="{s.PRESENT}" xmlns:a="{s.DRAW}">'
                '<cSld><spTree><sp><nvSpPr><nvPr><ph type="body"/></nvPr></nvSpPr><txBody>'
                '<a:p><a:r><a:t>DO_NOT_EMIT</a:t></a:r></a:p></txBody></sp>'
                '<sp><nvSpPr><nvPr><ph type="sldNum"/></nvPr></nvSpPr><txBody>'
                '<a:p><a:r><a:t>1</a:t></a:r></a:p></txBody></sp></spTree></cSld></notes>',
            "ppt/commentAuthors.xml": f'<cmAuthorLst xmlns="{s.PRESENT}"><cmAuthor name="DO_NOT_EMIT"/></cmAuthorLst>',
            "ppt/authors.xml": f'<authorLst xmlns="{s.PPT_MODERN}"><author name="DO_NOT_EMIT"/></authorLst>',
            "ppt/comments/comment1.xml": f'<cmLst xmlns="{s.PRESENT}"><cm><text>DO_NOT_EMIT</text></cm></cmLst>',
            "ppt/comments/modernComment_2.xml": f'<cmLst xmlns="{s.PPT_MODERN}"><cm><reply/></cm></cmLst>',
        })
        self.assertEqual(self.run_scan(path, 1)["findings"], {
            "powerpoint_hidden_slides": 1, "powerpoint_text_note_shapes": 1,
            "powerpoint_comment_author_entries": 2, "powerpoint_comment_entries": 3,
        })

    @unittest.skipUnless(importlib.util.find_spec("pypdf"), "optional local pypdf is missing")
    def test_pdf_markup_and_drawings_not_plain_links(self):
        from pypdf import PdfWriter
        from pypdf.generic import DictionaryObject, NameObject, TextStringObject, ArrayObject, NumberObject
        w = PdfWriter()
        page = w.add_blank_page(width=120, height=120)
        subtypes = ("/StrikeOut", "/Underline", "/Square", "/Ink", "/Polygon", "/Link")
        page[NameObject("/Annots")] = ArrayObject([
            DictionaryObject({
                NameObject("/Type"): NameObject("/Annot"),
                NameObject("/Subtype"): NameObject(subtype),
                NameObject("/Contents"): TextStringObject("DO_NOT_EMIT"),
                NameObject("/Rect"): ArrayObject([NumberObject(i) for i in (2, 2, 20, 20)]),
            }) for subtype in subtypes
        ])
        path = self.folder / "markup.pdf"
        with path.open("wb") as f:
            w.write(f)
        self.assertEqual(self.run_scan(path, 1)["findings"], {"pdf_review_annotations": 5})

    def test_empty_result_is_not_clearance(self):
        path = self.office("xlsx", {"xl/workbook.xml": f'<workbook xmlns="{s.SHEET}"/>'})
        self.assertEqual(self.run_scan(path, 0),
                         {"status": "no_supported_signal_seen", "findings": {}, "clearance": False, "scope_notice": s.SCOPE_NOTICE})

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
