# Council brief

Send only the workspace references each reviewer is authorized to use. Avoid repeating large files in the prompt.

- **Question:** Which decision can this lens change?
- **Lens:** One of correctness, operator usability, maintenance, evidence quality, audience payoff, or a better scoped alternative.
- **Constraints:** What must stay true? What is out of scope?
- **Reference set:** Named artifacts or observations shared by all reviewers.
- **Return (maximum six lines):** Recommendation; strongest evidence and locator; one assumption or downside; one check that could reverse the recommendation. Mark anything not verified.
- **Boundary:** Read-only review. No unrelated scans, edits, uploads, or external actions.

Useful role pairs: developer correctness + maintainability; creator audience payoff + evidence quality; defensive policy review + operator impact. A failed or timed-out lane is missing evidence, not a vote.
