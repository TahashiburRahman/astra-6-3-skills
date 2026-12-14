---
name: godot-lighting-language
description: Use when designing lighting and material direction for a Godot 3D level that needs a distinct mood without hiding gameplay cues.
---

Pick a dominant palette, a contrast hierarchy, and one lighting rule per zone. Assign each light a purpose: navigation, landmark, readable actor, or atmosphere. Choose a stable gameplay value range before adding fog or bloom; put readable doors and paths ahead of decorative emitters.

Make one proof zone at intended gameplay camera distance. Keep lighting/environment scenes separate from collision and objectives. Track which effects have a simpler fallback for the project's target renderer (e.g. use material emissive cues instead of depending on a post effect). Avoid multiple shadowed accents without a reason.

When authorized later, compare the same route and exposure across camera angles and renderer targets. A mood board or editor view is not a verified player view.
