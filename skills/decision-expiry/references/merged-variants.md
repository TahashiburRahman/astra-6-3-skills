# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## assumption-auction

**Route:** Use when a recommendation rests on several uncertain assumptions and there is time to verify only one or two.

**Integration:** Before selecting a recommendation, the cheapest pivotal check is the same decision-receipt method's predecision stage; keep resource budget and decision-sensitivity ordering.

Write at most five rows: **Assumption | If false, what changes? | Cheapest decisive check | Check cost or delay**. Screen out assumptions whose failure leaves the decision unchanged. Avoid made-up probability scores; use concrete consequences and deadlines instead.

Spend the first check on a decision-changing uncertainty with a short, reliable test. Prefer checks that resolve multiple branches or can rule out an irreversible action cheaply. If none can be verified in time, choose a reversible move or give conditional recommendations for the two remaining states.

After each check, reassess whether any remaining uncertainty could still change the action. Stop when the decision is stable, not when the list is empty.

### Three unknowns, one decisive check
Prompt: "We can spend ten minutes checking whether to pick a fictional workshop venue. Capacity, projector quality, and coat storage are uncertain."
Expected: If capacity below the required seating would rule it out and the projector can be rented, verify capacity first. Don't spend the window perfecting a non-decisive fact.

### High-cost fallback
Prompt: "An export might fail because of size or supported type; there's time for one upload test."
Expected: Check the published size and type requirements cheaply before spending the single end-to-end test. State what result would change the export choice.
