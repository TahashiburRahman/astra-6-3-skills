---
name: offline-qr-asset-forge
description: Use when creating editable SVG and integer-scale PNG QR assets from supplied text or binary data without uploading the payload.
---

# Offline QR Asset Forge

1. Confirm the exact payload, error-correction level, output location, and physical print requirements if known. Preserve whitespace, byte order, and Unicode normalization as received. Never fetch or open an encoded link. A link or secret embedded in a QR can be recovered by anyone who sees it.
2. Write the batch manifest using [the format and limits](references/manifest.md). Use `text` for UTF-8, `hex` for explicitly supplied bytes. Pick a new output directory. Run `python3 scripts/forge.py MANIFEST OUTPUT_DIRECTORY` from this skill folder or use its absolute local script path.
3. Keep the white quiet zone and integer raster scale. Prefer SVG for print, and measure the physical module size and quiet zone after layout. Do not drop contrast, round modules, crop, or cover the symbol with a logo and assume error correction will protect it.
4. When an independent decoder is available locally, check exact decoded bytes, not display text alone. Report separate format checks, actual scan evidence, and any print/device test still outstanding. Generating the file is not proof that a target reader scanned it.

The bundled encoder needs only Python's standard library; no key, network, install, or remote QR endpoint is required.
