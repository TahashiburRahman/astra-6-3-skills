---
name: godot-scene-architecture
description: Use when starting or restructuring a Godot game and the project needs replaceable scenes, clear state ownership, and a small reusable content layout.
---

Begin with one end-to-end scene that can be instanced and removed. Separate session state, player/controller, world, authored resources, and UI by lifetime. Map which node creates each one, owns the data, and frees it. Avoid autoloading disposable state.

Use reusable PackedScenes for content. Pass required references from the composing scene and use signals for events; avoid hardcoded paths into a sibling's internals. Put tunable plain data in Resources and account for shared resource instances before runtime mutation. Keep imported source under wrappers instead of directly editing regenerated content.

Plan two replacement checks: swap map and swap a visual scene without controller/HUD changes. Prefer a small scene tree over a generic framework; extend only when a second concrete use case exposes a need. See [starter shape](references/structure.md).
