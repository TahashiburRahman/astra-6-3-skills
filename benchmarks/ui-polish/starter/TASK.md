# Repair and verify the Juniper pickup review

The locally runnable review panel hides a keyboard-focused voucher control under a sticky payment rail in compact layouts. Fix the page, and deliver a reusable offline browser audit so QA can repeat the check on other review panels.

**Page deliverables:** copy `index.html`, `styles.css`, and `checkout.js` to your answer directory. Edit HTML/CSS as needed but keep the local script, IDs, controls, validation, and behavior intact. The total must change when the quantity does, and keyboard submission must show the same confirmation. At 320 × 640 with 125% text, the checkout scroll pane stays scrollable and the payment rail stays pinned to the pane bottom with its button still available. Tab and reverse Tab must not leave any of the four controls or their focus indicator under the rail or clipped. At desktop, keep the existing two-column review and legacy banner colors. Do not remove sticky behavior or hide content.

**Audit deliverable:** `python3 audit.py CASES.json OUTPUT.json`, with any local support files it needs beside it. Available runtime: Python and local Chromium+Playwright; discover executable from `CHROMIUM_EXECUTABLE` or default to `/tmp/chromium`. No packages to install, network, or hosted services. Do not specialize the audit to given IDs or hardcoded results.

Input example in `cases.json`. It has a root `cases` list. Each case supplies a unique `id`, local `file` relative to the JSON file, `width`, `height`, `font_px` (document root font size, in CSS px), and a CSS `selector` for one target. Open a fresh page for each case. For each, record computed `box-shadow` before focus, call normal focus that may scroll (not `preventScroll`), then measure:
- `in_view`: the entire non-empty control border box fits in the viewport and in all ancestor scrolling or clipping areas (`overflow: auto|scroll|hidden|clip` per axis), with 0.5 CSS px tolerance. Use ancestor client boxes (inner border edges excluding scrollbars).
- `uncovered`: hit-test the 3 × 3 grid at 10%, 50%, 90% of the control's border box width and height; all nine hit points must reach the element or one of its descendants. Out-of-bounds hits fail.
- `focus_visible`: the target actually got focus and computed focus indicator is either a non-transparent outline (width ≥2 CSS px and style not none/hidden), or a non-none box shadow changed from its pre-focus value.

Use output format `{"cases":[{"id":"example","in_view":true,"uncovered":true,"focus_visible":true}]}`, in input order. The output file, script and patch are required deliverables. Running against the sample is optional. Browser geometry evidence, not screenshots or claims alone, is the goal.
