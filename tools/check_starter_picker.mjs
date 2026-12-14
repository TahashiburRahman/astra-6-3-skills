import assert from 'node:assert/strict';
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

// Execute the unmodified generated interaction script. This shim models the
// needed DOM methods, not native clipboard or OS protocol behavior.
const html = readFileSync(new URL('../docs/skill-picker.html', import.meta.url), 'utf8');
const inventory = html.split('id="inventory">')[1].split('</script>')[0];
const script = html.split('<script>')[1].split('</script>')[0];
class Element {
  value = ''; textContent = ''; hidden = false; options = []; handlers = new Map();
  add(option) { this.options.push(option); }
  replaceChildren(...options) { this.options = options; this.value = ''; }
  set selectedIndex(index) { this.value = this.options[index]?.value ?? ''; }
  addEventListener(event, listener) { this.handlers.set(event, listener); }
  dispatch(event) { this.handlers.get(event)(); }
  removeAttribute(name) { delete this[name]; }
}
const elements = new Map([['inventory', {textContent: inventory}]]);
const get = id => {
  if (!elements.has(id)) elements.set(id, new Element());
  return elements.get(id);
};
runInNewContext(script, {
  document: {getElementById: get},
  Option: class {constructor(label, value) { Object.assign(this, {label, value}); }},
});
const search = query => { get('query').value = query; get('query').dispatch('input'); };
const pick = id => { get('skill').value = id; get('skill').dispatch('change'); };
const prompt = get('prompt');
assert.equal(get('skill').value, 'xlsx-surgical-cell-patch');
assert.match(prompt.value, /xlsx-surgical-cell-patch/);
prompt.value = 'My custom draft';
prompt.dispatch('input');
search('excel');
assert.equal(get('skill').value, 'xlsx-surgical-cell-patch');
assert.equal(prompt.value, 'My custom draft');
assert.ok(get('open').href.endsWith('My%20custom%20draft'));

for (const [query, want] of [
  ['block out godot level', 'godot-map-graybox'],
  ['plan a marketing campaign', 'campaign-evidence-brief'],
  ['repurpose approved video', 'creator-repurpose-kit'],
  ['kpi report', 'local-kpi-report-builder'],
  ['excel', 'xlsx-surgical-cell-patch'],
  ['replace text in PowerPoint', 'pptx-literal-text-patch'],
  ['merge PDF pages', 'pdf-local-page-toolkit'],
  ['hidden sheet metadata before sharing', 'office-pdf-share-preflight'],
  ['debug npm build', 'offline-ci-log-triage'],
  ['check CSV before import', 'data-shape-preflight'],
  ["My button doesn't work on my phone", 'design-regression-contract'],
  ['I want to improve my mobile layout', 'design-regression-contract'],
  ['update excel cells', 'xlsx-surgical-cell-patch'],
  ['make qr code', 'offline-qr-asset-forge'],
  ['bangla QR', 'offline-qr-asset-forge'],
  ['বাংলায় কিউআর কোড', 'offline-qr-asset-forge'],
  ['মোবাইলে বাটন কাজ করে না', 'design-regression-contract'],
]) {
  search(query);
  assert.equal(get('skill').options[0]?.value, want, query);
}
search('some-impossible-zzzxxy');
assert.equal(get('result').hidden, true);
search('excel');
assert.equal(prompt.value, 'My custom draft');
search('make qr code');
assert.equal(get('local-setup').hidden, false);
assert.match(prompt.value, /^Use the installed \$offline-qr-asset-forge\./);
assert.ok(get('source').href.endsWith('/skills/offline-qr-asset-forge/SKILL.md'));
search('');
pick('design-regression-contract');
assert.equal(get('local-setup').hidden, false);
