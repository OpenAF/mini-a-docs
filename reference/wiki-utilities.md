---
layout: page
title: Wiki utilities
permalink: /reference/wiki-utilities/
section: Reference
section_url: /reference/
description: Standalone lifecycle and diagnostic jobs, including their own arguments.
---

Run these jobs from the Mini-A checkout or package directory, using `ojob utils/<name>.yaml`. The `wikihydrate`, `wikidream`, and `wikiquery` shortcuts resolve their jobs from the package. Each utility has its own defaults; do not substitute agent defaults for them.

Start with [the wiki guide]({{ '/guides/wiki/' | relative_url }}) or [maintenance guide]({{ '/advanced/wiki-maintenance/' | relative_url }}) for worked examples.

{% for utility in site.data.reference.utilities %}
## `{{ utility.name }}`

{{ utility.description | markdownify }}

| Argument | Required | Behavior |
|---|---|---|
{% for option in utility.options %}| `{{ option.name }}` | {% if option.mandatory %}Yes{% else %}No{% endif %} | {{ option.desc | replace: '|', '\|' | normalize_whitespace }} |
{% endfor %}

[Source and execution details](https://github.com/OpenAF/mini-a/blob/{{ site.data.reference.revision }}/{{ utility.source }}).
{% endfor %}
