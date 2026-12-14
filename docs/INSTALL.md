# Install only the workflow you need

## One skill in Codex

1. Download or clone the repository from the [Remastered release](https://github.com/TahashiburRahman/astra-6-3-skills/releases).
2. Copy the chosen folder from `skills/` into `.agents/skills/` in your own project. Keep the whole folder so scripts, references, and assets come with it.
3. Open the project in Codex. Invoke the skill by its exact name, such as `$xlsx-surgical-cell-patch`.

The Office, QR and several other helpers use Python. The PDF page toolkit and the PDF mode of share preflight require the local optional dependency pypdf 7.3.1 or a newer stable 7.x release (CI pins 7.3.1). DOCX/XLSX share checks do not need it. The optional Chromium probe requires local Python Playwright 1.48 or later and Chromium. See the selected skill for requirements.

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
