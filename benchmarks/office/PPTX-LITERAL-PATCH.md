# One literal in a chart-bearing slide deck

Run `python benchmarks/office/replay_pptx_literal_patch.py` with python-pptx 1.0.2 to regenerate the fixture and the [results](pptx-literal-patch-results.json). The Astra helper itself uses only Python's standard library.

Both methods checked the same old value, updated the intended text, preserved its bold formatting, and retained all 49 unaffected ZIP members. Astra also changed only the target text bytes within the slide XML. The python-pptx library round trip normalized a legal single-quoted attribute that the benchmark deliberately put in the input to test serialization. This is a narrow lexical benefit, not a finding that the comparator damaged visible formatting, the chart, or speaker notes. A stale Astra request was separately refused with no output.

This is one synthetic chart-bearing deck, not a test of Microsoft PowerPoint, signed or macro-bearing decks, text fit, model performance, or speed.
