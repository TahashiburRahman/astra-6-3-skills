---
name: godot-input-context-map
description: Use when mapping keyboard, controller and touch across gameplay and menus.
---

# Godot Input Context Map

1. Map semantic input by device and context. Mark continuous state, one-shot edges, global actions and the single owner allowed to consume each action.
2. Define behavior for held inputs when pausing, resuming, losing focus, disconnecting or replacing a scene. State which actions reset, resume by design or require fresh input.
3. Return a context table and traces with context, event, resulting action and expected count. Cover rapid switches, conflict/remap and release paths; label nonexecuted traces as planned.

See [field guide](references/field-guide.md) for decision rules and a worked example.
