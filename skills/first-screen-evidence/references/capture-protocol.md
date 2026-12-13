# Entry-screen capture protocol

Declare the audit rubric before viewing: purpose cue, primary-action label, primary-action access, and any context cue indispensable to understanding the action. For each, record viewport visibility (visible, clipped, covered, not observed) separately from whether interaction was safely verified. Use the user's stated standard if supplied; otherwise this is an audit rubric, not a compliance assessment.

1. Capture current state before recommending changes: unscrolled entry, actual viewport in CSS pixels, zoom, route/build, loading stage, and overlay state. Note locale, text scaling, session and fixture whenever they can change the result. Keep both wide and narrow samples when relevant.
2. Label captures and link each conclusion to the relevant one. For a control whose effect is consequential, stop before activation or use a supplied fixture with no real writes. A screenshot can verify visibility but not a working action.
3. In an audit only, deliver the baseline, prioritized finding, and proposed fix. If asked to make an actual change, capture after under the same conditions. If an environment changed, report the mismatch rather than suggesting a causal comparison. Redact sensitive content consistently without hiding the evidence.

Fictional check: at 360×720 the Bay Fern baseline shows the ferry title, but an advisory covers “See times.” An audit recommendation may move decorative spacing; there is no after image without a changed version rendered in the same advisory state.
