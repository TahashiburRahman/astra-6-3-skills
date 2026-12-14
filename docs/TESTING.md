# Testing and QA

Run from the repository root. The CI job uses Python 3.12, PyYAML 6.0.3, and Node.js 22. PyYAML is for the maintainer validator, not a dependency of every skill. CI uses a hash-locked wheel on its Ubuntu runner. Individual helpers document their own requirements.

## Quick checks

```sh
python -m pip install PyYAML==6.0.3
python tools/check_cycle.py skills
python tools/test_catalog_consistency.py
python tools/test_build_packs.py
node tools/check_offline_explainer.mjs
node tools/check_starter_picker.mjs
```

Use `python tools/check_cycle.py skills/<name>` for a focused edit. The [CI workflow](../.github/workflows/checks.yml) also runs the repository and skill Python tests. To verify distribution, build the packs into a fresh output directory with `python tools/build_packs.py --out ./local-build`; inspect the archive and its root manifest before trying the host's installation flow.

## How to interpret results

- **Structure:** The metadata parser, live inventory, and package tests detect missing files, names, links in the inventory, or orphaned skills. A valid ZIP is not proof the plugin installed in Codex.
- **Artifacts:** Use a synthetic input and a known-good and known-bad control for scripts that transform files. A renderer, decoder, or native app test is separate from XML structure, browser simulation, or a headless engine check.
- **Model outcome:** Give the same model, effort, inputs, and tools the same task, with and without the block of skill guidance and its bundled resources. If changing an existing skill, include the old version where it is relevant. Decide the rubric before running the comparison. Verify the actual output when possible; store scores, conditions, fixture scope, and known limitations. Never describe a tie as an improvement. If both arms pass, measure time to a verified result or use a harder task with meaningful failure modes. Keep tool functionality, model output quality, and model latency as separate claims.

See [benchmark notes](BENCHMARK-NOTES.md), the [offline UI polish comparison](../benchmarks/ui-polish/README.md), and [the changelog](../CHANGELOG.md) for results. This documentation release does not establish new native-host or device coverage.
