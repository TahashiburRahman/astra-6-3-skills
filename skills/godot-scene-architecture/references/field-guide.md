# Godot Scene Architecture field guide

## Decision rules
- If state should survive map changes but not a new run, first consider the session scene, not a project-wide autoload.
- If an authored resource is shared but a scene mutates it, keep runtime state on the instance or explicitly isolate a copy; check that the default remains unchanged.
- If two siblings depend on each other's internal paths, move binding to their composer and define only the inputs and events it actually needs.

## Worked before/after
Fictional Fen Steps: before, Map owns HUD and any map replacement also tears down the displayed run timer. After, Session owns MapSlot, Runner and HUD; the map supplies a spawn marker, and the session timer feeds HUD. Plan to swap A→B→A, require one HUD, one timer update per tick and no callbacks from removed maps, then start a fresh session and require timer reset.

## Failure modes and anti-patterns
Avoid a universal event bus to solve a two-node binding issue, adding every state to autoload, or declaring a scene reusable without replacing it.
