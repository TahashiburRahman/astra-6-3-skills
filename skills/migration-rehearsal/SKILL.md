---
name: migration-rehearsal
description: Use when planning or verifying a data/schema migration on a disposable copy before it can touch a running system.
---

Pin the source and destination schema, a realistic but synthetic fixture, and the production entry point. Declare invariants before the run: row counts, IDs/references, old and new reader compatibility, and required retention. Include edge shapes such as absent values and duplicates.

Rehearse first pass, safe repeat or explicit repeat refusal, and one interrupted path on a disposable copy. Verify backup restoration rather than assuming a backup is usable. If the design needs a write freeze, maintenance window, or manual restore, make it an explicit gate. A locally tested plan is not authorization to execute a live migration.

Return **pass/fail | observable output | rollback evidence | remaining production unknowns**. Never read private production data or change a live system just to demonstrate a candidate.
