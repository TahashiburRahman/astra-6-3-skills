// Run with Node. Exercises the bundled page's script with a small DOM test double.
import assert from 'node:assert/strict';
import fs from 'node:fs';
import vm from 'node:vm';

const html = fs.readFileSync(new URL('../skills/system-flow-explainer/assets/image-update-flow.html', import.meta.url), 'utf8');
assert.equal((html.match(/<script>/g) || []).length, 1);
assert.doesNotMatch(html, /\b(?:src|href)\s*=\s*["'](?:https?:)?\/\//i);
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
const expectState = (step, draft, site) => {
  assert.equal(ids.progress.textContent, `Step ${step + 1} of 4`);
  assert.equal(ids['draft-state'].textContent, draft);
  assert.equal(ids['public-state'].textContent, site);
  assert.deepEqual(steps.map((el, i) => el.attributes.has('aria-current') ? i : null)
    .filter(i => i !== null), [step]);
  assert.ok(ids.announcement.textContent.includes(site));
};
const old = 'Original: Hill path', replacement = 'Replacement: Quiet coast';
steps[0].click(); expectState(0, old, old); assert.ok(ids.previous.disabled);
steps[1].click(); expectState(1, replacement, old);
ids.next.click(); expectState(2, replacement, old);
ids.next.click(); expectState(3, replacement, replacement);
assert.ok(ids.next.disabled); assert.equal(focused, steps[3]);
ids.previous.click(); expectState(2, replacement, old);
ids.restart.click(); expectState(0, old, old);
assert.equal(focused, steps[0]);
console.log('PASS offline explainer state, focus handlers, and external-resource check (DOM test double)');
