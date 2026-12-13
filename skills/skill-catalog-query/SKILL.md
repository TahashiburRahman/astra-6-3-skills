---
name: skill-catalog-query
description: Use when finding the best Astra skill for a request in a growing library without loading every skill body into context.
---

Start with the action, artifact, and required constraint. Search short catalog entries by task terms; inspect at most three candidates and read only the best fitting trigger and body. Prefer one skill over several overlapping ones. If none fits, state what is missing rather than installing another library.

In Astra Skills Lab, the optional local catalog helper searches AGENT_STATE entries paired with existing skill files. It does not call a model, auto-load or install anything. When matching exact wording, distinguish better search terms from genuine coverage gaps.
