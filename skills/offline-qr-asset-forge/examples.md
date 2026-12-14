## Bengali signage and PNG previews

Prompt: "Make print-ready QR assets from the exact Bengali text I supply. Export editable SVG and an 8-pixel-per-module PNG."

Write a UTF-8 manifest with an explicit error-correction level. Verify decoded bytes and keep the PNG at an integer module scale. Do not claim the poster scans until it has been checked at the intended print size.

## Raw local identifiers

Prompt: "Turn these exact hexadecimal bytes into the assets for our internal packing labels."

Supply the binary records as `hex`. Check acceptance against the actual local scanner and avoid interpreting invalid bytes as Unicode or putting the value in the human handoff.
