## Hidden variable
Prompt: "A fictional chart runs only after the author clicks around."
Expected: Identify the later cell defining the input, verify clean restart if authorized, then suggest reordering the dependency.

## Stale visual output
Prompt: "Review a fictional notebook PDF with no runner available."
Expected: Say outputs were inspected but not rerun. Don't infer execution order from cached charts.
