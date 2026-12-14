---
name: docx-section-transplant
description: Use when copying a marked group of top-level Word paragraphs between local DOCX files while preserving inline pictures, hyperlinks and explicit list numbering.
---

# DOCX Section Transplant

Use the bundled `scripts/transplant.py` to create a new editable Word file. Never replace either source document. Confirm the exact text of two source boundary paragraphs and one destination insertion paragraph before copying. The source markers are excluded; the destination anchor stays after the inserted range.

```sh
python3 /path/to/skill/scripts/transplant.py source.docx destination.docx merged.docx \
  --start 'START HERE' --end 'END HERE' --before 'INSERT HERE' --receipt changes.json
```

The helper remaps numbering and image/link relationships as a group; copying only paragraph XML can silently bind an inserted picture or list to the wrong destination definition. HTTP(S) hyperlink targets are retained as link metadata, never fetched. Leave one source-to-destination numbering mapping per list, and validate references by owning part. Unchanged destination entries retain their original content.

This is a bounded copy. It supports ordinary transitional Word documents, top-level paragraphs, inline PNG/JPEG/GIF pictures, HTTP(S) hyperlinks and explicit list definitions. It does not merge styles, themes, embedded objects, comments, headers, section breaks, local bookmark links, macros, fields or tracked changes. Styled paragraphs require matching style tables. If an unsupported dependency blocks the copy, report the dependency; do not quietly strip it or copy an entire package over the destination.

Check the output and receipt. Where an offline Word-compatible renderer is available, open the new file and compare the inserted list and pictures and the original neighboring paragraphs. Distinguish package validation from actual visual review.

If the helper refuses, state what it could not do. Ask before switching to a method that might rewrite unrelated content, and use a separate output. See the repository’s [visual review](https://github.com/TahashiburRahman/astra-6-3-skills/blob/v5.6.1/docs/OFFICE-VALIDATION.md) before handing off a layout-sensitive edit.
