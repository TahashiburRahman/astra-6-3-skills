## Parallel tracks
Prompt: "Print at 17:00 +06. Writing takes 90 min, design 40, final review 30 after both."

```json
{"deadline":"2026-08-01T17:00:00+06:00","as_of":"2026-08-01T14:30:00+06:00","tasks":[{"id":"write","minutes":90},{"id":"design","minutes":40},{"id":"review","minutes":30,"after":["write","design"]}]}
```

Expected: Review latest 16:30, writing 15:00, design 15:50, all +06. Margin from 14:30 is 30 minutes, not the result of adding parallel durations.

## Hidden review queue
Prompt: "Can a two-hour job fit a four-hour window when reviewer response isn't guaranteed?"
Expected: Do not treat review as zero. Put the review wait on the graph with an explicit bound or say feasibility is conditional.
