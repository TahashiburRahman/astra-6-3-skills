---
name: vector-export-audit
description: Use when checking a supplied SVG or vector artwork export for unwanted rasterization, crop errors, missing type, or compatibility with its target renderer.
---

Preserve the editable master. Test the exported file, not the canvas preview: overall dimensions and view box, expected paths versus embedded images, font handling, stroke scaling, transparency, and required external assets. Verify clipping at edges and in masks with the intended background.

Render at the smallest and largest intended sizes with an approved local renderer when available. Distinguish editable text from appearance when deciding whether to outline it; don't destroy editability or flatten the only copy. Verify any recolorable variant independently.

Report the failing renderer, size, or dependency and a targeted correction. An XML parse is not proof of appearance.
