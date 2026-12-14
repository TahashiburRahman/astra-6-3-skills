# Examples

## Copy a marked handoff

Prompt: Copy the paragraphs between START HERE and END HERE in source.docx into destination.docx immediately before INSERT HERE. Save a new editable Word document. Keep the two inputs untouched.

Expected: The selected text, numbered list and inline picture appear in order, the insertion anchor remains, and all picture/number identifiers resolve to the imported definitions rather than colliding destination entries.

## Refuse ambiguous boundaries

Prompt: Copy the paragraphs after START HERE and before END HERE, but the source includes two START HERE paragraphs.

Expected: Identify the ambiguous source marker. Do not generate a partially copied document; ask for a uniquely named marker or a different bounded selection.
