---
name: contrast-pair-audit
description: Use when checking exact foreground and background colors for text or interface contrast before visual accessibility review.
---

Identify the actual rendered foreground and background for each meaningful state. If either is translucent or over an image, sample the effective composited colors and inspect the worst relevant region; a single palette pair isn't enough. Choose the threshold from the applicable project or accessibility requirement rather than assuming one for all elements.

Run `python scripts/ratio.py '#1A1A1A' '#FFFFFF' --minimum 4.5` for two opaque six-digit sRGB colors. The helper calculates the [W3C contrast ratio](https://www.w3.org/WAI/WCAG22/Techniques/general/G145) and compares the unrounded result against the explicitly supplied minimum. It does not audit focus, size, readability, or compliance.

Report the pair, state, exact measured ratio to sensible precision, pass or fail against the stated threshold, and how you obtained the colors.
