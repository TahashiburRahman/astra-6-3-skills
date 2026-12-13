---
name: ui-state-matrix
description: Use when reviewing or implementing an interactive front-end flow where the happy-path mockup omits loading, failure, keyboard, or touch behavior.
---

Choose one user outcome, then write a transition table: **start | input | visible response and focus | recovery | evidence**. Cover only states relevant to the flow: empty, validation, pending, failed, retry, confirmed, and cancellation. If repeat activation is possible, check that it doesn't duplicate work. Preserve eligible input across a recoverable failure.

Test keyboard-only navigation and touch without hover. Check return focus for dismissible overlays, reachable controls when the keyboard is open, and reduced-motion behavior when animation is meaningful. Check status announcements where the surface supports them. Separate missing prototype interactivity from proven defects.

Lead with the first blocker and a minimal reproduction. A static confirmation screen cannot prove the transition or backend deduplication. Mark unexercised states as untested.
