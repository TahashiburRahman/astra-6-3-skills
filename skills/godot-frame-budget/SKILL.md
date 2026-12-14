---
name: godot-frame-budget
description: Use when planning or diagnosing Godot 3D frame-time pressure.
---

# Godot Frame Budget

1. Pin hardware class, renderer, resolution, build, frame cap and target. Write one repeatable route with counts, camera and timing; distinguish cold first use and warm playback.
2. Capture CPU frame and physics, GPU timing where available, and relevant visible draw or shadow workload. Choose one hypothesis and isolate one change without altering the route.
3. Return a budget or comparable measurement with median, tail and spikes as available, evidence gaps, and a readability guard. Headless playback is not target-device FPS. Consult [Godot's 3D performance guidance](https://docs.godotengine.org/en/stable/tutorials/performance/optimizing_3d_performance.html) for renderer behavior.

See [field guide](references/field-guide.md) for decision rules and a worked example.
