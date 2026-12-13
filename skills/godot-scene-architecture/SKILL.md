---
name: godot-scene-architecture
description: Use when organizing Godot scenes around replaceable content and clear ownership.
---

# Godot Scene Architecture

1. Start with one end-to-end scene. Map each session, actor, map, resource and UI object's creator, data owner and teardown boundary.
2. Put composition at the common owner. Pass dependencies directly or use signals for events; avoid hardcoded paths into siblings. Keep imported sources behind wrappers and isolate mutable resource state as needed.
3. Produce a tree plus ownership table, one map replacement and one visual replacement check. Include teardown of live events and decide which state resets or survives. Read [starter shape](references/structure.md) before designing new abstractions.

See [field guide](references/field-guide.md) for decision rules and a worked example.
