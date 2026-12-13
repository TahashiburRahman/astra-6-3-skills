# Evaluate supplied control rows

Use only the named requirements, version and scope supplied by the requester. If given IDs without requirement text, record that the comparison is blocked; do not fill gaps with an assumed standard. Record one row per applicable requirement and operation:

Control ID and requirement | scope and applicability | actor and intended access | trust source and enforcement point | allow / deny / indeterminate branches | evidence path | result | safe next check

- **Supported in scope**: supplied evidence establishes the intended behavior for that row and branch, not organization-wide implementation.
- **Gap observed**: supplied evidence conflicts with the stated requirement. Name the protected effect, small defensive correction and declarative acceptance condition.
- **Unchecked**: incomplete, indirect, or uncorroborated evidence; say exactly what would decide. **Not applicable** requires an explicit scope reason; it is not a pass.

Keep static code, policy, deployment configuration and runtime evidence distinguishable. Do not mark missing identity as fail-closed from an allow-path excerpt. Do not claim compliance, certification or parity with a standard from this review.

Fictional example: Birch File C-07 says only the assigned reviewer may approve a draft. The supplied approval handler uses reviewer ownership, but an error branch delegates to omitted middleware. The approved branch can be supported; the error branch is unchecked pending the redacted middleware policy. Do not infer a global C-07 pass.
