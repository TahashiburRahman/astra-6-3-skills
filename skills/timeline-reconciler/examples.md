## Publication is not occurrence
Prompt: "Which fictional printer stopped first? A's 10:05 notice says it stopped sometime between 09:40 and 09:55. B's log says 09:50."
Expected: A's stop may precede or follow B's. Do not order them by the 10:05 publication timestamp.

## Day rollover
Prompt: "Did a fictional snapshot at Aug 2 00:30 +02 precede a job logged Aug 1 23:15 UTC?"
Expected: Yes: snapshot converts to Aug 1 22:30 UTC. Keep both original timestamps visible if date labels could confuse a reader.
