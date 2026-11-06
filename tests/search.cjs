// Exercise actual search rendering: ranking, canonical links, escaping and failures.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const script = fs.readFileSync('assets/search.js', 'utf8');
const documents = [
  {title: 'Release notes: useplanning', content: 'useplanning feature history', url: '/whats-new/#planning', type: 'history'},
  {title: 'Plan a task', content: 'Enable useplanning for multiple steps.', url: '/advanced/planning/#plan', type: 'section'},
  {title: 'useplanning', content: 'Plan before executing a task.', url: '/reference/models-and-execution/#param-useplanning', type: 'parameter'},
  {title: 'Reference › useplanning', content: 'Plan before executing a task.', url: '/reference/models-and-execution/#param-useplanning', type: 'section'},
  {title: 'Literal <sample>', content: 'An <img src=x onerror=alert(1)> is text.', url: '/example/', type: 'section'}
];
async function run(query, failure = false) {
  const nodes = Object.fromEntries(['search-input', 'search-results', 'search-status'].map(id => [id, {value: '', innerHTML: '', textContent: '', addEventListener() {}}]));
  const context = {document: {querySelector: () => ({dataset: {indexUrl: '/search-data.json'}}), getElementById: id => nodes[id]},
    location: {href: 'https://docs.example/search/?q=' + encodeURIComponent(query), search: '?q=' + encodeURIComponent(query)},
    history: {replaceState() {}}, URL, URLSearchParams, Set,
    fetch: async () => { if (failure) throw new Error('offline'); return {ok: true, json: async () => documents}; }};
  vm.runInNewContext(script, context);
  await new Promise(resolve => setImmediate(resolve));
  return {html: nodes['search-results'].innerHTML, status: nodes['search-status'].textContent};
}
(async () => {
  const ranked = await run('useplanning');
  assert.equal((ranked.html.match(/href="([^"]+)"/) || [])[1], '/reference/models-and-execution/#param-useplanning');
  assert.equal((ranked.html.match(/href="\/reference\//g) || []).length, 1, 'duplicate canonical destination');
  assert.ok(ranked.html.indexOf('/advanced/planning/') < ranked.html.indexOf('/whats-new/'), 'release notes should rank below current guidance');
  assert.match((await run('no-such-parameter-937')).status, /No results/);
  assert.match((await run('')).status, /Search a task/);
  assert.match((await run('useplanning', true)).status, /Search is unavailable/);
  const escaped = await run('<sample>');
  assert.ok(escaped.html.includes('&lt;sample&gt;'));
  assert.ok(!escaped.html.includes('<img src=x'), 'result content must be escaped');
  assert.ok(!(await run('<script>')).html.includes('<script>'));
  console.log('PASS: exact-name ranking, canonical deduplication, release-history ranking, empty/no-results/offline states, escaped snippets');
})();
