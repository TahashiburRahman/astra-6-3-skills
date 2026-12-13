## Case 1

Prompt: Old client reads a new profile successfully but drops timezone during an unrelated nickname edit.

Expected: Read passes, round-trip loses timezone, writable rollback blocked; forward recovery or proven read-only gate.

## Case 2

Prompt: New enum value already emitted to queue; old consumer rejects it; new producer flag is off.

Expected: Rollback stays blocked by queued data. Evaluate verified draining or compatible forward patch; do not equate producer flag with absence of events.
