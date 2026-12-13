---
name: patch-review-triage
description: Use when reviewing a proposed source change and the author needs prioritized correctness and compatibility findings rather than style comments.
---

Read the requested diff and only enough caller/contract context to assess its effect. Start with changed public behavior, persistence or data format, ordering/concurrency, and failure branches. Don't assume tests exercise a path merely because they exist.

For each material finding give **severity | location | trigger in normal use | observable consequence | smallest check or fix**. A test that merely fails to run is not proof of a runtime defect; label suspected and verified findings separately. For security concerns stay at defensive source review and safe invariants; no exploit reproduction.

Lead with issues that could block merge. Separate optional cleanup, and if no material defect is supported, say so along with the highest residual uncertainty.
