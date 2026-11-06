---
layout: page
title: Output and diagnostics
permalink: /reference/output-and-diagnostics/
section: Reference
section_url: /reference/
description: Types, defaults, behavior, and applicable entry points.
parameter_group: output-and-diagnostics
---

Options in this group use the same names as Mini-A help. **Unset** means the entry point leaves the value unspecified; the description explains conditional behavior. Explicit CLI arguments override agent-file settings and mode defaults.

Start with the [related guide]({{ '/guides/output/' | relative_url }}) for a worked example.

{% include parameter-group.html group=page.parameter_group %}


## Configuration recipes

## 9. Visual & Output
{: #visual--output }

Option definitions: [`useascii`]({{ '/reference/output-and-diagnostics/#param-useascii' | relative_url }}), [`usesvg`]({{ '/reference/output-and-diagnostics/#param-usesvg' | relative_url }}), [`usemaps`]({{ '/reference/output-and-diagnostics/#param-usemaps' | relative_url }}), [`useasciiviz`]({{ '/reference/output-and-diagnostics/#param-useasciiviz' | relative_url }}), [`usemath`]({{ '/reference/output-and-diagnostics/#param-usemath' | relative_url }}), [`usediagrams`]({{ '/reference/output-and-diagnostics/#param-usediagrams' | relative_url }}), [`usemermaid`]({{ '/reference/output-and-diagnostics/#param-usemermaid' | relative_url }}), [`usecharts`]({{ '/reference/output-and-diagnostics/#param-usecharts' | relative_url }}), [`usevectors`]({{ '/reference/output-and-diagnostics/#param-usevectors' | relative_url }}), [`browsercontext`]({{ '/reference/delegation-and-servers/#param-browsercontext' | relative_url }}), [`usestream`]({{ '/reference/output-and-diagnostics/#param-usestream' | relative_url }}), [`showexecs`]({{ '/reference/output-and-diagnostics/#param-showexecs' | relative_url }}), [`showseparator`]({{ '/reference/session/#param-showseparator' | relative_url }}), [`format`]({{ '/reference/output-and-diagnostics/#param-format' | relative_url }}).



---

## Channels
{: #channels }

mini-a uses **OpenAF channels** as the pluggable storage backend for audit logs, tool logs, and debug traffic. The channel-accepting parameters (`auditch`, `toollog`, `debugch`, `debuglcch`, `debugvalch`, `debugdecch`, `debugvisualch`, `metricsch`) each accept a SLON definition that specifies the backend, channel name, and options.

See the **[Channels]({{ '/channels' | relative_url }})** reference for the complete definition format, every supported backend (file, MVS, Redis, S3, and more), and ready-to-use query examples.
