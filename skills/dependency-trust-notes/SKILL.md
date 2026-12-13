---
name: dependency-trust-notes
description: Use when evaluating a proposed software dependency or update for defensive provenance, maintenance, permissions, and rollback before adoption.
---

Identify the exact name, version, official origin, license, and runtime privileges. Check if the standard library or an existing dependency meets the need. Review authorized package metadata and lockfile changes; distinguish verified origin, inferred identity, and unverified intermediaries.

Look for unexpected install behavior, excessive permissions, license changes, and transitive expansion. Pin exact versions or authenticated artifact identifiers when supported. Check authorized public advisories if needed, focusing on remediation. Don't install an unknown dependency solely to audit it.

Return **recommendation | evidence and unknowns | smallest isolated trial | rollback trigger**. Don't make an external write or policy change.
