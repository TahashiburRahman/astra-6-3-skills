## Invisible character in a parser
Prompt: "The fictional inventory parser drops the third line on Windows. Add a regression."
Expected: Reduce the input to the lines needed and retain CRLF if it explains the behavior. Assert the actual parsed records and verify the new test fails for the expected reason before the fix.

## Flake is not a pass
Prompt: "One in ten runs publishes a summary with the last item missing."
Expected: Keep a small deterministic input and record reproduction frequency. Test the dependency ordering, not a longer sleep. Label the evidence if the failure remains intermittent.
