---
name: system-flow-explainer
description: Use when explaining a process as an offline interactive diagram.
---

# System Flow Explainer

1. Pick one audience question and three to seven parts or stages supported by the input. Label assumptions, simplifications and omitted behavior.
2. Write the static reading order first. Define state transitions and explanations before animating; keep failure and cancellation distinct from success.
3. Deliver a dependency-free HTML file with native controls, text alternative and no external calls. Prefer SVG for meaningful geometry and HTML for controls. Start from the [offline sample](assets/image-update-flow.html) if useful and keep it illustrative.
4. When possible, verify forward, back, direct selection and completion at narrow and wide widths with keyboard. Report executed checks and evidence gaps.

See [field guide](references/field-guide.md) for decision rules and a worked example.
