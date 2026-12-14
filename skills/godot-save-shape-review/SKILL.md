---
name: godot-save-shape-review
description: Use when designing persistence for a Godot game with evolving scenes and save fields.
---

# Godot Save Shape Review

1. Separate durable progression, session state and settings; name the fields that must survive updates.
2. Assign durable entity IDs and per-save schema version rather than relying on node paths.
3. Describe defaults, migration, invalid data handling and rollback on a copy. Never overwrite the only save in a proposed test.
