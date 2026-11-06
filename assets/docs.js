(function () {
  'use strict';
  var content = document.querySelector('.post-content');
  var toc = document.getElementById('page-toc-links');
  if (content && toc && !toc.children.length) {
    var headings = Array.from(content.querySelectorAll('h2[id]'));
    if (headings.length) {
      var list = document.createElement('ul');
      headings.forEach(function (heading) {
        var li = document.createElement('li');
        var a = document.createElement('a');
        a.href = '#' + heading.id;
        a.textContent = heading.textContent;
        li.appendChild(a);
        list.appendChild(li);
      });
      toc.appendChild(list);
    } else { toc.parentElement.hidden = true; }
  }
  var menu = document.querySelector('.section-menu');
  if (menu && window.matchMedia('(max-width: 760px)').matches) menu.open = false;
  function revealHash() {
    var id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch (_) { return; }
    var target = document.getElementById(id);
    if (!target) return;
    var parent = target.parentElement;
    while (parent) { if (parent.tagName === 'DETAILS') parent.open = true; parent = parent.parentElement; }
  }
  revealHash();
  window.addEventListener('hashchange', revealHash);
  document.addEventListener('keydown', function (event) {
    var target = event.target;
    if (event.key === '/' && !event.metaKey && !event.ctrlKey && !event.altKey &&
        !target.isContentEditable && !/INPUT|TEXTAREA|SELECT/.test(target.tagName)) {
      var input = document.getElementById('search-input');
      if (input) { event.preventDefault(); input.focus(); }
      else { var link = document.querySelector('.search-link'); if (link) { event.preventDefault(); location.href = link.href; } }
    }
  });
  var filter = document.getElementById('reference-filter');
  if (filter) {
    var entries = Array.from(document.querySelectorAll('[data-option]'));
    var count = document.getElementById('reference-status');
    function applyFilter() {
      var terms = filter.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
      var visible = 0;
      entries.forEach(function (entry) {
        var haystack = entry.textContent.toLowerCase();
        entry.hidden = !terms.every(function (term) { return haystack.indexOf(term) !== -1; });
        if (!entry.hidden) visible++;
      });
      document.querySelectorAll('[data-reference-group]').forEach(function (group) {
        group.hidden = !Array.from(group.querySelectorAll('[data-option]')).some(function (e) { return !e.hidden; });
      });
      count.textContent = visible + ' option' + (visible === 1 ? '' : 's') + (visible ? '' : '. Try a shorter name or another term.');
    }
    filter.addEventListener('input', applyFilter);
    filter.value = new URLSearchParams(location.search).get('q') || '';
    applyFilter();
  }
})();
