---
name: graceful-shutdown-contract
description: Use when deployments or restarts interrupt work already accepted by a service.
---

# Graceful Shutdown Contract

1. Map readiness and termination events relative to traffic removal.
2. Stop accepting new work, drain or checkpoint current work, and reserve cleanup time.
3. Specify observability for abandoned work and what forced termination can lose.
