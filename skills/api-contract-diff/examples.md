## Input vs output
Prompt: "Compare fictional contracts that make a request field optional and change a response count to a string."
Expected: Separate request acceptance from response parsing compatibility; flag the response type change with a fixture.

## New enum value
Prompt: "The fictional API added a status value. Is that harmless?"
Expected: Review consumer handling of unknown values; mark compatibility conditional if the consumers are unseen.
