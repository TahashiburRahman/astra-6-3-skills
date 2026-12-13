---
name: container-build-rehearsal
description: Use when validating a trusted container build locally while preserving the real deployment and identifying any offline dependency.
---

Inspect the authorized recipe and its context exclusions. List base image and dependency availability before running. If the build requires secrets, privilege, external pulls, or host access outside scope, stop and record the missing prerequisite.

For an approved local run use an isolated builder, a unique temporary identifier, cached inputs and disabled network access. Run the minimal entrypoint without published ports, host mounts, or privileged mode. Don't push images or reuse a deployed tag.

Verify startup, exit state, and the requested output. Clean up only rehearsal resources you created, if allowed. State what was not tested, including cross-platform or production behavior.
