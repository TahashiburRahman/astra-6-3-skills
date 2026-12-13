---
name: file-format-signature-routing
description: Use when building file ingestion that must distinguish supported formats locally.
---

# File Format Signature Routing

1. Check permitted formats by content signature and parser results, not only filename or supplied MIME.
2. Use bounded reads and resource limits, and separate file type recognition from trust or authorization.
3. Return unsupported or ambiguous results without executing embedded content.
