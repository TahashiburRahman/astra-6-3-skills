# Fictional practice cases

## Retry after timeout
**Fixture:** Fake signup times out and initial response later arrives.
Expected: Report rows for submit, duplicate activation, timeout, late response and recovery; mark deduplication unverified unless request evidence exists.

## Booking dialog
**Fixture:** Open with Enter, dismiss with Escape; also check a narrow touch view with keyboard open.
Expected: Verify focus returns to Book (or a sensible successor if removed) and date/Save are reachable; list touch as untested if no interaction environment.
