# Benchmark notes

## Current v5 evidence

The [XLSX preservation replay](../benchmarks/office/XLSX-PRESERVATION.md) is a direct comparison of two edit tools on one workbook. Both produced the correct cell value; Astra preserved 10/10 unrelated parts versus 7/10 for an openpyxl round trip. This is evidence for a narrow tool choice, not a model win.

## v4 evidence

### Focused GPT-6.3 Astra checks

Fresh, separate low-effort Astra sessions received the same synthetic tasks, either alone or with the core guidance from one released skill. These small checks did not run the native Codex plugin or measure time.

| Task | Skill | No skill | With skill | Observation |
| --- | --- | --- | --- | --- |
| Filter an order receipt without bypassing validation | Minimum Diff Proof | 8/8 | 8/8 | Both patches were identical and passed the same executed tests. The skill answer gave a clearer before/after example. |
| Reconcile two report scopes with conflicting or incomplete evidence | Rollup Measure Receipt | 8/8 | 8/8 | Each response matched four expected fields per report. These were answer-only checks. |

Use the tool-backed workflows for their packaged behavior, not because a tie implies better model output. Prefer no skill when it meets the same quality and verification bar. A future recommendation requires a measured advantage on that workflow: correctness, risk reduction, or time to a checked result.

### Earlier v4 checks

The [UI benchmark](../benchmarks/ui-polish/README.md) tied at 31/31 and 83/83 across the tested conditions, including no skill and free Impeccable guidance. The trusted 83-check artifact replay passed 83/83. This is not a benchmark against the Claude model or native Claude Code, and neither model speed nor end-to-end install was measured. To compare speed, use the same held-out task and tools in fresh sessions and report both pass rate and time to a verified passing artifact. Separate picker/setup time from model and validation time.

In an offline Chromium replay of the seven search queries that failed during the V4 audit, the previous picker returned no results (0/7) and the updated picker ranked the intended skill first for 7/7. The edited draft also survived filtering. This regression set was used to fix the picker; it is not an unseen benchmark or a model-speed test.

## Historical answer-only screen (207 skills)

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

## v3 Remastered: repeated objective comparison

```sh
python tools/hard_benchmark.py prepare --work ./benchmark-inputs
python tools/hard_benchmark.py score --work benchmarks/hard/runs --repeats 3
```

Eighteen new, independently sourced fictional tasks include a Python slice patch with six hidden-in-runner cases, a formula range and reference repair, join and CSV edge cases, and measured clipping and hit interception. The exact-answer scorer and all nine run files are in [benchmarks/hard](../benchmarks/hard). Preparing inputs does not call a model. The recorded run used separate agent sessions for each arm and repeat, with no score keys supplied to the runners. The skill arm saw the relevant entry and field guide, not the benchmark answers. Runners could calculate from the synthetic inputs; they did not run the supplied artifacts. The scorer executed the restricted Python slice expression over six cases.

| Condition | Three run means | Overall mean | Population SD across run means |
| --- | --- | ---: | ---: |
| No skill | 100 / 100 / 100 | 100 | 0 |
| Generic verification instruction | 100 / 100 / 100 | 100 | 0 |
| Astra skill | 100 / 100 / 100 | 100 | 0 |

Total: 162 answers. **No skill beat the generic baseline on this instrument.** The new fixtures are objectively checkable and were repeated, but all arms saturated the measure. This establishes correct outputs for these cases, not that skill text improved them. Answers with omitted real-world steps can still score highly if those steps were not measured. No Claude Code or cross-model run was performed.

Mark these tested skills for **discriminating task rework**, not evidence-free removal: `minimum-diff-proof`, `minimal-regression-case`, `patch-review-triage`, `ci-failure-triage`, `migration-rehearsal`, `rollback-compatibility-gate`, `data-shape-preflight`, `data-join-cardinality`, `output-contract-check`, `spreadsheet-formula-audit`, `crosstab-audit`, `claim-source-matrix`, `deadline-backplan`, `first-screen-evidence`, `ui-state-matrix`, `decision-expiry`, and `handoff-checkpointer`. A useful next experiment gives the agent an underspecified repo task and grades the changed artifact with hidden tests, without naming the checks in the prompt.

## Routing on the 150-skill inventory

The [routing fixtures and tools](../benchmarks/routing/README.md) cover 450 positive prompts (three per skill) and 300 directed near misses (using 200 distinct reused queries). The lexical baseline routed 249/450 top-1 and 323/450 top-3; for near misses it routed 136/300 to the intended neighbor, eight to the anchor that should not trigger, and 156 to other skills.

A model-assisted routing run loaded all 150 descriptions and predicted up to three IDs on each blind prompt in three independent shards. It routed **447/450 top-1** and **447/450 top-3**; 3 abstained. For directed near misses: 300 to the intended neighbor, 0 to the wrong anchor, 0 to other skills, and 0 abstentions. This is one pass with supplied descriptions, not Codex automatic discovery telemetry.

Observed model collisions (intended → selected): `artifact-digest-ledger` → `abstain` (1), `interview-to-draft` → `abstain` (1), `offline-pdf-text-triage` → `abstain` (1). See the complete [results](../benchmarks/routing/model-results.json).

After Phase 6 description refinements, the same 450 prompts were rerun against the final catalog. Final lexical top-1/top-3: **248/323 of 450**. Final model top-1/top-3: **449/450 of 450**. These reused prompts are a regression check, not a fresh held-out validation set. The original Phase 4 descriptions are pinned in `benchmarks/routing/catalog-used-v3.json`; final result files have the `-final-results.json` suffix. See [Office admission experiments](PHASE6-ADMISSION.md) for the artifact comparison.
