# Examples

## Join handouts

“Join the last two approved handouts in this order, saving to a new PDF.” Run `merge`, compare the receipt to the input order, and inspect the first page of each handout in the result.
## Extract a page range

“Make a separate PDF of pages 5 and 1–2 in that order.” Run `split --pages 5,1-2`. The expected order is 5, 1, 2 and the source stays unchanged. If the source only has four pages, refuse rather than silently dropping page 5.
## Correct rotation before reading text

“Rotate only page 2 clockwise 90°, then give me its text in a separate file.” Run `rotate`, check that only the intended page gained rotation, then run `extract-text --pages 2` with a fresh text path. Report no OCR or visual verification unless independently checked.

### Reproduce locally

With `pypdf>=7.3.1,<8` (CI tests 7.3.1) installed:

```sh
python scripts/test_pages.py
```

The tests create labeled synthetic input files with no external assets. On one three-page input, requesting pages 2–4 via ordinary Python slicing (`reader.pages[1:4]`) silently produced a two-page PDF. The toolkit rejected that invalid page selection and created no output. This comparison demonstrates a narrow fail-closed guarantee against a naive implementation, not a benefit over all PDF tools or any model-level accuracy gain.


A plain handout with an ordinary HTTPS reference link can be split or rotated; check the link count and click target locally only if you intend to navigate there. A bookmarked or tagged handbook is refused without creating a new file; do not strip those features just to make the tool accept it.
