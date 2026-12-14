---
name: touch-card-first-tap-proof
description: Use when fixing cards that consume the first touch tap to reveal hover state, or let nested actions activate the card link. Not for touch-target sizing or general keyboard audits.
---

Separate the **gesture**, the **hit target**, and the **action**. A hovered-looking state is not evidence of navigation; evaluate the first settled activation from a fresh card, before any second tap. Label each independently observed result: product route changes, cart/wishlist actions, and focus.

1. Inspect the card's real hit surface and event path. Check whether the first tap encounters a newly revealed layer, whether a handler suppresses the link's default action, and whether an inner control's click leaks into a delegated card action. Record event target/path, pointer type when actually available, whether default was prevented at the end of dispatch, and the resulting route/action counters. An event trace can suggest a cause; verify with a single-variable replay.
2. Preserve native semantics: use a real product link and separate sibling action buttons, even if the layout makes controls look nested. For a delegated wrapper, exclude interactive descendants via the actual event path. Do not use global `preventDefault()`, `pointerdown` navigation or parallel click/touch handlers to make the test pass. Keep actions reachable without depending on hover. Decorative overlays must not become hit targets; keep genuine controls interactive.
3. Preserve desktop hover decoration separately from activation. Viewport width, primary-pointer media queries and prior mouse entry don't identify the current gesture on a hybrid device; treat media queries as presentation hints. Never require known pointer metadata for native click or keyboard activation.
4. On reset fixtures, assert one clean touch tap on the linked region yields one route transition; one tap on each inner action yields one intended mutation and zero navigation; a scroll/cancel yields neither. Check mouse hover then one click, keyboard Enter on the link and Enter/Space on buttons where native, plus switching mouse→touch on the same session.

Use [the field guide](references/field-guide.md) to isolate the failing layer and record evidence limits. Emulated input is not physical mobile browser verification; if a reported device is unavailable, give a short manual retest with browser and OS.
