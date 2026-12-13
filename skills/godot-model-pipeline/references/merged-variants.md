# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## godot-modular-room-kit

**Route:** Use when designing reusable game room pieces with consistent joins and visible scale.

**Integration:** An authored modular-kit branch of Godot asset modeling: both use the same player-scaled grid, pivots and visual/collision split. Keep door sockets, seam ownership, and paired assemblies in target.

1. Define grid, pivots, door sockets and seam ownership from player dimensions supplied by the project.
2. Start with a compact set of corner, straight and end pieces; use non-collision trims for variation where possible.
3. Draw two assemblages with adjacency, seams and camera visibility marked before recommending detailed assets.

### Example 1
Prompt: Build a fictional lab corridor set
Expected: Specify inside corners and door transition pieces.

### Example 2
Prompt: Create a larger room from wall panels
Expected: Show how panels tile without duplicate seam surfaces.
