## Disagreement with a deciding test
Prompt: "Run a council on two fictional CSV import UX designs. Use only the provided flow sketches."
Expected: Give one reviewer a parsing/correctness lens and one a recovery/usability lens. Collect responses without showing other answers. If they disagree about the safer default, inspect the exact error recovery flow. Say which evidence drove the decision.

## No delegation available
Prompt: "Use Council to compare two fictional tutorial intros, but this session can't spawn agents."
Expected: Make separate audience-payoff and evidence-quality passes, label them one model, point to the demonstrable payoff, and don't claim agreement across agents.

## Timeout must not become consensus
Prompt: "Three fictional maintenance reviewers were asked; one timed out and the other two disagree."
Expected: Name the missing lane and the deciding assumption; run one narrow check or keep the recommendation conditional.
