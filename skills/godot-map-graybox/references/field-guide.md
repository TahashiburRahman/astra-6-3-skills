# Godot Map Graybox field guide

## Decision rules
- If an actor fits straight through but snags at an angled turn, check the swept clearance near the corner and check collision mesh separately from visible mesh.
- If the navigation route exists but the player gets stuck, inspect the player's collider and movement rule; use navigation as evidence only about the configured agent.
- If cues work only from overhead, add an equivalent landmark or sight line at actual player eye height rather than requiring a camera swap to navigate.

## Worked before/after
Fictional Bell Dock: a 0.80 m diameter actor has a 0.90 m doorway on the plan, leaving 0.05 m per side when centered. The immediate right turn has no margin. Proposed after: a 1.20 m opening, with the first corner recessed. Replay center, diagonal entry and return at both camera heights; record body clearance, nav outcome and cue visibility separately.

## Failure modes and anti-patterns
Don't treat plan drawing as playability proof, decorate before checking the return route, or count alternate routes that don't present distinct decisions.
