# Godot Frame Budget field guide

## Decision rules
- If slow frames primarily follow first exposure to an effect, separate that startup hitch from steady frame budget; do not average them together.
- If FPS is capped or timing data are absent, use reported CPU/GPU time and caveat the attribution rather than treating capped FPS as headroom.
- If an optimization removes a readable navigation cue, log that tradeoff and protect task clarity with a replay requirement.

## Worked before/after
Fictional Rook Plaza, 60 FPS target (~16.67 ms/frame): hypothetical baseline tail is 22 ms and median is 14 ms, with a spike at the overhead turn. Proposed comparison: change only decorative shadow casting, replay the same seeded 30-entity route, report median and 95th percentile for matched warm runs and require the exit marker remain legible. No gain is presumed.

## Failure modes and anti-patterns
Don't compare across renderer changes, FPS caps, different entity counts or cold-versus-warm runs. Don't assume CPU plus GPU time equals frame duration.
