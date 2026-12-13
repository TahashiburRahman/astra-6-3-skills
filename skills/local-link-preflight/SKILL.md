---
name: local-link-preflight
description: Use when checking simple relative inline Markdown file links in a folder after renaming or publishing documentation, without checking external URLs.
---

Give the helper an explicit repository root and named Markdown files. Run `python scripts/check.py --root ROOT FILE.md [FILE.md ...]` from this skill folder. It handles ordinary relative inline links and image paths with no spaces, including percent-encoded paths. The script skips external URLs and fragment-only links and does not validate anchors, reference-style links, or HTML links.

It reports missing paths and rejects links that escape the supplied root, including symlinks. Check visible anchors and rendered documents separately if the deliverable needs them. Use a rendered page to verify any external URL only when requested and authorized.
