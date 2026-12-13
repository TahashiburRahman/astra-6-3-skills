# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## live-announcement-design

**Route:** Use when an asynchronous interface update must reach screen-reader users without moving focus.

**Integration:** Async status announcements are UI state behavior. Keep the silent/polite/urgent decision, coalescing and no-focus-steal guard.

1. Classify each event as silent, polite or urgent according to impact.
2. Update a preexisting live region with concise text and coalesce repeated updates.
3. Plan verification for loading, success and failure in supported assistive technology.

### Example 1
Prompt: A cart redraw speaks six times
Expected: Announce one settled change.

### Example 2
Prompt: Autosave fails while editing
Expected: Announce the actionable failure without stealing focus.
