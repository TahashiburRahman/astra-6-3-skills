---
name: keyboard-path-audit
description: Use when testing whether a front-end task is operable with a keyboard alone, especially through dialogs, menus, or dynamic results.
---

Begin from a known focus point with no mouse input. Record the actual key sequence, focus destination after each meaningful transition, visible indication, and resulting action. Check forward and reverse navigation, activation, escape behavior, focus restore, and whether any trap is intentional and escapable.

Use each widget's documented interaction model; not all arrow or Tab behavior is appropriate across menus and ordinary links. Check loaded and error states that add or remove elements. Don't infer keyboard operation from code presence or a correct screen-reader tree alone.

Report the first blocked or hidden focus step and a minimal repeatable sequence. Separate keyboard evidence from assistive-technology testing, which needs its own run.
