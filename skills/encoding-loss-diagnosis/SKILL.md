---
name: encoding-loss-diagnosis
description: Use when handling imported text that displays mojibake or replacement characters.
---

# Encoding Loss Diagnosis

1. Preserve source bytes and inspect declarations, byte order marks and representative non-ASCII text.
2. Compare only plausible decodings with round trips where available; look for meaning and consistent decoding across rows.
3. Record irreversible replacement separately and output a new copy rather than destroying the original.
