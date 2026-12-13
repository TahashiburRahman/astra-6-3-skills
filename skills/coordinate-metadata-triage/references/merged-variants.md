# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## spatial-layer-passport

**Route:** Use when handing off spatial layers whose origin or suitability may get lost.

**Integration:** Same coordinate/coverage/geometry inputs as overlay triage; preserve explicit measured/derived/illustrative passport and unsuitable-use tags even when no overlay is broken.

1. Capture source, date, extent, geometry and declared coordinate reference system per layer.
2. Classify layers as measured, derived or illustrative using supplied evidence.
3. Record unknown metadata and uses to avoid; never infer a survey boundary from visual precision.

### Example 1
Prompt: Willow Trail has no acquisition date
Expected: Mark date unknown and request it.

### Example 2
Prompt: Marsh outline was traced from a sketch
Expected: Mark illustrative, not authoritative.
