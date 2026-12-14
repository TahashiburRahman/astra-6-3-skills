# Examples

## Edit a single-run textbox

A board deck has a textbox labeled “Due 1 June” on slide 2. List eligible shapes, confirm its ID, and patch the exact text to “Due 8 June” in a new file. If the expected value is stale, stop: no new deck is written.

## Change a single run in a bullet list

Run `python scripts/patch.py list board.pptx --slide 2 --details`. If the intended text is the second run of the third paragraph in shape 7, pass `--shape-id 7 --paragraph 3 --run 2 --expect "June" --replace "July"`. Confirm the exact returned value before patching. The bullet, paragraph and other runs stay untouched.

## Correct an unmerged table cell

Use `--details` to confirm the table's shape ID and its physical row/column. For the single run in the second row and third column of shape 8, pass `--shape-id 8 --row 2 --column 3 --expect "42" --replace "43"`. Add both paragraph/run selectors for a complex cell; reject tables containing any merged cells. Open the separate result and verify text fit.
