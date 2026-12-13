---
name: plugin-bundle-preflight
description: Use when packaging a skills-only AI plugin for local or private distribution and you need evidence that it contains the intended subset and installs.
---

Pin the target host format and package version. Make an explicit allowlist of included skills. Check that the archive root contains the manifest and each intended skill entry, not a second wrapper folder. Exclude private fixtures, caches, credentials, symlinks, and unrelated configuration. Include the license.

Build twice into separate output locations and compare hashes if reproducibility matters. Open the actual final archive in a disposable sandbox or import into an isolated host profile if authorized. Verify one or two named entrypoints or mark host loading untested; unpacking is not installation and installation is not behavior testing.

Report separately: built, inspected, installed, exercised. Do not auto-install on the user's host or publish the package merely because local checks passed.
