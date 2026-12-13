---
name: logging-redaction-design
description: Use when adding diagnostic logs while limiting sensitive or oversized records.
---

# Logging Redaction Design

1. Choose an allowlist of event names, safe fields and opaque correlation IDs; reject raw free-form payloads by default.
2. Apply redaction and length limits before serialization and at third-party error boundaries.
3. Define examples with fictional data and log review points; do not inspect raw production secrets.
