# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## logging-redaction-design

**Route:** Use when adding diagnostic logs while limiting sensitive or oversized records.

**Integration:** Log allowlists and fictional tests are the secure-by-default observability branch; preserve serialization boundary and length constraints.

1. Choose an allowlist of event names, safe fields and opaque correlation IDs; reject raw free-form payloads by default.
2. Apply redaction and length limits before serialization and at third-party error boundaries.
3. Define examples with fictional data and log review points; do not inspect raw production secrets.

### Example 1
Prompt: Checkout exception includes an address
Expected: Record safe outcome and request ID, not the address.

### Example 2
Prompt: Third-party error contains a full body
Expected: Extract an approved code and omit raw text.

## permission-state-ui-contract

**Route:** Use when implementing application behavior around user consent for an optional local feature.

**Integration:** Consent, denial, revoke, retention and fallback are defensive default states; preserve capability/consent/action separation in a product profile.

1. Map capability availability separately from consent and action outcome.
2. Trigger prompts only at a meaningful action, explain alternatives after denial and honor revocation immediately.
3. Define fallback, cleanup and telemetry boundaries without collecting sensitive payloads.

### Example 1
Prompt: Notifications are declined
Expected: Keep an in-app reminders view and avoid prompt loops.

### Example 2
Prompt: Microphone permission revoked mid-session
Expected: Stop capture and explain unsaved work handling.
