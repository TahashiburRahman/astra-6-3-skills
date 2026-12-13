# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## sales-call-prep

**Route:** Use when preparing a discovery call based on supplied customer notes and product materials without contacting prospects or browsing private accounts.

**Integration:** The separate discovery agenda is a small downstream mode using CRM history/capability/unknown split; preserve supplied non-export notes as valid inputs.

Separate confirmed need, prior commitment, product capability and unknown. Pin source dates for decision-relevant details; an old quote doesn't confirm current terms.

Choose one call objective and three neutral questions that could change the next step. Tie each suggested demo or next action to a need. Draft an agenda; don't send it or assert unsupported capabilities.

### Slow approvals
Prompt: “A fictional studio reports delays in internal approvals.”
Expected: Ask where reviews stall and what a good cycle time is before proposing a demo.

### Stale quote
Prompt: “Old notes suggest a discount for a fictional prospect.”
Expected: Flag the date and verify current terms later; don't repeat it as an offer.
