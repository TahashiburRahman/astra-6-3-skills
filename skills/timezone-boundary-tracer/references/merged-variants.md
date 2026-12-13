# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## clock-seam-tests

**Route:** Use when time-sensitive software behavior currently depends on real clocks or sleeps.

**Integration:** Preserve wall/calendar/monotonic distinction and injectable before-at-after tests as the tracing verification stage.

1. Differentiate wall time, calendar time and monotonic elapsed time.
2. Add the smallest injectable clock at the decision boundary.
3. Plan before, exactly-at and after cases without waiting for real time.

### Example 1
Prompt: Reservation expires at noon
Expected: Exercise all three cutoff cases synthetically.

### Example 2
Prompt: Wall clock jumps during retry
Expected: Use monotonic elapsed time for the deadline.
