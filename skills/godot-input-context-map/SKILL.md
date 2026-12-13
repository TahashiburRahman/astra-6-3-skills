---
name: godot-input-context-map
description: Use when designing keyboard controller and touch input across gameplay and menus.
---

# Godot Input Context Map

1. Map semantic actions to each device and state; distinguish continuous movement from edges such as Confirm.
2. Choose context ownership and clear or fresh-press rules on pause, focus loss and scene transitions.
3. Return one trace per handoff covering held actions, rapid switches and remapping; label unexecuted traces as plans.
