---
name: office-pdf-share-preflight
description: Use when checking a local DOCX, XLSX, or PDF copy for overlooked sharing signals without printing private metadata or modifying the file.
---

Run the read-only preflight on a trusted, local copy:

```sh
python scripts/preflight.py INPUT.docx
```

Python 3.10+ is needed. DOCX and XLSX checks use only the standard library. PDF checks optionally require local `pypdf` 7.3.1. No network access or external programs are needed. Use only an ordinary copy, not a signed, encrypted, or macro-enabled source.

Read the JSON categories and counts. Exit 0 means the scanner did not see a supported signal; exit 1 means review is needed; exit 2 means the scan did not complete. Report categories instead of personal values. Confirm the reviewed copy in the native viewer or its document inspector before sharing.

The Office pass checks core author fields, comment records, Word revision markers, and Excel hidden sheets. The PDF pass checks conventional author metadata, presence of a catalog metadata stream, and standard comment or pending redaction annotations. It does not inspect drawn blocks or find text under visual overlays. It does not verify redaction, inspect every hidden location, or sanitize files. Do not interpret zero findings as clearance to share.
