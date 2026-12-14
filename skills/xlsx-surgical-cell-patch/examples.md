# Examples

## Correct one label without disturbing shared text

Prompt: "In the Sales Q4 sheet only, change B2 from Shared label to Revised বাংলাদেশ. Keep the exact spaces in the replacement below."

```json
{"edits":[{"sheet":"Sales Q4","cell":"B2","expected":{"type":"string","value":"Shared label"},"replace":{"type":"string","value":"  Revised বাংলাদেশ  "}}]}
```

The replacement becomes private inline text in B2. Other cells that point at the original shared string keep their existing display.

## Refuse a stale batch as a whole

Prompt: "In Sales Q4, change C2 from 125 to 130.25 and D2 from boolean true to false. Save a separate workbook." If either expected value is different, do not partially apply the other correction. The literal string "true" is also not the boolean true. A stale report is not approval to adjust the manifest.
