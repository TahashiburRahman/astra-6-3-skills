"""Check both standalone PDF tools accept the same stable dependency range."""
from pathlib import Path
import runpy
import unittest

ROOT = Path(__file__).resolve().parents[1]


class PDFVersionRange(unittest.TestCase):
    def test_supported_and_unsupported_versions(self):
        try:
            import pypdf  # noqa: F401
        except ImportError:
            self.skipTest("install the PDF test dependency")
        for script in (
            "pdf-local-page-toolkit/scripts/pages.py",
            "office-pdf-share-preflight/scripts/preflight.py",
        ):
            accepts = runpy.run_path(str(ROOT / "skills" / script))["supports_pypdf"]
            for good in ("7.3.1", "7.3.1.post1", "7.4.0", "7.12.3"):
                with self.subTest(script=script, version=good):
                    self.assertTrue(accepts(good))
            for bad in ("6.21.4", "7.3.0", "7.4.0rc1", "8.0.0", "7", ""):
                with self.subTest(script=script, version=bad):
                    self.assertFalse(accepts(bad))


if __name__ == "__main__":
    unittest.main()
