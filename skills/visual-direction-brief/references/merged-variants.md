# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## campaign-artboard-kit

**Route:** Use when creating editable campaign graphics locally from a brief instead of a connected design service.

**Integration:** Creates the same campaign production brief/graphic, specialized to editable master and format variants. Keep offline SVG/template output, role tokens, safe areas and reflow proofs as an optional target branch.

1. Lock a master hierarchy, text placeholders, safe area and font fallback before making variants.
2. Use local SVG layouts or written specs and reuse role tokens rather than resizing the master blindly.
3. Provide one master plus a variant sheet showing what reflows at other sizes; do not claim published output.

### Example 1
Prompt: Make a fictional bookshop launch kit
Expected: Create an editable poster and story layout using supplied colors.

### Example 2
Prompt: Adapt a wide exhibit header into a square
Expected: Move secondary copy below the image instead of simply shrinking it.
