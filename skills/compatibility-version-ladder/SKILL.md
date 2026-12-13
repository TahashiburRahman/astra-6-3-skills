---
name: compatibility-version-ladder
description: Use when phasing a public or internal interface change across old and new clients.
---

# Compatibility Version Ladder

1. Map producer and consumer versions, rollout direction and compatibility window.
2. Prefer additive changes first; stage dual reads or writes only with explicit conflict and sunset rules.
3. List the oldest supported client and the evidence needed before removing fallback branches.
