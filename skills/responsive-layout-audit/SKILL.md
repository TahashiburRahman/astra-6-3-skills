---
name: responsive-layout-audit
description: Use when checking whether a front-end task stays usable across viewport or container widths.
---

# Responsive Layout Audit

1. Select one core flow and representative stress content. Record content, viewport, container width, zoom and interaction state.
2. Test supported minimum and wide widths, then just below and above meaningful transitions. If reused in a narrow slot, vary the container separately. Exercise actual text enlargement or zoom where relevant.
3. Check reading and focus order, wrapping, containment, reachable actions and unintended overflow. Return the narrowest failing range you observed, a screenshot or reproduction, smallest fix and replay. Without a renderer, report code inspection only; emulation is not physical-device testing.

See [field guide](references/field-guide.md) for decision rules and a worked example.
