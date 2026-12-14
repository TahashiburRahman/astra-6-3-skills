# Routed variants

Select the closest variant when it matches the current input and output. Use the parent workflow for the core proof. Do not run every branch by default.

## encoding-loss-diagnosis

**Route:** Use when handling imported text that displays mojibake or replacement characters.

**Integration:** Encoding failure is an ingestion stop case; preserve source bytes, plausible round trips and irrecoverable-loss escalation.

1. Preserve source bytes and inspect declarations, byte order marks and representative non-ASCII text.
2. Compare only plausible decodings with round trips where available; look for meaning and consistent decoding across rows.
3. Record irreversible replacement separately and output a new copy rather than destroying the original.

### Example 1
Prompt: Cafe label displays mojibake
Expected: Check whether original bytes round-trip under the intended encoding.

### Example 2
Prompt: Names already contain question marks
Expected: Flag loss unless an earlier intact source is found.

## file-format-signature-routing

**Route:** Use when building file ingestion that must distinguish supported formats locally.

**Integration:** Format routing is the earliest ingestion gate; keep bounded signature/parser confidence and reject ambiguity without execution.

1. Check permitted formats by content signature and parser results, not only filename or supplied MIME.
2. Use bounded reads and resource limits, and separate file type recognition from trust or authorization.
3. Return unsupported or ambiguous results without executing embedded content.

### Example 1
Prompt: A renamed PNG ends in .jpg
Expected: Recognize actual supported type or reject the mismatch per contract.

### Example 2
Prompt: A text file has binary signature
Expected: Do not route to a text renderer blindly.
