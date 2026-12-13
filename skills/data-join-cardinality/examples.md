## Order lines and payments
Prompt: “A fictional order has two items and three payments.”
Expected: Flag six raw matched rows and possible double-counting. Aggregate to the requested grain before joining.

## Shared display ID
Prompt: “Separate fictional stores reuse customer ID 17.”
Expected: Assess whether store plus ID is the intended key, then independently check row identity.
