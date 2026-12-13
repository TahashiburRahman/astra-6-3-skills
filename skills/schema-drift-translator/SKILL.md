---
name: schema-drift-translator
description: Use when planning how to ingest a dataset whose fields changed between exports.
---

# Schema Drift Translator

1. Compare names, types, units, nullability and semantics using supplied examples.
2. Map confirmed equivalents with reversible conversion rules where possible; quarantine ambiguous rows and lossy conversions.
3. Return input/output examples plus an exceptions table rather than silently changing raw files.
