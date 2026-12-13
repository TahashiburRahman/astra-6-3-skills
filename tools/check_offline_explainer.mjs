// Run with Node. Exercises the bundled page's script with a small DOM test double.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const html = fs.readFileSync(new URL('../skills/system-flow-explainer/assets/image-update-flow.html', import.meta.url), 'utf8');
assert.equal((html.match(/<script>/g) || []).length, 1);
assert.match(html, /http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'"/);
assert.doesNotMatch(html, /\b(?:src|srcset|href|action|poster)\s*=|@import\b|\burl\s*\(/i);
assert.equal((html.match(/<button type="button"/g) || []).length, 7);
assert.match(html, /button:focus-visible[^{}]*\{outline:3px solid var\(--sky\);outline-offset:3px\}/);
assert.match(html, /id="announcement" role="status" aria-live="polite"/);
assert.doesNotMatch(html, /\b(?:fetch|XMLHttpRequest|WebSocket|EventSource)\b/);
class Element {
  attributes = new Map();
  handlers = new Map();
  textContent = '';
  dataset = {};
  disabled = false;
  addEventListener(k, f) { this.handlers.set(k, f); }
  setAttribute(k, v) { this.attributes.set(k, v); }
  removeAttribute(k) { this.attributes.delete(k); }
  focus() { focused = this; }
  click() { if (!this.disabled) this.handlers.get('click')?.(); }
}
let focused;
const ids = Object.fromEntries(
  [...html.matchAll(/id="([a-z-]+)"/g)].map(([, n]) => [n, new Element()])
);
const steps = [...html.matchAll(/data-step="(\d)"/g)].map(([, step]) => {
  const el = new Element(); el.dataset.step = step; return el;
});
const figures = Array.from({length: 2}, () => {
  const shapes = {'.sky': new Element(), '.sun': new Element(), '.ridge': new Element()};
  return {querySelector: (k) => shapes[k]};
});
const document = {getElementById: (k) => ids[k], querySelectorAll: (q) =>
  q === '[data-step]' ? steps : figures};
vm.runInNewContext(html.match(/<script>([\s\S]*?)<\/script>/)[1], {document}, {timeout: 1000});
const old = 'Original: Hill path', replacement = 'Replacement: Quiet coast';
const expectState = (step, draft, site) => {
  assert.equal(ids.progress.textContent, `Step ${step + 1} of 4`);
  assert.equal(ids['draft-state'].textContent, draft);
  assert.equal(ids['public-state'].textContent, site);
  assert.deepEqual(steps.map((el, i) => el.attributes.has('aria-current') ? i : null)
    .filter(i => i !== null), [step]);
  assert.ok(ids.announcement.textContent.includes(`Draft: ${draft}. Public page: ${site}.`));
  assert.equal(ids.previous.disabled, step === 0);
  assert.equal(ids.next.disabled, step === 3);
  for (const [i, caption] of [draft, site].entries()) {
    assert.equal(figures[i].querySelector('.sky').attributes.get('fill'),
      caption === old ? '#b1d9d0' : '#b9d9fb');
  }
};
steps[0].click(); expectState(0, old, old);
ids.previous.click(); expectState(0, old, old);
steps[1].click(); expectState(1, replacement, old);
ids.next.click(); expectState(2, replacement, old);
ids.next.click(); expectState(3, replacement, replacement);
assert.equal(focused, steps[3]);
ids.next.click(); expectState(3, replacement, replacement);
ids.previous.click(); expectState(2, replacement, old);
ids.previous.click(); expectState(1, replacement, old);
ids.previous.click(); expectState(0, old, old);
assert.equal(focused, steps[0]);
steps[3].click(); expectState(3, replacement, replacement);
ids.restart.click(); expectState(0, old, old);
assert.equal(focused, steps[0]);
console.log('PASS offline explainer transitions, SVG/caption states, focus handlers, and static offline checks (DOM test double, not a browser)');
