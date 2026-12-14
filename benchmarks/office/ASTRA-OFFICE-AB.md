# GPT-6.3 Astra with and without the Office editors

One independent fresh low-effort GPT-6.3 Astra session per arm and task (six sessions). The baseline had the same public input files, user constraints, and local Python tooling but no skill. The assisted arm also had the matching skill folder and helper. See the [input provenance and SHA-256s](OFFICE-SAMPLE-RUN.md). This compares the skill plus bundled tool to a capable no-skill session, not guidance alone.

| Task and requested edit | No skill | Skill + helper | What differed |
| --- | --- | --- | --- |
| Excel: change Sheet1!C3 from Carretera to Carretera B | Correct | Correct | Baseline modified the worksheet and shared-string table; the assisted final artifact modified only the worksheet. The assisted agent ran the helper and made an additional XML-header preservation adjustment. |
| Word: copy the bullet paragraph beginning “Anticompetitive practices” between the supplied boundary markers, then insert it before the paragraph beginning “Concentrated ownership” | Correct | Correct | Baseline retained the existing numbering ID; the helper remapped it to an equivalent list definition. Neither lost checked neighboring paragraphs or bullet formatting. |
| PowerPoint: change slide 1, table row 1 column 3, from Minor to Secondary | Correct | Correct | Both changed only the target slide XML. Neighboring cell values matched. |

All six artifacts opened in the verification libraries and exported to PDF in LibreOffice, with no checker findings on pages or slides expected to stay unchanged. Each Office tool went **1/1 both ways** on intended results. All sources were byte-identical to the public fixtures after the runs. The unchanged-package counts and render comparisons are available as [JSON](astra-6.3-office-ab-packages.json) and [visual results](ab-visual-results/).

No checked content was lost. XML housekeeping is not automatically an error. This is one run per arm on each of three tasks, not a reliability or speed estimate. Model completion time was not measured comparably, and edited-area fit and native Microsoft Office reopening were not tested.
