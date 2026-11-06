---
layout: page
title: Reference
permalink: /reference/
section: Reference
section_url: /reference/
description: Find an exact option, command, or format. Follow its guide when you want a worked example.
toc: false
---

<div class="doc-cards">
  <div class="doc-card"><h2><a href="{{ '/reference/commands/' | relative_url }}">Console commands</a></h2><p>Inspect settings, manage conversations, and operate wikis.</p></div>
  <div class="doc-card"><h2><a href="{{ '/reference/modes/' | relative_url }}">Mode presets</a></h2><p>See exactly which options each bundled preset enables.</p></div>
  <div class="doc-card"><h2><a href="{{ '/mcp-catalog/' | relative_url }}">MCP server catalog</a></h2><p>Built-in services, connection examples, and deployment.</p></div>
  <div class="doc-card"><h2><a href="{{ '/reference/wiki-utilities/' | relative_url }}">Wiki utilities</a></h2><p>Hydrate, query, consolidate, compact, and inspect.</p></div>
  <div class="doc-card"><h2><a href="{{ '/reference/environment/' | relative_url }}">Environment variables</a></h2><p>Model roles and startup configuration.</p></div>
  <div class="doc-card"><h2><a href="{{ '/reference/interfaces/' | relative_url }}">Formats and integration interfaces</a></h2><p>Profiles, skills, policies, contracts, jobs, Web, and workers.</p></div>
</div>

## All public options

These {{ site.data.reference.parameters | size }} entries are audited against the pinned main-branch session and launcher help. Utility-specific arguments have their own [reference]({{ '/reference/wiki-utilities/' | relative_url }}). **Available in** identifies the entry points that advertise an option; it does not imply that every option can be changed during a running session.

<div class="reference-controls">
  <label for="reference-filter">Find a parameter</label>
  <input id="reference-filter" type="search" placeholder="Try memorybudget, shell access, or worker" aria-describedby="reference-status">
  <p id="reference-status" role="status" aria-live="polite">Browse every group below. Filtering requires JavaScript.</p>
</div>
{% assign groups = site.data.reference.parameters | group_by: 'category' %}
{% for group in groups %}
{% assign group_slug = group.items.first.group %}
<section data-reference-group>
  <h2 id="{{ group_slug }}"><a href="{{ '/reference/' | append: group_slug | append: '/' | relative_url }}">{{ group.name }}</a></h2>
  <ul class="option-list">
  {% for option in group.items %}
    <li data-option="{{ option.name }}"><a href="{{ '/reference/' | append: option.group | append: '/#param-' | append: option.name | relative_url }}"><code>{{ option.name }}</code></a> <small>{{ option.type | escape }} · {{ option.subgroup | escape }}</small><p>{{ option.description | markdownify | strip_html | truncatewords: 30 }}</p></li>
  {% endfor %}
  </ul>
</section>
{% endfor %}
