#!/usr/bin/env python3
"""Validate rendered documentation, coverage, and public link compatibility."""
import argparse
import json
import re
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class Page(HTMLParser):
    def __init__(self, text):
        super().__init__()
        self.ids, self.links, self.images, self.headings = [], [], [], []
        self.div_depth, self.unbalanced = 0, False
        self.feed(text)

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if a.get('id'):
            self.ids.append(a['id'])
        if tag == 'a' and a.get('href'):
            self.links.append(a['href'])
        if tag == 'script' and a.get('src'):
            self.links.append(a['src'])
        if tag == 'link' and a.get('href'):
            self.links.append(a['href'])
        if tag == 'div':
            self.div_depth += 1
        if tag == 'img':
            self.images.append(a)
        if re.match(r'h[1-6]$', tag) and a.get('id'):
            self.headings.append(a['id'])

    def handle_endtag(self, tag):
        if tag == 'div':
            self.div_depth -= 1
            if self.div_depth < 0:
                self.unbalanced = True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('site', type=Path)
    parser.add_argument('--baseurl', default='')
    args = parser.parse_args()
    site = args.site.resolve()
    prefix = args.baseurl.rstrip('/')
    errors = []
    pages = {p.resolve(): Page(p.read_text()) for p in site.rglob('*.html')}

    def destination(url, origin=None):
        u = urlsplit(url)
        if u.scheme or u.netloc:
            return None, None
        path = unquote(u.path)
        if prefix and path.startswith(prefix + '/'):
            path = path[len(prefix):]
        elif prefix and path.startswith('/'):
            errors.append(f'URL omits baseurl {prefix}: {url}')
        target = site / path.lstrip('/') if path.startswith('/') else (origin.parent / path if path else origin)
        if target is None:
            return None, None
        if target.is_dir() or (not target.suffix and path):
            target /= 'index.html'
        return target.resolve(), unquote(u.fragment)

    def check(url, origin):
        target, anchor = destination(url, origin)
        if target is None:
            return
        if not target.exists():
            errors.append(f'{origin.relative_to(site)}: missing {url}')
        elif anchor and target in pages and anchor not in pages[target].ids:
            errors.append(f'{origin.relative_to(site)}: missing fragment {url}')

    for path, page in pages.items():
        if page.div_depth or page.unbalanced:
            errors.append(f'{path.relative_to(site)}: unbalanced layout containers')
        duplicate = [i for i, n in Counter(page.ids).items() if n > 1]
        if duplicate:
            errors.append(f'{path.relative_to(site)}: duplicate IDs {duplicate}')
        for url in page.links:
            check(url, path)
        for img in page.images:
            if not img.get('alt'):
                errors.append(f'{path.relative_to(site)}: image lacks alt text: {img.get("src")}')
            if img.get('src'):
                check(img['src'], path)
    registry = json.loads((ROOT / '_data/reference.json').read_text())
    names = set()
    for row in registry['parameters']:
        name = row['name']
        if name in names:
            errors.append('Duplicate option: ' + name)
        names.add(name)
        for field in ['type', 'default', 'description', 'applies_to', 'source', 'line', 'group']:
            if not row.get(field):
                errors.append(f'{name}: missing {field}')
        if len(row['description']) < 20:
            errors.append(f'{name}: description is not substantive')
        check(prefix + '/reference/' + row['group'] + '/#param-' + name, site / 'index.html')
    if names & set(registry['excluded']):
        errors.append('An internal/inactive parameter is advertised')
    for feature in json.loads((ROOT / '_data/features.json').read_text()):
        check(prefix + feature['url'], site / 'index.html')
        if not feature.get('sources'):
            errors.append('Feature lacks source evidence: ' + feature['name'])
    for old, rows in json.loads((ROOT / '_data/legacy-links.json').read_text()).items():
        for row in rows:
            check(prefix + '/' + old + '/#' + row['id'], site / 'index.html')
            check(prefix + row['url'], site / 'index.html')
    baseline = ROOT / 'tests/legacy-anchors.json'
    if baseline.exists():
        for url, anchors in json.loads(baseline.read_text()).items():
            for anchor in anchors:
                check(prefix + url + '#' + anchor, site / 'index.html')
    search = json.loads((site / 'search-data.json').read_text())
    indexed = {d['title'] for d in search if d.get('type') == 'parameter'}
    if indexed != names:
        errors.append('Search parameter inventory differs from reference')
    if not any(d.get('type') == 'section' for d in search):
        errors.append('Search contains no section-level entries')
    for doc in search:
        check(doc['url'], site / 'index.html')
    catalog = (site / 'mcp-catalog/index.html').read_text()
    for server in registry['mcps']:
        if Path(server).stem not in catalog:
            errors.append('MCP missing from catalog: ' + server)
    for secret_file in ['.mini-a', 'scripts/sync-reference.py', 'tests/legacy-anchors.json']:
        if (site / secret_file).exists():
            errors.append('Build includes private or maintenance file: ' + secret_file)
    if errors:
        for error in sorted(set(errors)):
            print('FAIL:', error)
        raise SystemExit(1)
    print(f'PASS: {len(pages)} HTML pages, {len(names)} options, {len(search)} search entries; '
          'links, assets, legacy anchors, categories and MCP coverage')


if __name__ == '__main__':
    main()
