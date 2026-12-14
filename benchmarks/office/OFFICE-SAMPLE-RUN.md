# Office-authored public sample run for 5.6.1

The originals were downloaded from public Microsoft sources. Their extended properties name Microsoft Excel, Microsoft Office Word, and Microsoft Office PowerPoint respectively. We do not redistribute the documents. All edits went to new files.

| Office-authored input | Edit and package check | LibreOffice PDF render comparison |
| --- | --- | --- |
| [Microsoft Financial Sample workbook](https://learn.microsoft.com/en-us/power-bi/create-reports/sample-financial-download) | `Sheet1!C2`: Carretera → Carretera A. Only the target worksheet changed; 25 other package members byte-identical. | 48 pages before and after. Pixel changes on the intended page 1 only; expected text found in the exported PDF. |
| [Microsoft Open XML SDK Word bullet fixture](https://github.com/dotnet/Open-XML-SDK/blob/431ab05cf160248cc3885a4a766026d4f8243792/test/DocumentFormat.OpenXml.Tests.Assets/assets/TestDataStorage/v2FxTestFiles/wordprocessing/bullet/bullet-simple.docx) | Copied one bullet paragraph before a known anchor in a separate copy of the document. Document and numbering changed; 21 other members byte-identical. | One page before and after. The expected paragraph is visible in the exported PDF; pixel changes on page 1. |
| [Microsoft Open XML SDK PowerPoint table fixture](https://github.com/dotnet/Open-XML-SDK/blob/431ab05cf160248cc3885a4a766026d4f8243792/test/DocumentFormat.OpenXml.Tests.Assets/assets/TestDataStorage/v2FxTestFiles/presentation/Table_Small.pptx) | Slide 1, shape 6, physical row 1, column 2: Major → Primary. Only the slide XML changed; 41 other members byte-identical. | One slide before and after. The expected label is visible in the exported PDF; pixel change confined to the edited page. |

SHA-256 of the inputs:

- Excel: `c3f17156ab7c192571ecfc742e88c16a4b7243a4d4b4a420fcb68dec44e10196`
- Word: `eca7384a68eb499231a1079898dae51e3e17930cf4d6f4316478d0dc91c0ce8d`
- PowerPoint: `9bc9d6c5830d93e4e8c8e6ac8bf58c919692616432c53e5bb108415d6184ac46`

Exported with LibreOfficeDev 26.8.0.0.alpha0 and compared with local Poppler at a 1,024-pixel maximum edge. The tagged PDF export was also used as a refusal control: the PDF page toolkit reported that accessibility tags could not be preserved and wrote no file. The separate generated PDF tests cover preserved passive web links.

Native Word/Excel/PowerPoint reopening, macro behavior, pivot refresh, human review of text fit and model-vs-model time have not been verified. A pixel comparison with page 1 expected to change cannot certify anything inside that edited page.
