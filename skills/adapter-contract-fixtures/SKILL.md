---
name: adapter-contract-fixtures
description: Use when a provider response shape leaks into internal application logic.
---

# Adapter Contract Fixtures

1. Specify minimal canonical fields required by business logic.
2. Translate optional and unknown fields explicitly and separate provider errors from domain results.
3. Write synthetic success, unknown-state and missing-field fixtures.
