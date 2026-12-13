---
name: module-boundary-carve
description: Use when extracting a coherent module from a tightly coupled codebase.
---

# Module Boundary Carve

1. Group calls by invariants and data ownership, not folder names.
2. Draw dependency direction and introduce a narrow seam that encapsulates one real use case.
3. Move behavior in small steps, preserving legacy entry points until callers migrate.
