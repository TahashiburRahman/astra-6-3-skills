# Install only the workflow you need

| Download | Contains |
| --- | --- |
| [5.6.1 Full plugin ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/releases/download/v5.6.1/Astra-6.3-Skills-v5.6.1-Plugin.zip) | All fourteen workflows |
| [5.6.1 Core plugin ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/releases/download/v5.6.1/Astra-Core-v5.6.1-Plugin.zip) | Excel, Word, PowerPoint, and browser checks |
| [5.6.1 source ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/archive/refs/tags/v5.6.1.zip) | Published source, docs, and visual comparison tool |
| [Current `main` source ZIP](https://github.com/TahashiburRahman/astra-6-3-skills/archive/refs/heads/main.zip) | Newer unreleased changes, including supported Word style-hidden text checks |

The two plugin ZIPs are the frozen 5.6.1 release assets. For the newer changes, use the `main` source folder and its matching instructions. A source ZIP is not a ready-to-upload plugin ZIP.

## One skill in Codex

1. Download one of the source ZIPs above, or clone the repository.
2. Copy the chosen folder from `skills/` into `.agents/skills/` in your own project. Keep the whole folder so scripts, references, and assets come with it.
3. Open the project in Codex. Invoke the skill by its exact name, such as `$xlsx-surgical-cell-patch`.

The Office, QR and several other helpers use Python. The PDF page toolkit and the PDF mode of share preflight require the local optional dependency pypdf 7.3.1 or a newer stable 7.x release (CI pins 7.3.1). DOCX, XLSX, and PPTX share checks do not need it. The optional Chromium probe requires local Python Playwright 1.48 or later and Chromium. See the selected skill for requirements.

## Core pack

The core pack contains the Excel, Word and PowerPoint editors plus the browser check. Build just that pack with `python tools/build_packs.py --out ./local-build astra-core`, or download it from the release assets. For the separate before/after Office render comparison, use the source checkout and the [visual review](OFFICE-VALIDATION.md).

## Optional plugin packs

The release includes the all-in-one plugin ZIP. Build any of the five named archives, including the all-in-one bundle, from a source checkout:

```sh
python tools/build_packs.py --out ./local-build
```

To install the all-in-one checkout in Codex CLI, intentionally opting into all fourteen workflows:

```sh
codex plugin marketplace add .
codex plugin add astra-skills-lab@astra-lab-local
codex plugin list
```

Run those commands from the source checkout, not from the downloaded plugin ZIP. Start a new session after installation. Native Windows/macOS Desktop and ChatGPT upload are not verified. Attaching the ZIP to an ordinary chat does not install it.
