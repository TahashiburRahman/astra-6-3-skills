---
name: design-token-map
description: Use when turning repeated visual values into a design token system or reviewing token drift across dark mode, themes, and components.
---

Start with a small set of actual usage examples. Separate primitives (literal values), semantics (roles such as surface or muted text), and component exceptions. Avoid names that lock a semantic role to one literal, such as "dark-gray" for a title that changes theme.

Map each role across supported themes and interactive states. Resolve aliases to a value, detect cycles or missing overrides, and check contrast on real color pairings rather than isolated swatches. Keep special cases named and intentional.

Propose the minimal token changes and list affected consumers. Prove representative components in their real theme/state; don't replace all literals or restyle unrelated surfaces without scope.
