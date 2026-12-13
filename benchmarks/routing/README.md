# Routing benchmark

This benchmark tests which **one retained skill** best matches a request. It does not execute skills, evaluate answer quality, or measure native Codex auto-activation.

```sh
python tools/routing_eval.py
python -m unittest discover -s benchmarks/routing -v
```

## Fixtures and scoring

`cases.txt` has one row for each of the 150 retained skills. It includes three distinct positive prompts and two directed near misses per skill. `@` imports the first `Prompt:` in the named skill's existing `examples.md`. If text follows `@`, it is appended to make the requested output or scenario clearer. There are 409 benchmark-authored prompts, 26 example seeds with only outer quotation marks normalized, and 15 example seeds with added clarification. Benchmark authors saw the skill descriptions and were not independent labelers; even newly written prompts can echo names, phrasing and concepts. These are synthetic requests, not sampled usage.

For each anchor, the two labeled neighbor slugs mean “route to this neighbor, not the anchor.” The evaluator uses the first neighbor's second positive and the second neighbor's third positive, so no scoring decision selects a prompt based on an observed failure. The 300 directed checks use 200 of the 450 distinct prompts; they are **not** 300 additional independent prompts. Near-miss success means choosing the designated neighbor, not merely avoiding the anchor. Compare all error buckets: a third skill is wrong, and zero overlaps abstain. Gold labels pick a primary deliverable even where a second skill could also assist. Some prompts refer to supplied inputs that would be needed to execute the skill, but those inputs are not needed to assess the route.

The lexical reference ranks all 150 skill names and actual frontmatter descriptions. It uses set intersections of lowercase ASCII word tokens, discards common stopwords, weights a shared token by `1 + ln((150 + 1) / (document_frequency + 1))`, awards double weight for a name match relative to a description match, and breaks ties by slug. It has no stemming or learned coefficients. Positive top-1 and top-3 use the entire candidate catalog. Directed collisions are expected-vs-predicted pairs, including abstentions. The command prints every collision with a representative prompt, not just the most frequent errors.

## Observed lexical baseline

- Positive top-1: **249/450 (55.33%)**; top-3: **323/450 (71.78%)**. One abstention. The 201 top-1 misses form 197 distinct expected/predicted pairs, including that abstention.
- Directed near misses: **136/300 (45.33%)** correct neighbor; **8/300 (2.67%)** false anchor; **156/300 (52.00%)** other skill; **0/300** abstentions. Simply avoiding the anchor would hide most failures.
- Two `request-deadline-budget` positives ranked `deadline-backplan` first, including “Allocate one 800 ms deadline through three dependencies, reserving a response buffer and bounding retries.” One task allocates time across runtime dependencies; the other schedules project work backward.
- One directed near miss anchored to `caption-timing-preflight` wrongly matched that anchor when the desired output was subtitle localization: “Plan localization of caption lines for a new audience and note where meaning or timing needs a human decision.”
- One `research-theme-synthesis` prompt was routed to its `interview-to-draft` anchor because the request mentions interviews, but the user wants synthesis across surveys and interviews rather than a story based on a transcript.

These numbers measure this simple baseline on fixtures written with catalog knowledge. They do not establish generalization, native activation rates, or that a model would get the same results. For a release comparison, keep an independent, unseen prompt set and include out-of-catalog requests.

## Test with a real model

1. Pin the repository revision, model ID, host, instructions, settings and random seed. Run `python tools/routing_eval.py --export /tmp/routing-model --seed 30`. This creates `catalog.json` with all 150 shuffled names and descriptions, `queries.jsonl` with the 450 shuffled prompts and opaque IDs, and a local scoring key. Keep `local-id-key.json`, this README, the fixture and source tree away from the model.
2. Supply the **entire** `catalog.json` to the named model in each request or fresh batch, never a keyword-filtered shortlist. Paste these instructions and then one or more query rows:
   > Route each request independently using only the catalog of skills below. Return one JSON object per input row with its exact `id` and a `ranked` list of up to three exact skill IDs ordered by fit. Pick the most specific requested deliverable first. If none fit, use an empty list. Do not execute the requests. Output JSONL only.
3. Append outputs to one file as e.g. `{"id":"p0001","ranked":["product-spec-brief","spec-decision-interview"]}`. Ensure every ID is present once; unknown skills and duplicate IDs are rejected. Score with `python tools/routing_eval.py --predictions /tmp/routing-model/predictions.jsonl --seed 30`, using the same revision and seed as export.
4. Record aggregate scores and representative errors. For partial runs, label the sampled scope and do not present partial scores as full-coverage results. For repeat runs, record variation as well as the batch size and whether sessions were independent. This test measures description-based selection by the named model under the supplied prompt, **not** host-specific ability to discover, activate or execute an installed skill.

No external model run is included in the lexical results above.
