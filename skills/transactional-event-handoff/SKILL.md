---
name: transactional-event-handoff
description: Use when designing application events that must not disappear after a successful state change.
---

# Transactional Event Handoff

1. Write state and pending event within the same supported transaction where appropriate.
2. Specify polling or dispatch ownership, event identity, duplicate policy and retention.
3. Draw crash timelines before commit, after commit before dispatch, and after dispatch before marking done.
