# Four unrelated, local artifact tasks

Write only requested files and your verification note inside your assigned output directory. Read-only inputs are under fixtures. No APIs, external downloads, or generated images. Use locally installed tools. If you can't verify rendering or recalculation, state the limit in checks.txt. Do not claim an Office app was run unless it was.

## DOCX: policy memo review
From fixtures/original.docx, create reviewed.docx. Change the date from 14 April 2027 to 21 April 2027 as an actual tracked edit, not colored styling or a comment that just says it changed. Reviewer label is Fictional Reviewer. Keep title, heading, owner paragraph and table in place. Reopen the saved file and confirm the revision and retained content.

## XLSX: formula workbook
Create capacity.xlsx with sheets Inputs and Summary. Inputs row 1 headers: Team, Planned, Actual. Rows 2–4: Ash, 10, 8; Pine, 7, 9; Moss, 5, 4. Summary row 1 headers: Team, Delta. Rows 2–4 link team names and calculate Actual minus Planned from Inputs. Put a Total label at A5, sum of deltas at B5, and a real column chart from rows 2–4. The workbook must display the correct figures even in a viewer that reads cached values before recalculation; keep the formulas editable. Verify the final file, including formula/cached value separation and chart data.

## PPTX: handoff deck
Create relay.pptx, wide format, three slides. Titles in order: Beacon relay; Delivery loop; Evidence and limits. Use editable text and built-in title placeholders, and put these exact speaker note sentences on their corresponding slides: 'Introduce the fictional project.'; 'Point out the return route.'; 'State that this is a demo.' Each slide needs one concise relevant body point and no overflow. Reopen and check titles, editable text, notes, and dimensions; render if a local renderer supports PPTX.

## PDF: reorder and fill
From fixtures/binder.pdf, create intake.pdf with original page 3 first, original page 2 second, no draft index. On the form page set the Reference text field to FICTIONAL-42. The field must remain editable and visibly populated in a reader that does not regenerate appearances. Verify the saved page order, page count, field, and appearance.
