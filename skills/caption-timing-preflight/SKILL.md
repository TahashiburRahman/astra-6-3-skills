---
name: caption-timing-preflight
description: Use when checking an SRT subtitle export for bad time ranges, overlaps, and lines that may be too dense before a human playback review.
---

Take thresholds from the delivery brief, not from an assumed platform. Run `python scripts/check.py TRACK.srt --max-cps N --max-line N` from this folder; both thresholds are optional positive integers. It reports cue positions, timings, and approximate counts without printing any caption text. It never edits the track.

Repair actual timing faults first. Review flagged density in context; the helper counts Unicode code points after basic SRT tag removal, not reading difficulty or grapheme width. Do not blindly shorten names, conditions, or quoted speech.

Play the exported video with its actual track. Verify synchronization, text accuracy, relevant non-speech cues, line breaks, contrast, and whether captions cover essential visuals. If you only ran the helper, say playback wasn't tested.
