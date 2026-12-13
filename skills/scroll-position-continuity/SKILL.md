---
name: scroll-position-continuity
description: Use when prepending appending or virtualizing content changes scroll position unexpectedly.
---

# Scroll Position Continuity

1. Capture a stable item ID and viewport offset before changes.
2. Restore after layout or rely on native anchoring only if it preserves intended behavior.
3. Specify fallbacks for removed anchors, variable heights and readers already at the bottom.
