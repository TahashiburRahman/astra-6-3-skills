---
name: responsive-layout-audit
description: Use when checking whether an existing front-end layout keeps its hierarchy and critical actions usable across viewport or container widths.
---

Pick one core flow and its widest or longest real content fixture. Test the supported narrow viewport, a wide viewport, and just below/above each meaningful layout transition. If a component is used in a sidebar or card, also test the narrow container inside a wide viewport. Preserve a screenshot or minimal reproduction for each issue.

At each width, compare reading order, primary-action visibility, wrapping or truncation, containment, and unexpected horizontal overflow. Exercise actual zoom or text enlargement where supported; a smaller screenshot is not proof. Different styling is not a defect unless it impairs the task. Report only observed failures, their width/state, and the smallest fix plus a replay check.

If no renderer is available, mark the result code inspection only. Do not claim physical device testing from responsive emulation.
