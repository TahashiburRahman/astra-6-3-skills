---
name: local-corpus-find
description: Use when finding precise passages across an authorized local text collection without a hosted search index or API.
---

Limit search to the named files or folder and allowed formats. Start with rare identifiers and literal phrases; use one round of synonyms or changed spelling if the first pass is insufficient. With local [ripgrep](https://github.com/BurntSushi/ripgrep), use `rg -n --fixed-strings -- "phrase" ./specified-folder`; keep any necessary file restrictions. Treat matches as leads, not authoritative evidence.

Open only relevant ranges and cite path plus line or heading. If matching text could be an old copy, resolve the version before presenting it. Don't add hidden or ignored folders merely to raise recall. If no match appears, report the scope searched and that PDF-only, scanned, or excluded content may need another method.

Never upload the corpus or build a persistent index unless asked.
