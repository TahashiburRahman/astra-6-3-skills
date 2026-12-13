---
name: procedural-visual-study
description: Use when designing a repeatable geometric illustration or pattern with deliberate spacing and protected negative space, without an external image service.
---

Set a canvas, palette, seed, and protected title area. Generate one baseline and vary one parameter per comparison. Use the built-in offline SVG example for circles: `python scripts/circles.py --seed 42 --width 400 --height 300 --count 24 --reserve 20 20 150 50 > study.svg`. It places circles with fixed gap and margin and will report underfilled layouts rather than relaxing the constraints.

Record the generator and seed. Check shapes, gap, and reserved area independently if the geometry matters. Render at target size before judging composition; exact geometry does not guarantee good visual balance. No external image service is needed.
