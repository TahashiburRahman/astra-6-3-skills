# Office edit validation and visual review

Compare matching PDF exports from the same Office viewer, version, fonts, and print settings. Use trusted local copies and a separate output. If a narrow editor refuses, do not silently use a whole-file editor. Explain the refusal, the broader method and its risks, and ask before switching.

With local Poppler available:

```sh
python tools/office_visual_check.py before.pdf after.pdf --expect-change 2
```

Repeat the flag for other pages where the requested edit should appear. The tool flags page-count and geometry changes and pixel differences on every page that should stay unchanged. It also reports the bounds of changes on expected pages. Visually inspect the edited area for overflow, wrapping, and text disappearance; an expected page's pixels changing is not a layout pass.

## Evidence labels

- **Generated:** synthetic fixtures made for the test, including refusals and pixel-difference controls.
- **Office-authored sample:** public inputs report Microsoft Office as the writing application. The release smoke is separate from generated fixtures.
- **Native Microsoft Office:** saved output reopened and checked in desktop Word, Excel, or PowerPoint. This remains unverified. LibreOffice render evidence does not count as native Office evidence.

See [the public-sample run](../benchmarks/office/OFFICE-SAMPLE-RUN.md) for exact results. The [GPT-6.3 Astra real-file comparison](../benchmarks/office/ASTRA-OFFICE-AB.md) provides one run per editor per condition. All six edits passed the scoped checks. It did not measure end-to-end timing or native Microsoft Office compatibility.
