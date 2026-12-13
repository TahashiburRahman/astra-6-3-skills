## Identifiers are not counts
Prompt: "Check this fictional TSV before import." A column has 00112 and a quoted field contains an embedded newline.
Expected: Use the tab dialect, count logical records, and flag the leading-zero identifier without converting it.

## Conflicting headers
Prompt: "Join these survey records." CSV headings contain both "Region" and " region ".
Expected: Flag the normalized collision by position. Confirm the intended join field rather than picking one silently.
