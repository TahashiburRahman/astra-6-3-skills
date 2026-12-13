# Small project layout

Example: `scenes/session/`, `scenes/actors/`, `scenes/maps/`, `scenes/ui/`, `assets/`, and `data/`. Match the existing repo style instead of moving unrelated paths.

- Session composes maps and controls run lifetime; maps own local triggers and markers.
- Actor owns motion and collision; its visual child can swap without affecting input.
- HUD consumes explicit state or signals. UI activation requests changes through named methods, not tree-path writes.
- Use exported values for variants when structure stays identical. Use separate scenes when ownership or lifecycle differs.
