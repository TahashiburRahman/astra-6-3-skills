## Same artifact at handoff
Prompt: "Make a checksum receipt for two fictional ZIPs."
Expected: Name the two files explicitly, sort by relative filename, and compare SHA-256 after download.

## Filename is familiar
Prompt: "The fictional export has the same name but was uploaded again."
Expected: Recompute the digest; compare actual bytes to a trusted receipt rather than treating the filename as proof.
