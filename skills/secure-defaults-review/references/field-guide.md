# Secure defaults review field guide

### Start at the operation
For each supplied operation, record the effect and its tenant or resource boundary. Trace who resolves identity and scope, and which trusted component blocks the effect. A role label in a UI or a configuration setting is not evidence that the backend enforces it.

### Compare outcomes
Write down allow, explicit deny, and indeterminate/error outcomes. Locate the branch for each in the supplied text and compare it to the intended policy. If fallback behavior is not defined, request the smallest relevant authorized excerpt or configuration, not broader credentials or system access.

### Anti-pattern
Do not turn a source finding into an attack walkthrough, reproduction recipe, or live validation. Do not equate a deny by default with proven least privilege: separately compare the breadth of allowed roles with the stated requirement.
