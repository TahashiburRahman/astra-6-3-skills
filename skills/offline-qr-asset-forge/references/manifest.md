# Local manifest and provenance

UTF-8 JSON, at most 1 MiB, with exactly one `items` array of 1–32 entries:

```json
{
  "items": [
    {"id": "bengali-sign", "ecc": "Q", "text": "নমস্কার ⛅", "scale": 8, "quiet": 4},
    {"id": "part-tag", "ecc": "M", "hex": "00ff2381"}
  ]
}
```

Each lowercase ID is an ASCII letter/digit followed by up to 63 ASCII lowercase letters, digits, underscores, or hyphens; reserved output and Windows device names are not allowed. One of nonempty `text` or even-length `hex` is required. Text is UTF-8 with QR ECI 26. Raw bytes have no ECI claim. Error correction `L`, `M`, `Q`, or `H` must be explicit and is never upgraded silently. The encoder selects the smallest fitting version for those byte segments. Numeric/alphanumeric optimizations are not used. Default integer scale is 8 (range 1–32); default white quiet zone is 4 modules (range 4–32). Output directory must not exist and its parent must exist. A successful batch contains `<id>.svg`, `<id>.png`, and a metadata receipt without payload values. Invalid manifests or capacity failures do not publish output.

QR encoding uses Project Nayuki's [qrcodegen.py at v1.8.0](https://github.com/nayuki/QR-Code-generator/blob/720f62bddb7226106071d4728c292cb1df519ceb/python/qrcodegen.py), licensed under MIT. The complete copyright and license appear at the top of the bundled file. Only trailing spaces were removed from the upstream file, with no code changes. Upstream SHA-256: `b089855caf16185c61421ea4927c1b213cf9468940d71fa8ab11ef83662dcc84`; shipped SHA-256: `d9ac5943cb22fbd8a72e2ad846ecb055a1484ab74d8af8d118071eaeb684affb`. The manifest, staged publication, raster/vector rendering, and workflow are original.
