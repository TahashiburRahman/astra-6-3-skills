---
name: reproducible-demo-brief
description: Use when preparing a demo that independent judges, teammates, or users should be able to reproduce without help from its maker.
---

Pin the exact artifact version, access path, environment, and starting state. Pick one primary claim and give a short replay that would confirm it. Include a lower-cost manual or local fallback for inaccessible runtimes. Use synthetic demo inputs and don't expose keys or private accounts.

Give the expected visible result and one failure or boundary case. Provide evidence for actions actually run, then list what the replay does not prove. Include a clear reset step, and avoid conflating polished screenshots with observed behavior.

Ask an independent reviewer to run the script when authorized; otherwise label it author-replayed or unverified. Don't promise access, device support, or performance you haven't verified.
