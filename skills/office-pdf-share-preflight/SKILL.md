---
name: office-pdf-share-preflight
description: Use when checking a local DOCX, XLSX, PPTX, or PDF copy for overlooked sharing signals without printing private metadata or modifying the file.
---

Run the read-only preflight on a trusted, local copy:

```sh
python scripts/preflight.py INPUT.docx
```

Python 3.10+ is needed. DOCX, XLSX, and PPTX checks use only the standard library. PDF checks optionally require local `pypdf>=7.3.1,<8` (CI tests 7.3.1). No network access or external programs are needed. Use only an ordinary copy, not a signed, encrypted, or macro-enabled source.

Read the JSON categories and counts. Exit 0 means **no supported signal observed**, never clearance; exit 1 means review is needed; exit 2 means the scan did not complete. Every result includes clearance: false and a scope notice. Report categories instead of personal values. Confirm the reviewed copy in the native viewer or its document inspector before sharing.

- Office: author, last editor, company, and manager fields; custom properties are counted by entry, never printed.
- Word: standard comment and revision markers, and text in runs with direct hidden flags. Inherited styles are not resolved.
- Excel: standard comments, hidden sheets, explicitly hidden rows and hidden column-range declarations. One declaration can cover multiple columns. Layout-derived hiding is not checked.
- PowerPoint: conventional comment and author records (legacy and modern), explicitly hidden slides, and text-bearing notes body placeholders. Custom part layouts and notes outside these placeholders are not covered.
- PDF: conventional author metadata, catalog metadata-stream presence, standard comment or drawing annotation subtypes (including strikeout and underline), and pending redaction annotations. Ordinary link annotations are not review comments.

The tool does not inspect drawn blocks or find text under visual overlays. It does not verify redaction, inspect every hidden location, or sanitize files. Do not interpret zero findings as clearance to share.
