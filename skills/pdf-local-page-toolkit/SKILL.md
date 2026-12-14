---
name: pdf-local-page-toolkit
description: Use when merging, splitting, rotating, or extracting text from trusted plain PDFs offline with explicit page verification.
---

# PDF Local Page Toolkit

Use Python 3.10+ and the local dependency `pypdf>=7.3.1,<8` (CI tests 7.3.1). If it is not already available, say so before installing anything. Do not send files to an online PDF service. Use an isolated copy of a trusted input, and give each result a new path in an existing folder on a volume that supports hard links. Do not overwrite the source.

1. Confirm input order, output location, and 1-based page ranges. For clockwise rotation, use a positive angle. Split creates one PDF from one explicit selection; repeat with different new paths to produce several pieces.
2. Run the bundled script using one operation:
   - `python scripts/pages.py merge first.pdf second.pdf --out merged.pdf`
   - `python scripts/pages.py split input.pdf --pages 1-3,7 --out excerpt.pdf`
   - `python scripts/pages.py rotate input.pdf --pages 2 --degrees 90 --out rotated.pdf`
   - `python scripts/pages.py extract-text input.pdf --pages 1-2 --out text.txt`
3. Use the JSON receipt for source-page mapping, page count, and rotations. The tool reopens a staged PDF and checks page fingerprints (decoded content stream, media/crop boxes, rotation and supported web-link fields) before publishing. This does not prove visual fidelity, resource equivalence, or recovery of all document features. For visual work, render and inspect representative modified pages using a local PDF viewer.
4. For text, report pages without extractable text; the tool cannot OCR scans. If all selected pages return no text, it refuses to create an output.

This is a plain-page tool, not a PDF sanitizer or a whole-document preservation tool. For merge, split, and rotation, simple absolute HTTP(S) clickable links are copied without opening the URL. The receipt reports link counts; read-back compares their targets, hit rectangles, and supported presentation fields. Bookmarks, comments, internal links, and accessibility tags are not silently dropped: the tool refuses to create output. It also refuses forms, encrypted files, signatures indicated by permissions or fields, and more complex annotation actions or styling. Use a PDF tool that explicitly preserves those features when they matter. Metadata and viewer settings are not promised. Limits: 32 input files, 96 MiB combined input, 500 pages per input/output and 8 MiB extracted text. These bounds are not a sandbox.

See [examples and reproducible check](examples.md).
