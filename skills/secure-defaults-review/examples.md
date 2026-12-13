## Generated handler
Prompt: "Review this generated code for a fictional member dashboard." The source hides controls in the interface but does not show a server-side authorization decision.
Expected: Point to the missing enforcement in the reviewed path and propose a server-side scope check. Verify with synthetic unit assertions that denied policy decisions cause no write.

## Missing-role behavior
Prompt: "Check whether an internal batch process fails safely on incomplete identity." No production data or network use.
Expected: Review local source only, identify the default-role rule, and recommend least privilege plus a stubbed missing-identity test. Mark parts not available as unchecked.
