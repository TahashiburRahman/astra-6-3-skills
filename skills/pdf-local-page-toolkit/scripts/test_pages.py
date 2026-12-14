"""Black-box CLI tests on synthetic, labeled PDFs."""

import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

if importlib.util.find_spec("pypdf") is None:
    if __name__ == "__main__":
        print("SKIP: install pypdf==7.3.1 to run the PDF toolkit checks")
        raise SystemExit(0)
    raise unittest.SkipTest("optional pypdf dependency not installed")

from pypdf import PdfReader, PdfWriter
from pypdf.generic import DecodedStreamObject, DictionaryObject, NameObject

SCRIPT = Path(__file__).with_name("pages.py")


def make_pdf(path, labels, *, rotations=(), encrypted=False, unsupported=False):
    writer = PdfWriter()
    for i, label in enumerate(labels):
        page = writer.add_blank_page(220 + i, 180 + i)
        if i < len(rotations):
            page.rotate(rotations[i])
        if label is not None:
            font = DictionaryObject({NameObject("/Type"): NameObject("/Font"),
                                     NameObject("/Subtype"): NameObject("/Type1"),
                                     NameObject("/BaseFont"): NameObject("/Helvetica")})
            page[NameObject("/Resources")] = DictionaryObject(
                {NameObject("/Font"): DictionaryObject({NameObject("/F0"): font})})
            stream = DecodedStreamObject()
            stream.set_data(f"BT /F0 15 Tf 24 124 Td ({label}) Tj ET\n".encode("ascii"))
            page.replace_contents(stream)
    if unsupported:
        writer.add_outline_item("Test outline", 0)
    if encrypted:
        writer.encrypt("fixture-password")
    with path.open("wb") as stream:
        writer.write(stream)


def labels(path):
    return [(p.extract_text().strip(), p.rotation % 360) for p in PdfReader(path).pages]


class PDFToolkit(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.a = self.root / "a.pdf"
        self.b = self.root / "b.pdf"
        self.out = self.root / "out.pdf"
        make_pdf(self.a, ["Alpha", "Beta", "Gamma"])
        make_pdf(self.b, ["Delta", "Echo"], rotations=(90,))
        self.source_hash = self.hash(self.a)

    def hash(self, path):
        return hashlib.sha256(path.read_bytes()).hexdigest()

    def run_tool(self, *args, out=None, error=None):
        out = out or self.out
        run = subprocess.run([sys.executable, str(SCRIPT), *map(str, args), "--out", str(out)],
                             capture_output=True, text=True, check=False, timeout=15)
        self.assertEqual(self.hash(self.a), self.source_hash, "input was changed")
        if error is None:
            self.assertEqual(run.returncode, 0, run.stderr)
            return json.loads(run.stdout)
        self.assertEqual(run.returncode, 2, run.stdout)
        self.assertIn(error, run.stderr)

    def test_merge_order_and_rotations(self):
        receipt = self.run_tool("merge", self.a, self.b)
        self.assertEqual(receipt["page_count"], 5)
        self.assertEqual(receipt["page_order"][-1], {"input": 2, "source_page": 2})
        self.assertEqual(receipt["rotations"], [0, 0, 0, 90, 0])
        self.assertEqual(labels(self.out), [("Alpha", 0), ("Beta", 0), ("Gamma", 0),
                                            ("Delta", 90), ("Echo", 0)])

    def test_split_reorders_only_requested_pages(self):
        result = self.run_tool("split", self.a, "--pages", "3,1-2")
        self.assertEqual(result["page_count"], 3)
        self.assertEqual(labels(self.out), [("Gamma", 0), ("Alpha", 0), ("Beta", 0)])

    def test_rotate_only_requested_page(self):
        result = self.run_tool("rotate", self.b, "--degrees", "-90", "--pages", "2")
        self.assertEqual(result["rotations"], [90, 270])
        self.assertEqual(labels(self.out), [("Delta", 90), ("Echo", 270)])

    def test_extract_marks_pages_with_no_text(self):
        mixed = self.root / "mixed.pdf"
        make_pdf(mixed, ["First", None, "Last"])
        output = self.root / "extract.txt"
        receipt = self.run_tool("extract-text", mixed, "--pages", "3,2", out=output)
        self.assertEqual(receipt["source_pages"], [3, 2])
        self.assertEqual(receipt["pages_without_extractable_text"], [2])
        self.assertEqual(output.read_text(encoding="utf-8"), "[Page 3]\nLast\n\n[Page 2]\n\n")

    def test_blank_extract_refuses_to_publish(self):
        blank = self.root / "blank.pdf"
        make_pdf(blank, [None])
        output = self.root / "extract.txt"
        self.run_tool("extract-text", blank, out=output, error="no extractable text")
        self.assertFalse(output.exists())

    def test_duplicate_range_and_overwrite_refusal(self):
        self.run_tool("split", self.a, "--pages", "1-2,2", error="duplicate selected pages")
        self.assertFalse(self.out.exists())
        self.out.write_bytes(b"original output")
        self.run_tool("merge", self.a, error="output already exists")
        self.assertEqual(self.out.read_bytes(), b"original output")
        self.run_tool("merge", self.a, out=self.a, error="output already exists")

    def test_encrypted_and_document_features_are_rejected(self):
        for options, expected in (({"encrypted": True}, "encrypted"),
                                  ({"unsupported": True}, "/Outlines")):
            with self.subTest(options=options):
                special = self.root / "special.pdf"
                make_pdf(special, ["Special"], **options)
                self.run_tool("merge", special, error=expected)
                self.assertFalse(self.out.exists())

    def test_naive_slice_silently_writes_incomplete_requested_range(self):
        reader = PdfReader(self.a)
        writer = PdfWriter()
        for page in reader.pages[1:4]:  # A naive implementation of requested pages 2–4.
            writer.add_page(page)
        naive = self.root / "naive.pdf"
        with naive.open("xb") as stream:
            writer.write(stream)
        self.assertEqual(labels(naive), [("Beta", 0), ("Gamma", 0)])
        self.run_tool("split", self.a, "--pages", "2-4", error="out of bounds")
        self.assertFalse(self.out.exists())


if __name__ == "__main__":
    unittest.main()
