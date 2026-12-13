# Bundled helper edge-case proof

Run from the repository root using Python 3.12 and the standard library:

```sh
python3 tools/test_helper_edge_cases.py -v
find skills -path '*/scripts/test_*.py' -exec python3 {} -q \;
```

Verified on Linux with CPython 3.12.16: **11 edge test methods, 115 CLI invocations across all 12 helpers**; **34 existing helper tests** also passed. The edge runner used synthetic fixtures in a temporary directory, with a three-second limit per invocation. No external services, private data or non-fixture paths were used as test inputs. Symlink and FIFO tests skip on hosts that lack support; neither was skipped in this run.

## Reproduced and fixed

- Nine readers waited indefinitely when given an explicitly named FIFO with no writer. All file readers now check for regular input files before opening; the digest helper already had this check.
- All six JSON helpers emitted a traceback on 10,000 levels of nesting. They now return a controlled input error instead.
- An escaped lone surrogate in an inventory filename crashed the rename planner while writing its report. The planner now rejects unpaired surrogate code points as nonportable; valid Bengali and accented filenames still work.
- A cyclic digest root alias can make `Path.resolve()` raise `RuntimeError`; the CLI now reports it as an input error rather than a traceback.

## Coverage by helper

For each of the eight explicit-file readers below, the runner exercised an empty file, missing path, directory, invalid UTF-8, Unicode filename and data, valid symlink to a regular fixture, dangling symlink, and FIFO.

| Helper | Large or oversized stress | Other result |
| --- | --- | --- |
| Artifact Digest Ledger | Independently verified size and digest for a 2.25 MB fixture, larger than one read chunk | Zero-byte and Unicode files succeed; missing arguments, absent file, parent traversal, symlink file/directory components, cyclic root and FIFO are rejected |
| Caption Timing Preflight | 130,000-character caption reports a long-line finding | Unicode caption succeeds; empty file is invalid |
| Configuration Drift Audit | 10,000-level JSON returns an input error | Unicode key matches; empty file is invalid |
| Contrast Pair Audit | 50,000-character color and overflowed threshold are rejected | Empty color, full-width hex and path-like strings rejected; no file argument, so filesystem cases are N/A |
| Crosstab Audit | 10,000-level JSON returns an input error | Unicode stratum succeeds; empty file is invalid |
| Data Shape Preflight | Field above the runtime CSV field limit is rejected | Unicode CSV succeeds; empty file is invalid |
| Deadline Backplan | 10,000-level JSON and a duration of 10^100 minutes are rejected | Unicode task ID succeeds; empty file is invalid |
| Local Link Preflight | Large Markdown fixture with 200,000 filler lines validates a Unicode relative link | Empty Markdown succeeds; missing input/wrong suffix/FIFO rejected; a missing link is reported; inward Markdown symlink allowed, outward Markdown input rejected and outward link reported |
| Procedural Visual Study | Oversized width/count and a 5,000-digit seed are rejected | No arguments produce valid default SVG; empty count and nonnumeric Unicode seed rejected; impossible placement reports underfill; no file argument, so path/symlink cases are N/A |
| Protected Crop Planner | 10,000-level JSON and out-of-range canvas dimension are rejected | Unicode target label succeeds; empty file is invalid |
| Reversible File Plan | 10,000-level JSON returns an input error | Unicode filename succeeds; lone surrogate is rejected; empty file is invalid; no actual rename is attempted |
| Skill Improvement Loop | 10,000-level JSON returns an input error | Unicode case ID succeeds; empty file is invalid |

An input error is exit 2 with an error on stderr, no report and no traceback. Exit 1 is valid when a helper reports a finding or an incomplete result. Direct-file readers preserve explicitly named symlinks to regular files; the rooted helpers have their own symlink rules as shown above. These are stable-fixture checks, not guarantees against concurrent filesystem replacement. The large fixtures do not establish a maximum file size or general memory/time bound.
