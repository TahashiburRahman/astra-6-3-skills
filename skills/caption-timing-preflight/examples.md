## Dense or overlapping
Prompt: "Preflight a fictional trailer track at the delivery brief's 18 characters per second."
Expected: Run with `--max-cps 18`, report affected cue numbers, and distinguish overlap from a density warning. Don't change the file.

## Text-only does not prove sync
Prompt: "Are these fictional captions synced? I only have the SRT."
Expected: Check timestamps for invalid ranges, but mark sync with dialogue as untested until audio or video is supplied.
