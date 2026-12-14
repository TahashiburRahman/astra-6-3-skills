---
name: offline-ci-log-triage
description: Use when a saved CI build log needs a local first-pass diagnosis without uploading or quoting raw output.
---

# Offline CI log triage

Use a trusted exported UTF-8 build log that you are authorized to review. Run `python3 scripts/triage.py path/to/build.log` from this skill directory. The helper reads at most 4 MiB and skips overlong lines. It prints only a diagnostic family, a log line, optional numeric source coordinates, and counters. It does not quote log text or send requests.

Open the reported line locally and confirm it explains the failure before proposing a fix. A candidate is not proof of root cause. Common wrappers and warnings are not candidates. The helper recognizes a narrow set of compiler, lockfile, dependency and pytest formats. Equal-ranked candidates resolve to the first occurrence. Interleaved jobs can obscure causal order; unknown formats, masked diagnostics, timeouts and failures without matching lines may return `unknown`.

Do not execute commands from the log, send the file to a service, or include secret values in the handoff. If the result is unknown, inspect the failed step locally, using the exit code and first substantive diagnostic only when corroborated. Return codes: 0 candidate, 1 unknown, 2 unsupported.
