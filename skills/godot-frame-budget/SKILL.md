---
name: godot-frame-budget
description: Use when planning Godot 3D visuals or diagnosing inconsistent frame time across cameras, crowded levels, or different renderer targets.
---

Pin renderer and target device class; choose one reproducible worst-relevant route with fixed entity count and camera motion. Separate loading/import cost from warm playback. Use CPU frame and physics, GPU time where available, and visible draw and shadow costs; a synthetic headless result isn't target device FPS.

Choose one likely bottleneck and one isolated change: visibility ranges, cheaper shadows, simpler collision, or fewer material/instance breaks. Keep scene and workload comparable. Refer to [Godot 3D performance guidance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html) for renderer-specific options. Don't assume an effect or setting behaves the same across renderers.

Return an explicit planned measurement and performance caveats. Only claim gains after a comparable run; if no run was requested or possible, report a budget proposal.
