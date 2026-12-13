---
name: stable-cursor-pagination
description: Use when implementing pagination over a changing ordered collection.
---

# Stable Cursor Pagination

1. Define ordering and an immutable tie breaker; make filters and direction part of cursor context.
2. Explain whether the traversal is a live view or snapshot and what happens when rows move or disappear.
3. Plan boundary cases for ties, inserts between pages, empty results and mismatched filters.
