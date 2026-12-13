## Different price basis
Prompt: “Two fictional printers quote per item and per 100 items.”
Expected: Normalize units using the requested quantity, then show unconfirmed proof or shipping costs.

## Missing nonnegotiable
Prompt: “A low-priced fictional supplier omitted the required warranty term.”
Expected: Mark eligibility unverified; don't treat price as overriding the gate.
