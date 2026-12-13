---
name: godot-map-graybox
description: Use when designing or revising a playable Godot 3D map where route clarity, movement, collisions, camera clearance, and landmarks matter more than decoration.
---

Write the loop in one sentence, then sketch spawn, goal, two decision points, and a recognizable landmark. Work to measured player radius, eye height, step/slope limits and estimated time between beats. Graybox one route with primitive meshes before detailing parallel routes.

Keep walkability, collision, and navigation separate. Check planned NavMesh margin for the actor; a navigation path alone doesn't prove the controlled body fits. Check sight lines and recognition from actual camera heights, including corner views and transitions. Give up decoration that hides the next required action.

Hand off a traversal matrix with spawn, doorway, seam, ramp, dead end, return path and camera clipping cases. Use [graybox checklist](references/map.md). Report route, navigation, and visibility separately; if no gameplay run occurred, say so.
