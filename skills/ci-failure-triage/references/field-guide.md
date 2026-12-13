# Field guide: ci-failure-triage

Follow dependencies, not timestamp order across jobs. Before diagnosis: missing results.xml looks causal. Corrected: frozen update rejected manifest/lock mismatch, tests never ran, XML was never created. The same revision, manager version, and frozen flags matter to the next check. A non-frozen local run or green retry does not invalidate first-attempt evidence. Avoid pasting credentials or counting cancellation as another error.
