---
name: secure-defaults-review
description: Use when reviewing authorized source code, generated code, or configuration for defensive authorization, least privilege, and failure-safe defaults.
---

Review only the authorized code and design. Identify protected operations and the component that actually enforces access. For each operation state **actor, allowed scope, deny condition, trust source, enforcement point**. Check new paths and error handling for permissive fallbacks, broad roles, ambiguous identity and sensitive logging. Treat client-supplied fields as untrusted data.

Label each finding observed, inferred or unchecked; cite code and consequence. Propose the smallest defensive control and a safe assertion that the invariant holds using synthetic state and stubs. Examples: an already-denied policy decision cannot dispatch a protected write; a missing identity never resolves to an elevated role. Do not create exploit code, probe targets, or automate offensive behavior.

Reference for defensive design: [OWASP Authorization Cheat Sheet](https://github.com/OWASP/CheatSheetSeries/blob/master/cheatsheets/Authorization_Cheat_Sheet.md).
