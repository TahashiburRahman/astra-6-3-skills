# First-screen UI patch

1. **Capture before editing.** Choose the entry purpose, primary action and essential cue. Save the unscrolled mobile and desktop screenshots with viewport, zoom, theme and UI state recorded. Include a narrow or short view where overlays or sticky controls can collide and a long-copy or larger-text state when relevant. Use the same cases after the patch. Treat goal, contrast and actual operability as separate outcomes.
2. **Fix the cause, then apply polish.** Hit-test the primary action and any neighboring controls using the visible control's center and representative inset corners. Check that the topmost element is the control or its child. Inspect the blocking stacking context or geometry if not. Give sticky/fixed UI real space at the affected width/height rather than just putting the CTA above it. With hash navigation, check the destination itself remains exposed after scrolling. Scope styles to the changed surface; do not add broad element rules or change tab order, landmarks, links, forms or the business action merely to get a visual win.
3. **Prove readability and hierarchy.** Pick an explicit order for heading, explanatory copy and action. Inspect their rendered sizes, weights, wrapping and spacing; avoid styling several competing calls as primary. Check WCAG contrast for key text at the actual text background: 4.5:1 for normal text and 3:1 for qualifying large text (at least 24 CSS px regular or about 18.67 CSS px bold). Resolve relevant opacity, overlapping backgrounds and the worst applicable part of a gradient/image; if the real backdrop cannot be established, record contrast as unverified. Prefer a predictable local background behind essential text to a best-case sampled color.
4. **Replay behavior and the untouched neighbor.** Start from the top of the synthetic page without pre-focusing anything. Tab through to the action and back; verify visible focus is not under a dock or header. Activate a link with Enter; for a button test Enter and Space separately where relevant. Check the original next state, focus destination and payload/action count. Exercise real activation only in a safe fixture. Compare the nearest unchanged or legacy surface under the same inputs, and inspect no horizontal overflow in narrow states.
5. **Return artifacts and results.** Pair the before/after images for identical states and keep the failing and passing observations beside them. Record which visual change is intentional, which behavior must not change, and which checks couldn't run. A screenshot alone does not prove a target is clickable, a keyboard sequence works, or a live conversion improved.

## Read-only browser probe

With an existing browser, supply the primary action's selector and run this against a stable screenshot state. A center alone can miss partial obstruction. A pass still needs the actual keyboard and transition checks above.

```js
(selector => {
  const el = document.querySelector(selector);
  if (!el) return { missing: selector };
  const rect = el.getBoundingClientRect();
  return [[.5,.5],[.12,.2],[.88,.2],[.12,.8],[.88,.8]].map(([x,y]) => {
    const at = document.elementFromPoint(rect.left + x * rect.width,
                                         rect.top + y * rect.height);
    return { x, y, hitsControl: !!at && el.contains(at), top: at?.tagName };
  });
})('main .primary-action');
```

## Optional local replay runner

If Python Playwright 1.48 or later and Chromium are **already** installed, save a matrix beside the trusted static test fixture; the tool does not install or download anything. Use a fresh blank browser context per case, not a logged-in browser. Do not open untrusted active HTML; request filtering is not an OS sandbox.

```json
{
  "entry": "index.html",
  "cases": [
    {
      "id": "mobile-checkout",
      "width": 390,
      "height": 650,
      "steps": [{"click": "#open-order"}],
      "target": "#confirm",
      "contrast": [".order-summary"],
      "max_tabs": 12
    }
  ]
}
```

Run `python3 scripts/ui_probe.py path/to/matrix.json --browser /path/to/chromium --out receipt.json --screenshots shots` from the skill directory. Outputs must be new. Set `entry` relative to the matrix; case steps are optional `{"click":"CSS selector"}` or `{"press":"Escape"}` actions for harmless fixture state setup. Then the runner presses Tab until the target receives focus or the cap is hit. The receipt includes viewport, Tab path, scroll width overflow, nine hit-test points, outline metrics and four edge samples (look for a fixed/sticky `rail` or `inViewport: false`), solid CSS background contrast evidence, blocked requests, and optional screenshots. These are observations, not an accessibility certification. A successful exit means the browser probes ran, not that all observations pass; compare your contract separately.

For comparator tasks, each case may instead provide its own `file` (relative to the matrix), a `selector` (normal direct focus by default), and optional numeric `font_px` for root text size. Set `focus` to `tab` or `direct` explicitly when it matters. `in_view` checks the whole border box against viewport and clipping ancestor client boxes; `uncovered` requires nine sample points to hit the target; `focus_visible` detects an explicit outline or a shadow change when focused. Inspect the separate four outline-edge observations for whether a rail covers that otherwise present indicator.
