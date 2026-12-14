"""Run the user-facing visual comparison with freshly generated PDFs."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).with_name("office_visual_check.py")


def make_pdf(path, pages):
    objects = [b"<< /Type /Catalog /Pages 2 0 R >>", b""]
    page_ids = []
    for width, x in pages:
        page_id = len(objects) + 1
        page_ids.append(f"{page_id} 0 R")
        objects.append((f"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 {width} 144]"
                        f" /Resources << >> /Contents {page_id+1} 0 R >>").encode())
        data = b"" if x is None else f"0 0 0 rg {x} 20 18 14 re f\n".encode()
        objects.append(f"<< /Length {len(data)} >>\nstream\n".encode() + data + b"endstream")
    objects[1] = (f"<< /Type /Pages /Kids [{' '.join(page_ids)}] /Count {len(pages)} >>").encode()
    pdf = bytearray(b"%PDF-1.4\n")
    offsets = [0]
    for n, value in enumerate(objects, 1):
        offsets.append(len(pdf))
        pdf.extend(f"{n} 0 obj\n".encode() + value + b"\nendobj\n")
    xref = len(pdf)
    pdf.extend(f"xref\n0 {len(offsets)}\n0000000000 65535 f \n".encode())
    for offset in offsets[1:]:
        pdf.extend(f"{offset:010d} 00000 n \n".encode())
    pdf.extend(f"trailer\n<< /Size {len(offsets)} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF\n".encode())
    path.write_bytes(pdf)


@unittest.skipUnless(shutil.which("pdftoppm") and shutil.which("pdfinfo"), "local Poppler not installed")
class VisualCheck(unittest.TestCase):
    def cli(self, a, b, *flags, rc=0):
        with tempfile.TemporaryDirectory() as tmp:
            before, after = (Path(tmp)/name for name in ("before.pdf", "after.pdf"))
            make_pdf(before, a)
            make_pdf(after, b)
            originals = before.read_bytes(), after.read_bytes()
            result = subprocess.run([sys.executable, str(SCRIPT), str(before), str(after), *flags],
                                    capture_output=True, text=True, timeout=30)
            self.assertEqual((before.read_bytes(), after.read_bytes()), originals)
            self.assertEqual(result.returncode, rc, result.stderr)
            return json.loads(result.stdout) if result.stdout else None

    def test_identical(self):
        result = self.cli([(144, 20)], [(144, 20)])
        self.assertFalse(result["review_required"])
        self.assertFalse(result["layout_certified"])
        self.assertEqual(result["changes"], [])

    def test_expected_and_unexpected_changes(self):
        result = self.cli([(144, 20), (144, 20)], [(144, 40), (144, None)],
                          "--expect-change", "1", rc=1)
        self.assertEqual([r["needs_review"] for r in result["changes"]], [False, True])
        self.assertTrue(all(r["changed_pixels"] > 0 and r["bounds_xyxy_exclusive"] for r in result["changes"]))

    def test_expected_change_only(self):
        result = self.cli([(144, 20)], [(144, 40)], "--expect-change", "1")
        self.assertFalse(result["review_required"])
        self.assertGreater(result["changes"][0]["changed_pixels"], 0)

    def test_geometry_and_count_still_flagged(self):
        result = self.cli([(144, 20)], [(150, 20), (144, None)],
                          "--expect-change", "1", rc=1)
        self.assertTrue(result["page_count_changed"])
        self.assertEqual(result["changes"][0]["status"], "geometry_changed")

    def test_out_of_range_expected_page_refused(self):
        self.assertIsNone(self.cli([(144, 20)], [(144, 20)], "--expect-change", "2", rc=2))


if __name__ == "__main__":
    unittest.main()
