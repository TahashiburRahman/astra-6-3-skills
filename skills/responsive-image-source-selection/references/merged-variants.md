# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## intrinsic-space-reservation

**Route:** Use when lazy media or embeds make content jump as they load.

**Integration:** Media and embed wrapper sizing is the geometry branch of the same responsive-media authoring and verification workflow. Preserve ratio sources, breakpoint behavior, and success/slow/failure layout proof, including embeds.

1. Locate the unstable wrapper and record intrinsic dimensions or intended ratio.
2. Reserve space on the stable element including breakpoint-specific variations.
3. Plan slow, failed and successful load comparisons at narrow and wide sizes.

### Example 1
Prompt: Trail photos make cards jump
Expected: Reserve the image slot before decode.

### Example 2
Prompt: Workshop embed expands sidebar
Expected: Keep a sized shell with a fallback.
