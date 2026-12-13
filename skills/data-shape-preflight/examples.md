## Case 1

Prompt: Tab export contains 00112 and a quoted field with an embedded newline.

Expected: Use tab and count logical rows including header for diagnostics. Preserve 00112 as text and don't share raw cell values.

## Case 2

Prompt: CSV headings are Region and ' region '; user's planned join uses region.

Expected: Report normalized collision by position and block import until the join field is confirmed.
