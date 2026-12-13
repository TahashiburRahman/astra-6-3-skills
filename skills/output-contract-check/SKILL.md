---
name: output-contract-check
description: Use when verifying a deliverable through its real consumer entry point, including CLI streams, structured exports or version-pinned demos.
---

List the contract from the user's side: **artifact**, **destination**, **audience**, **required behavior**. Verify only the checks tied to that contract. Test the delivered object as the recipient will encounter it: open the attachment or link at its actual destination, parse the real export, or run the normal entry point on a disposable copy with appropriate access.

Distinguish generated, submitted, and verified. A successful write does not prove the destination, permissions, or rendering. Use the strongest available receipt and say exactly what could not be checked. Never test accessibility by widening permissions or sending to an unauthorized account.

If only a fallback format is available, test it and name the difference before calling it delivered. Send complete work and its access instructions together.

Capture a pass, fail, or unchecked result per essential contract clause with a locator and test context. If a recipient-view check is unavailable, report which layer was verified without turning creator access into proof of audience access. See the [field guide](references/field-guide.md) for branch rules and the [worked examples](examples.md) for checks.

For a matching specialization, load only its section of [routed variants](references/merged-variants.md): `cli-stream-contract`, `reproducible-demo-brief`, `structured-export-contract`.
