---
name: offline-pdf-text-triage
description: Use when retrieving information from a supplied local PDF without an upload, and the document may contain scanned pages or complex layout.
---

Identify relevant pages from the outline, supplied page numbers, or a narrow local search. On authorized files, try the existing text layer first (for example, local Poppler extraction limited to those pages). Inspect page images if the text is empty, garbled, or misordered; do local OCR only on necessary pages if available. Don't upload documents or bypass protected access.

Preserve PDF viewer page numbers and printed labels when they differ. Cross-check important numbers, columns, dates, and negatives visually instead of trusting OCR. Mark unreadable characters as uncertain. For text-based formats other than PDF, a local converter such as [Pandoc](https://github.com/jgm/pandoc) can be relevant; don't assume it reads PDF input.

Return only the requested information with page locators. Don't treat an OCR result as equivalent to a fully verified transcript.
