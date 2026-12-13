---
name: artifact-digest-ledger
description: Use when generating a read-only SHA-256 receipt for explicitly named artifacts so another person can confirm they received the same bytes.
---

Name only authorized finished outputs. Use `python scripts/digests.py --root ROOT FILE [FILE ...]` from this skill folder. The helper never traverses folders or follows symlinked paths. It returns relative paths, byte counts and SHA-256 values, or fails without a partial receipt.

Provide the receipt alongside the exact release or handoff. A checksum shows identity to a trusted receipt, not provenance, execution correctness or safety. Don't log private filenames to a shared destination. Recompute independently at the destination if exact bytes matter.
