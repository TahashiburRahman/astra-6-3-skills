---
name: protected-crop-planner
description: Use when adapting a graphic or photo to several aspect ratios and a crop must preserve specified subjects, type, or marks.
---

Measure the canvas after orientation correction and mark protected bounding boxes. Include necessary breathing room in those boxes; do not treat an assumed platform overlay as a verified safe area.

Run `python scripts/crop.py INPUT.json` from this directory with pixel dimensions, protected rectangles, and target ratios, as in [examples](examples.md). Coordinates are top-left-origin `[x,y,width,height]`. The helper outputs the largest integral exact-ratio crop preserving every box, or says recomposition is required. It never edits images.

Proof every actual output. Keeping geometry does not guarantee legibility, composition, or platform safety. If a crop is blocked, offer separate layouts, shorter copy, or permitted extra canvas rather than cutting a protected element.
