# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## adapter-contract-fixtures

**Route:** Use when a provider response shape leaks into internal application logic.

**Integration:** Canonical-domain adapter cases are already consumer compatibility fixtures; retain field/error translation examples.

1. Specify minimal canonical fields required by business logic.
2. Translate optional and unknown fields explicitly and separate provider errors from domain results.
3. Write synthetic success, unknown-state and missing-field fixtures.

### Example 1
Prompt: Shipping status gets renamed
Expected: Confine mapping change to adapter.

### Example 2
Prompt: Unknown status arrives
Expected: Use explicit unknown state rather than pretending shipped.

## api-error-envelope

**Route:** Use when designing consistent application errors for API clients.

**Integration:** Stable errors are an API boundary; carry the human text versus machine code versus details rubric into an error fixture.

1. Group errors by what callers can do next; distinguish invalid input, retryable failures and conflicts.
2. Assign stable code, safe message, optional field details and request correlation without leaking internals.
3. Document which fields are stable and walk through client fallback for an unknown code.

### Example 1
Prompt: Client receives invalid address field
Expected: Use field pointer and stable validation code.

### Example 2
Prompt: Old client encounters a new failure code
Expected: Provide safe fallback without parsing prose.

## compatibility-version-ladder

**Route:** Use when phasing a public or internal interface change across old and new clients.

**Integration:** The supported consumer matrix and fallback sunset rules are the rollout branch of the same compatibility workflow.

1. Map producer and consumer versions, rollout direction and compatibility window.
2. Prefer additive changes first; stage dual reads or writes only with explicit conflict and sunset rules.
3. List the oldest supported client and the evidence needed before removing fallback branches.

### Example 1
Prompt: Rename a response field
Expected: Add new field before deprecating the old one.

### Example 2
Prompt: Mobile clients update slowly
Expected: Keep legacy read behavior until adoption criteria are met.

## serialization-compatibility-probe

**Route:** Use when old and new readers exchange stored or queued messages.

**Integration:** Mixed-version serialization, defaults, unknown fields, and round trips supply targeted consumer fixtures to the compatibility matrix.

1. Enumerate feasible reader and writer combinations.
2. Define defaulting, unknown fields and serialization round-trip expectations.
3. Prepare fixtures for each supported pair and mark incompatible changes before rollout.

### Example 1
Prompt: Writer adds optional note
Expected: Check old reader behavior and new reader defaults.

### Example 2
Prompt: Numeric field becomes text
Expected: Require explicit conversion or version change.
