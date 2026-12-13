# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## campaign-evidence-brief

**Route:** Use when planning or reviewing a marketing campaign from supplied audience notes, offer terms, and reporting data without accessing advertising accounts.

**Integration:** Shares test design, denominator, comparison and honest causal limits; keep campaign branch with supported offer, channel-vs-outcome, creative and do-not-launch boundaries.

Set one audience, behavior goal, supported offer, and testable hypothesis. Record the outcome metric and its denominator, plus measurement window and comparison baseline. Separate channel delivery counts from customer outcomes.

Draft a small creative and measurement plan. Check that every advertised claim is backed by supplied evidence, and label uncertain results. Don't launch ads, send campaigns, or report causal lift from an uncontrolled comparison.

### New fictional launch
Prompt: “Plan an email and landing page for a trial whose terms are supplied.”
Expected: Keep the same eligibility/expiry terms across assets. Propose one measurement and don't send anything.

### Clicks rose
Prompt: “Clicks doubled on a fictional campaign with twice the budget.”
Expected: Compare normalized and business-relevant outcomes; don't equate more clicks with lift.
