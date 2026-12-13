# Godot Input Context Map field guide

## Decision rules
- If Confirm shares a gameplay binding, consume the event in the current owner and require release before accepting a new edge across a context boundary.
- If a device disconnects without emitting a release, clear only its held contributions and preserve alternate devices' control.
- If touch drag is canceled by an overlay, treat the cancellation as release regardless of finger position.

## Worked before/after
Fictional Parcel Dash: before, holding the pad's South button while resuming a pause activates Dash. After design: pause owns South as Confirm; the resuming edge is consumed, holding does not dash, release re-arms and fresh press initiates exactly one dash. Trace all four steps and replay keyboard Enter's binding if it overlaps.

## Failure modes and anti-patterns
Don't wire the same action in both owners, clear keyboard state because a controller unplugged, or infer focus-loss behavior from a stationary idle test.
