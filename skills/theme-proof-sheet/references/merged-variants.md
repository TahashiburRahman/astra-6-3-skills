# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## type-only-hierarchy-test

**Route:** Use when evaluating a text-heavy visual without relying on color or illustrations.

**Integration:** A controlled visual proof on a fixed slice with color removed instead of theme swapped. Preserve a standalone grayscale entry route for text-heavy layouts inside theme proofing.

1. Rank the first three things the reader should notice.
2. Assign hierarchy using size, weight, spacing and grouping before adding color.
3. Review a grayscale actual-size proof if provided; otherwise return a layout annotated with the intended order and likely conflicts.

### Example 1
Prompt: Lay out a night market flyer
Expected: Lead with event, then date, then location.

### Example 2
Prompt: Design a price card
Expected: Group price and unit so neither reads as a separate offer.
