---
name: api-error-envelope
description: Use when designing consistent application errors for API clients.
---

# Api Error Envelope

1. Group errors by what callers can do next; distinguish invalid input, retryable failures and conflicts.
2. Assign stable code, safe message, optional field details and request correlation without leaking internals.
3. Document which fields are stable and walk through client fallback for an unknown code.
