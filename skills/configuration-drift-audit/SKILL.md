---
name: configuration-drift-audit
description: Use when checking intended configuration against files, effective precedence, or documented examples.
---

First identify the intended environment and effective configuration source, including overriding layers. A default file on disk is not necessarily running state. Use an explicit list of non-sensitive fields; never read credentials or take a full environment dump.

Run `python scripts/compare.py INPUT.json` from this skill directory with the envelope in [examples](examples.md). It distinguishes absence, value changes, and type changes without printing values. Missing and explicit null are different. This is a configuration comparison, not a live security test.

For relevant drift, link the intended requirement, explain the behavior at risk, and propose a reversible correction and a harmless post-change check. Do not overwrite configuration using this skill.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `configuration-example-sync`, `configuration-precedence-map`.
