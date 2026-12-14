# GPT-6.3 Astra with and without the Office editors

One independent fresh low-effort GPT-6.3 Astra session per arm and task (six sessions). The baseline had the same public input files, user constraints, and local Python tooling but no skill. The assisted arm also had the matching skill folder and helper. See the [input provenance and SHA-256s](OFFICE-SAMPLE-RUN.md). This compares the skill plus bundled tool to a capable no-skill session, not guidance alone.

| Task and requested edit | No skill | Skill + helper | What differed |
| --- | --- | --- | --- |
| Excel: change Sheet1!C3 from Carretera to Carretera B | Correct | Correct | Baseline modified the worksheet and shared-string table; the assisted final artifact modified only the worksheet. The assisted agent ran the helper and made an additional XML-header preservation adjustment. |
| Word: copy the bullet paragraph beginning “Anticompetitive practices” between the supplied boundary markers, then insert it before the paragraph beginning “Concentrated ownership” | Correct | Correct | Baseline retained the existing numbering ID; the helper remapped it to an equivalent list definition. Neither lost checked neighboring paragraphs or bullet formatting. |
| PowerPoint: change slide 1, table row 1 column 3, from Minor to Secondary | Correct | Correct | Both changed only the target slide XML. Neighboring cell values matched. |

All six artifacts opened in the verification libraries and exported to PDF in LibreOffice, with no checker findings on pages or slides expected to stay unchanged. Each Office tool went **1/1 both ways** on intended results. All sources were byte-identical to the public fixtures after the runs. The unchanged-package counts and render comparisons are available as [JSON](astra-6.3-office-ab-packages.json) and [visual results](ab-visual-results/).

No checked content was lost. XML housekeeping is not automatically an error. This is one run per arm on each of three tasks, not a reliability or speed estimate. Model completion time was not measured comparably, and edited-area fit and native Microsoft Office reopening were not tested.

## Rerun and verify

Use fresh sessions with the same local tools and no network. Give both arms the same instructions below, changing only whether the selected full skill folder is provided. Keep the original files unchanged and save the output to a new name. Fixture links and hashes are in [the public-sample run](OFFICE-SAMPLE-RUN.md). The benchmark was run with the published 5.6.1 Office editors.

| Trial folders | Input filenames | Exact task |
| --- | --- | --- |
| `excel_off/`, `excel_on/` | `input.xlsx` | Change `Sheet1!C3` from `Carretera` to `Carretera B`. Save `output.xlsx`; preserve styles, formulas, and neighboring cells. |
| `word_off/`, `word_on/` | `source.docx`, `destination.docx` (two copies of the same public fixture) | Copy the top-level paragraph between markers beginning “Morally repugnant inequality” and “Authors, artists and inventors”, excluding the markers. Insert before “Concentrated ownership”. Save `output.docx` and preserve the bullet and neighboring paragraphs. |
| `slides_off/`, `slides_on/` | `input.pptx` | Change slide 1, table row 1, column 3, from `Minor` to `Secondary`. Save `output.pptx`; preserve formatting, notes, and neighboring cells. |

Run the read-only verifier with openpyxl 3.1.5, python-docx 1.2.0, and python-pptx 1.0.2:

```sh
python benchmarks/office/verify_office_ab.py /path/to/trials
```

The verifier checks source hashes, requested values and supported neighbors, and reports changed ZIP member payloads. The JSON does not declare native compatibility or assess typography. For rendering, use the same viewer and settings as described in [Office validation](../../docs/OFFICE-VALIDATION.md).
