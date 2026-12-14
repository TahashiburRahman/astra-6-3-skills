---
name: godot-model-pipeline
description: Use when creating or importing 3D models for Godot 4, especially characters, modular map pieces, or props whose scale, pivots, collision and visuals must stay predictable.
---

1. Specify the asset's gameplay role, camera distance, intended silhouette, scale convention, pivot, and visual forward direction before modeling. Agree on animation sockets and one grid for a modular kit. Mock the boundary dimensions first.
2. Build the silhouette at actual gameplay size; spend detail where players can see it. Keep simple collision and stable gameplay transforms separate from visual meshes, offsets, and rigs.
3. Export glTF/GLB from an offline tool; keep editable sources. Wrap the imported scene under a stable local gameplay or prop root so reimport does not overwrite behavior. If the model faces the wrong way, correct the visual child, not movement or collision.
4. Deliver the asset spec and name the camera/reimport/collision proofs to run when approved. Do not call a model verified from a thumbnail. Use [import and model checklist](references/import.md) for concrete setup checks.

For modular room assembly, use the separate Godot Modular Room Kit workflow. Select it instead of this workflow when the deliverable is a room kit and seam plan rather than an imported model.
