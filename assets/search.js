(function () {
  'use strict';
  var page = document.querySelector('.search-page');
  var input = document.getElementById('search-input');
  var results = document.getElementById('search-results');
  var status = document.getElementById('search-status');
  if (!page || !input || !results || !status) return;
  var documents = [], ready = false, failed = false;
  function escapeHtml(value) {
    return String(value).replace(/[&<>"']/g, function (c) { return {'&':'&amp;', '<':'&lt;', '>':'&gt;', '"':'&quot;', "'":'&#39;'}[c]; });
  }
  function highlight(value, terms) {
    var pattern = new RegExp('(' + terms.map(function (t) { return t.replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'ig');
    return value.split(pattern).map(function (part, i) { return i % 2 ? '<mark>' + escapeHtml(part) + '</mark>' : escapeHtml(part); }).join('');
  }
  function snippet(doc, terms) {
    var text = doc.content || '', lower = text.toLowerCase();
    var offsets = terms.map(function (term) { return lower.indexOf(term); }).filter(function (i) { return i >= 0; });
    var start = Math.max(0, (offsets.length ? Math.min.apply(Math, offsets) : 0) - 50);
    var end = Math.min(text.length, start + 220);
    return (start ? '…' : '') + highlight(text.slice(start, end), terms) + (end < text.length ? '…' : '');
  }
  function render() {
    var query = input.value.trim();
    var url = new URL(location.href);
    if (query) url.searchParams.set('q', query); else url.searchParams.delete('q');
    history.replaceState({}, '', url);
    results.innerHTML = '';
    if (failed) { status.textContent = 'Search is unavailable. Browse Guides or Reference using the navigation.'; return; }
    if (!query) { status.textContent = 'Search a task, concept, command, or exact parameter name.'; return; }
    if (!ready) { status.textContent = 'Loading search index…'; return; }
    var normalized = query.toLowerCase();
    var terms = normalized.split(/\s+/).filter(Boolean);
    var matches = documents.map(function (doc) {
      var title = doc.title.toLowerCase(), content = doc.content.toLowerCase();
      if (!terms.every(function (t) { return title.indexOf(t) >= 0 || content.indexOf(t) >= 0; })) return null;
      var score = title === normalized ? 1000 : (title.indexOf(normalized) >= 0 ? 100 : 0);
      score += terms.reduce(function (n, t) { return n + (title.indexOf(t) >= 0 ? 20 : 1); }, 0);
      if (doc.type === 'parameter') score += 8;
      if (doc.type === 'section') score += 4;
      if (doc.type === 'history') score -= 2000;
      return {doc: doc, score: score};
    }).filter(Boolean).sort(function (a, b) { return b.score - a.score || a.doc.title.localeCompare(b.doc.title); });
    // One result per destination keeps a parameter and its rendered section from duplicating each other.
    var seen = new Set();
    matches = matches.filter(function (m) { if (seen.has(m.doc.url)) return false; seen.add(m.doc.url); return true; });
    if (!matches.length) { status.textContent = 'No results for “' + query + '”. Try a shorter term.'; return; }
    status.textContent = matches.length + ' results for “' + query + '”' + (matches.length > 60 ? ' · showing the first 60' : '');
    results.innerHTML = matches.slice(0, 60).map(function (m) {
      var d = m.doc;
      return '<article class="search-result"><span class="result-type">' + escapeHtml(d.type === 'history' ? 'Release history' : d.category || 'Documentation') + '</span><h2><a href="' + escapeHtml(d.url) + '">' + highlight(d.title, terms) + '</a></h2><p>' + snippet(d, terms) + '</p></article>';
    }).join('');
  }
  input.value = new URLSearchParams(location.search).get('q') || '';
  input.addEventListener('input', render);
  render();
  fetch(page.dataset.indexUrl).then(function (r) { if (!r.ok) throw new Error('index'); return r.json(); })
    .then(function (data) { documents = data; ready = true; render(); })
    .catch(function () { failed = true; render(); });
})();
