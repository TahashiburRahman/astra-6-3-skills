---
name: state-transition-table
description: Use when defining a state transition contract, including record archive and restore or staged software upgrades.
---

# State Transition Table

1. List states, events and guards based on requirements and current behavior.
2. Specify effects for valid events and preservation or error behavior for invalid ones.
3. Include a valid and forbidden scenario for each critical state.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `archive-soft-delete-lifecycle`, `interactive-upgrade-state`.
