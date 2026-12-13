---
name: synthetic-fixture-forge
description: Use when designing the smallest deterministic test dataset that exercises a failure or boundary without copying private records.
---

Write the desired rule and the failure observable. Build a minimal fixture with obviously fictional labels, invented stable IDs, fixed seeds as needed, and no secrets or real contact details. Keep the edge value exactly where it affects behavior.

Include the closest non-failing neighbor and expected outcomes independent of the implementation. If reducing a supplied failure, preserve only isomorphic shape and make the fixture isolated and resettable. Don't claim a fixture proves wider coverage or reproduce a security exploit.
