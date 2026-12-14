# Offline UI polish and keyboard regression

**Scope:** two fictional storefronts, not a product-wide or cross-model ranking. Clean GPT-6.3 Astra sessions at the same low reasoning effort received the same task, local input, Chromium, and Playwright. The comparison arm used the [free Impeccable polish guidance](https://github.com/pbakaus/impeccable/blob/31460a05b2a374c3838a32e3d5739a4dc679a8c7/.agents/skills/impeccable/reference/polish.md) and its local reference text at that pinned revision, with its documented launcher-unavailable fallback. Vendor scripts, hosted options and paid features were not used or compared. No vendor materials are redistributed with this benchmark.

| Fixed benchmark | No skill | Existing Astra | Updated Astra | Impeccable guidance |
| --- | ---: | ---: | ---: | ---: |
| Checkout visual and keyboard polish | 31/31 | 31/31 | 31/31 | 31/31 |
| Second checkout plus repeatable browser verifier | 83/83 | 83/83 | 83/83 | 83/83 |

The first round used the updated guidance before the reusable probe was added. The second round used the guidance plus probe. Both rounds tied; neither establishes higher scores or better visual taste. The updated skill packages an offline probe so developers can repeat measurements without writing a browser audit from scratch. The packaged probe also passed the second fixture through a small adapter with the updated checkout, independently of the model's own checker. The unmodified first checkout scored 14/31; an otherwise-correct second-round control using only center hits scored 75/83 (edges were missed).

## Replay the second fixture

**Run only trusted, reviewed candidates on your machine.** The grader executes the candidate's Python helper and launches Chromium without its sandbox. Browser request checks do not isolate Python, credentials, or local files. For third-party submissions, review the code first and use a disposable VM with no secrets, shared files, or network access.

Use local Python with Playwright 1.48 or later and an existing Chromium binary. From this folder, run:

```sh
CHROMIUM_EXECUTABLE=/path/to/chromium python3 evaluator/grade.py evaluator/good
```

Or replace `evaluator/good` with an answer folder containing `index.html`, `styles.css`, `checkout.js`, and an `audit.py` following [the task contract](starter/TASK.md). The grader uses 20 locally reproducible audit cases and desktop/compact checkout checks. Keep the evaluator separate from any future test arms; these now-public fixtures should not be treated as fresh holdouts. This is headless Chromium evidence, not certification for physical touch devices, screen readers, or WCAG as a whole.
