// Opt-in browser test. Run with a locally installed Playwright and Chromium.
import assert from 'node:assert/strict';
import {createRequire} from 'node:module';
import {mkdir} from 'node:fs/promises';
import {resolve} from 'node:path';

const require = createRequire(import.meta.url);
const {chromium} = require(process.env.PLAYWRIGHT_MODULE || 'playwright');
const sample = new URL('../../skills/system-flow-explainer/assets/image-update-flow.html', import.meta.url).href;
const screenshots = process.env.EXPLAINER_SCREENSHOTS;
if (screenshots) await mkdir(screenshots, {recursive: true});

const browser = await chromium.launch({
  chromiumSandbox: true,
  ...(process.env.CHROMIUM_PATH ? {executablePath: process.env.CHROMIUM_PATH} : {})
});
try {
  for (const width of [320, 1024]) {
    const context = await browser.newContext({offline: true, viewport: {width, height: 900}});
    try {
      const network = [], pageErrors = [];
      context.on('request', request => {
        if (/^(?:https?|wss?):/i.test(request.url())) network.push(request.url());
      });
      await context.addInitScript(() => {
        window.explainerPolicyViolations = [];
        document.addEventListener('securitypolicyviolation', event => {
          window.explainerPolicyViolations.push(event.violatedDirective);
        });
      });
      const page = await context.newPage();
      page.on('pageerror', error => pageErrors.push(error.message));
      page.on('websocket', socket => network.push(socket.url()));
      await page.goto(sample, {waitUntil: 'load'});
      const focus = async (selector) => {
        const actual = await page.evaluate((q) => {
          const active = document.activeElement, style = getComputedStyle(active);
          return [active.matches(q), active.matches(':focus-visible'), style.outlineStyle,
            style.outlineWidth, style.outlineOffset, style.outlineColor];
        }, selector);
        assert.deepEqual(actual, [true, true, 'solid', '3px', '3px', 'rgb(168, 220, 255)'],
          `keyboard focus indicator on ${selector} at ${width}px`);
      };
      const state = async (step, draft, published) => {
        assert.equal(await page.locator('#progress').textContent(), `Step ${step + 1} of 4`);
        assert.equal(await page.locator('#draft-state').textContent(), draft);
        assert.equal(await page.locator('#public-state').textContent(), published);
        assert.equal(await page.locator('[aria-current="step"]').count(), 1);
        assert.equal(await page.locator('[aria-current="step"]').getAttribute('data-step'), String(step));
        assert.equal(await page.locator('#previous').isDisabled(), step === 0);
        assert.equal(await page.locator('#next').isDisabled(), step === 3);
      };
      const key = name => page.keyboard.press(name);
      const original = 'Original: Hill path', replacement = 'Replacement: Quiet coast';
      await state(0, original, original);
      assert.deepEqual(await page.evaluate(() => {
        const [draft, live] = document.querySelectorAll('figure');
        return [document.documentElement.scrollWidth === innerWidth,
          draft.getBoundingClientRect().top < live.getBoundingClientRect().top];
      }), [true, width === 320], 'no horizontal overflow / expected stacked layout');

      await key('Tab'); await focus('[data-step="0"]');
      await key('Tab'); await focus('[data-step="1"]');
      await key('Space'); await state(1, replacement, original);
      await key('Tab'); await focus('[data-step="2"]');
      await key('Tab'); await focus('[data-step="3"]');
      await key('Tab'); await focus('#previous');
      await key('Tab'); await focus('#next');
      await key('Enter'); await state(2, replacement, original); await focus('#next');
      await key('Enter'); await state(3, replacement, replacement); await focus('[data-step="3"]');
      if (screenshots) await page.screenshot({path: resolve(screenshots, `publish-${width}.png`), fullPage: true});
      await key('Tab'); await focus('#previous');
      await key('Enter'); await state(2, replacement, original); await focus('#previous');
      await key('Enter'); await state(1, replacement, original);
      await key('Enter'); await state(0, original, original); await focus('[data-step="0"]');
      await key('Tab'); await key('Tab'); await key('Tab');
      await key('Space'); await state(3, replacement, replacement);
      await key('Tab'); await focus('#previous');
      await key('Tab'); await focus('#restart');
      await key('Space'); await state(0, original, original); await focus('[data-step="0"]');
      assert.deepEqual(await page.evaluate(() => performance.getEntriesByType('resource').map(entry => entry.name)), []);
      assert.deepEqual(await page.evaluate(() => window.explainerPolicyViolations), []);
      assert.deepEqual(network, []);
      assert.deepEqual(pageErrors, []);
      console.log(`PASS Chromium ${browser.version()}, offline file at ${width}px: keyboard, focus, back/reset, layout, requests`);
    } finally {
      await context.close();
    }
  }
} finally {
  await browser.close();
}
