---
layout: page
title: Mode presets
permalink: /reference/modes/
section: Reference
section_url: /reference/
description: Built-in bundles, their included presets, and effective overrides.
---

A preset supplies a group of options. Use `mode=shell,utils` to combine them: later presets override earlier ones, and explicit CLI options win. Custom modes in `~/.openaf-mini-a_modes.yaml` override built-in names. If a preset or included preset cannot be resolved, the list is not partially applied.

Start with the smallest preset that serves your task. `shellrw` and power-user presets enable broader capabilities than the basic first-run setup.

Some presets include `_mcpproxyfallback`, an internal 51,200-byte threshold used when adaptive sizing is off or model capacity is unknown. To override it, set [`mcpproxythreshold`]({{ '/reference/tools-and-permissions/#param-mcpproxythreshold' | relative_url }}). An explicit zero disables automatic proxy spills.

{% for entry in site.data.reference.modes %}
{% assign name = entry[0] %}{% assign mode = entry[1] %}
## `{{ name }}`

{{ mode.description }}

{% if mode.include %}Includes: `{{ mode.include | jsonify }}`. Included settings apply before this preset's own values.{% endif %}

```bash
mini-a mode={{ name }}
```

{% if mode.params %}Values supplied by this preset:

```json
{{ mode.params | jsonify }}
```
{% endif %}
{% endfor %}

Source: [the pinned preset definitions](https://github.com/OpenAF/mini-a/blob/{{ site.data.reference.revision }}/mini-a-modes.yaml).


## 16. Mode Presets
{: #mode-presets }

Combine presets with `mode=shell,utils` (also accepted by `OAF_MINI_A_MODE`). Names are case-insensitive; later presets override earlier values, including inherited values, and explicit CLI flags win. If any preset or include cannot be resolved, none of the list is applied.

| Preset | Parameters Enabled |
|--------|-------------------|
| `shell` | `useshell=true` |
| `shellrw` | `useshell=true useutils=true readwrite=true shellallowpipes=true shellbatch=true showexecs=true mini-a-docs=true shellguardask=high` (includes `shell`) |
| `utils` | `useutils=true mini-a-docs=true usetools=true` |
| `shellutils` | `useshell=true useutils=true mini-a-docs=true usetools=true` (includes `shell`) |
| `chatbot` | `chatbotmode=true usestream=true` |
| `internet` | `usetools=true mini-a-docs=true mcpproxy=true` with the time, web, weather, and net MCPs |
| `news` | Inherits `internet` with the time, web, and RSS MCPs (`mcpproxy=true`) |
| `poweruser` | Shell read-write, utils, skills, streaming, MCP proxying with programmatic calls and dynamic selection, history retention, `orchestration=auto`, decisions (`usedecide=true`), working memory (Markdown store), History VM and context virtualization, delegation, standard utils, and `shellguardask=high` |
| `web-poweruser` | Inherits `poweruser` for the web UI, adding visual outputs, attachments, streaming and the Advanced console |
| `wiki` | Read-only wiki Q&A: `usewiki=true wikiaccess=ro wikiretrievalv2=true usewikigraph=true usetools=true usestream=true`; no shell, writes or delegation. Used by `mini-a wikiquery=true` |
| `webini` | Tools, visual Markdown, attachments, proxying, streaming, History VM, context virtualization, delegation, standard utils, and `orchestration=auto` (context guard is now off) |
| `web` | Inherits `webini`, adding history and the web, weather, time, and net MCPs |
| `webfull` | Inherits `web`, adding extended history retention, complexity estimation, and the RSS, fin, oaf, and oafp MCPs; ASCII sketches are off (`useascii=false`) |

Presets can `include` other presets and then override values. User custom presets can be defined in `~/.openaf-mini-a_modes.yaml` (or `~/.openaf-mini-a/modes.yaml`). They are merged with built-ins from `mini-a-modes.yaml`, and user definitions take precedence.
