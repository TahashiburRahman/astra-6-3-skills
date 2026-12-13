# UI State Matrix field guide

## Decision rules
- If an operation fails, preserve eligible entries and explain retry. If the outcome is unknown, distinguish “could not confirm” from “failed”; use available status evidence before asking the user to repeat it.
- If cancellation leaves an in-flight request, decide what to do with a late response before wiring the close animation.
- If an opener disappears, return focus to the next logical control rather than to a nonexistent element.

## Worked before/after
Fictional Pollen RSVP: before, the service times out and the form clears. After design: Pending → timeout shows “Couldn't confirm” next to the retained email; focus stays on the form; retry first checks whether the original operation exists when supported. Exercise one network timeout plus double activation. Report visual feedback separately from request count.

## Failure modes and anti-patterns
A spinner with no status change is not a full pending state. Don't record “retry passed” from a static error mockup, disable every exit while waiting, or preserve sensitive fields that should be cleared.
