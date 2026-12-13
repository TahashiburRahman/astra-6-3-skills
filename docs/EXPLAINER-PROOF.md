# Offline explainer verification

The [sample](../skills/system-flow-explainer/assets/image-update-flow.html) is a self-contained HTML file. It illustrates a fictional editor; it does not upload, store, or publish anything. Back and Start over rewind the simulation, not a real publication.

## What ran

```sh
node tools/check_offline_explainer.mjs
node --check benchmarks/browser/offline-explainer.mjs
```

The dependency-free Node check passed. Its DOM test double checked draft and public captions and SVG states, direct step selection, Next, Back, Start over, boundary buttons, current-step and status updates, and programmatic focus moves. Static checks confirmed native button markup, the focus style declaration, and no external-resource references or network APIs in the sample. The page also declares a restrictive Content Security Policy: inline script and style are allowed, but external resources and connections are not.

**Real-browser pass:** Playwright drove headless Chromium 158.0.8127.0 on Linux with the Chromium sandbox enabled. Both 320 px and 1024 px browser contexts loaded the local HTML file while offline. Real Tab, Space, and Enter input traversed the steps, restored the public state with Back, and reset the simulation. Focus landed on the intended controls and the computed visible outline was 3 px. The page did not overflow horizontally; it stacked the draft and public cards at 320 px and displayed them side by side at 1024 px. The run observed zero secondary resource entries, HTTP(S)/WebSocket requests, CSP violations, or page script errors.

The **Publish** focus ring is also visible in the captured [320 px screenshot](../benchmarks/browser/publish-320.png) and [1024 px screenshot](../benchmarks/browser/publish-1024.png). These are desktop-browser viewport tests, not physical mobile, cross-browser, or screen-reader tests.

## Reproduce in a browser

Open the sample directly from disk in a desktop browser; no local server is needed. Set DevTools Network to **Offline**, then reload. Test at a viewport width of about **320 px** and again at **1024 px**.

1. Tab to **1. Choose**. Verify the outline is visible and both pictures start as **Original: Hill path**.
2. Tab to **2. Edit draft** and press Space. The draft changes to **Replacement: Quiet coast**; the public picture does not.
3. Tab through **3. Preview**, **4. Publish**, and **Back** to **Next**. Press Enter twice. The first press previews without changing the public picture; the second publishes the replacement and moves focus to **4. Publish**.
4. Tab to **Back** and press Enter three times. The first press restores the original public picture; the last returns to **1. Choose** and moves focus there. Test a direct jump to **4. Publish**, then use **Start over**. Both pictures must be original again and focus must be on **1. Choose**.
5. Verify no horizontal overflow or missing outline, and no secondary network requests or policy errors. The initial local document itself is expected. On the narrow layout the two pictures stack.

The optional [Playwright runner](../benchmarks/browser/offline-explainer.mjs) automates the Chromium checks above with offline contexts and actual Tab/Space/Enter input. It needs an existing Playwright install and a launchable Chromium with sandbox support. Run it from the repository, or point it to an external install using the absolute Playwright package path. Optionally set `CHROMIUM_PATH` for a custom browser executable and `EXPLAINER_SCREENSHOTS` for screenshots:

```sh
PLAYWRIGHT_MODULE=/path/to/node_modules/playwright \
EXPLAINER_SCREENSHOTS=/tmp/explainer-screens \
node benchmarks/browser/offline-explainer.mjs
```

Screen-reader speech still needs a separate manual check even if the browser runner passes.
