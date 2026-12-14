# First-input activation evidence

## Freeze the fixture
Use a disposable listing with a single known product route and local action counters. Note input mode, orientation, viewport/hover media-query state only if relevant, and browser/OS or emulator version. Start each first-input row from a clean hover/focus state and known route. Reset counters independently of application hydration. Wait for an observable transition or settlement; do not pass simply because a click fired. For SPA routing, observe the route commit, and for controls observe the store change or one sandbox request rather than a tooltip.

Record one row per gesture: stimulus, event target and interactive ancestor, pointer type if exposed, cancellation/default-prevention evidence, route delta, action delta, and verdict. Mark unavailable evidence rather than guessing the cause. Avoid attaching a diagnostic handler that itself changes dispatch. In shadow DOM, event retargeting may hide internal SVG/control ancestry; use the available composed path at the appropriate component boundary and do not assume a closed shadow root exposes its internals.

## Distinguish observed branches
- **Layer steals first tap:** unobstructed coordinates hit a revealed decorative overlay; no link activation observed. Compare equivalent layout with only the overlay removed or made non-intercepting; confirm actual buttons still hit.
- **Link hit but consumed:** a click reaches the link, and the final event shows default prevented or wrapper state suppresses navigation. Inspect the preventer and retest with only that behavior changed. CSS hover can change the hit target even if JavaScript cancellation never happens.
- **Control leaks to link:** inner control runs once yet card route also changes. Separate native interactive siblings and narrow wrapper dispatch to non-interactive area. Clicking SVG/icon content still counts as activating its parent button.
- **Wrong modality assumption:** a synthesized mouse-compatible event or prior mouse use doesn't prove the gesture was mouse. Inspect pointer sequences on a hybrid session; do not use `click.detail` or missing pointer metadata to exclude keyboard or assistive activations.
- **Scroll/cancel:** cancel, drag or scrolling must not create a route or button mutation. Use actual scroll and cancellation observations, not fabricated event labels. Pointer-down navigation can preempt them.

## Compact before/after check
On a synthetic Pine card before a patch: tap one on linked image routes 0; tap two routes 1; wishlist SVG tap routes 1 and saves 1. After: one image tap routes 1 and saves 0; one independent wishlist tap routes 0 and saves 1; scrolling routes 0 and saves 0. Validate mouse hover/click, keyboard link/button and a hybrid modality switch with the same counters.

If emulation passes but the original failure is on a physical phone, leave that row unverified and give the shortest device retest: reload listing, tap image once, go back, tap a nested action once, then start a scroll on the image. Capturing independent route/action outcomes is stronger than recording the tap alone.
