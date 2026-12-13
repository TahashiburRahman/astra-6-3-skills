# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## map-legend-reconciliation

**Route:** Use when checking whether symbols in a map match its legend across sheets.

**Integration:** Second sheet-package proof alongside callouts; preserve symbol inventory, unclassified marks and sheet-specific legend mismatch cases.

1. List distinct visible symbols and record legend definitions separately by sheet.
2. Flag unkeyed marks, absent features, reused symbols and sheet-specific meanings.
3. Report exact locations with screenshots when supplied; keep unknown symbols unclassified.

### Example 1
Prompt: Blue means paths on one sheet and water on another
Expected: Flag cross-sheet ambiguity.

### Example 2
Prompt: Orange dotted feature lacks a key
Expected: Locate it without assigning meaning.
