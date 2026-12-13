# Benchmark notes

The first screen ran one paired answer-only task per skill against public `main` at `9c7df572`. Two blind reviewers per task scored 205/207 skill-assisted answers at or above 80/100, with zero critical failures. Mean was 97.89 with a skill and 93.18 without. Those scores are unchanged; this was not a native install test, repeated trial, or comparison against Claude Code.

## Focused media retest

The original Audio Depth Storyboard and Silent Coverage Map test cases expected details the prompts did not supply. The revisions now distinguish given facts from creative proposals, preserve named cues and mechanisms, and mark what has not been verified. Audio adds a planned mono check at the busiest beat; the silent storyboard uses matching views to make the outcome visible.

Four fresh fictional tasks were run in three conditions: no skill, prior skill text, and revised skill text. Two council reviewers saw shuffled answers, the task and its scoring guidance, but not the conditions. Score weights: factual fidelity 40, coverage 25, actionability 20, transparent assumptions and verification 15. Each score is the mean of the two ratings.

| Case | Skill | No skill | Prior | Revised |
| --- | --- | ---: | ---: | ---: |
| A1 | audio-depth-storyboard | 92 | 97.5 | 100 |
| A2 | audio-depth-storyboard | 84 | 98 | 100 |
| S1 | silent-coverage-map | 98 | 95.5 | 100 |
| S2 | silent-coverage-map | 98 | 99.5 | 100 |

- **A1:** given listener location, timed footsteps and zipper, and distant surf; the zip must stay legible.
- **A2:** closed museum soundscape with a given listener position but no recordings or specified cues.
- **S1:** a toy tram's red coupling slips; a silent five-shot sequence has to show the same line before and after repair.
- **S2:** a wind-up carousel stops short of one turn; the repaired scene must prove a full turn without inventing the mechanism.

The revised answers passed 4/4 at 80/100, with zero critical flags. The prior answers also passed these clearer cases. That matters: the original low scores weren't proof the earlier skills were unusable. This small text-only retest does not demonstrate general model superiority or replace an artifact-level test.

The Data Join Cardinality description was normalized to the repository's trigger format. The full validator now passes for all 207 skill directories and the root manifest.
