---
layout: page
title: Environment variables
permalink: /reference/environment/
section: Reference
section_url: /reference/
description: Configure the process before starting a console, Web server, or job.
---

Environment variables are inherited by the process you start. Set them in the terminal or service environment that launches mini-a. An exported variable in a different terminal does not change a running server.

{% for entry in site.data.environment %}
## `{{ entry.name }}`

{{ entry.description }}
{% endfor %}

For connection examples, see [models]({{ '/guides/models/' | relative_url }}). Use the [parameter reference]({{ '/reference/' | relative_url }}) for explicit overrides and per-entry-point defaults. Provider-specific credentials and AWS environment variables belong to the provider adapter, not a separate Mini-a credential format.


## 14. Docker Environment Variables
{: #docker-environment-variables }

| Variable | Maps to |
|----------|---------|
| `OAF_MODEL` | `model` |
| `OAF_LC_MODEL` | `modellc` |
| `OAF_VAL_MODEL` | `modelval` — dedicated validation model for deep research scoring |
| `OAF_MINI_A_NOJSONPROMPT` | Force text prompt mode for main model; Gemini main models auto-enable this behavior when unset |
| `OAF_MINI_A_LCNOJSONPROMPT` | Force text prompt mode for low-cost model; Gemini low-cost models auto-enable this behavior when unset |
| `OAF_MINI_A_WIKI_RETRIEVAL_V2` | Default for `wikiretrievalv2` (an explicit argument wins) |
| `OAF_MINI_A_WIKI_RETRIEVAL_CONFIG` | Default for `wikiretrievalconfig` (an explicit argument wins) |
| `OAF_MINI_A_CON_HIST_SIZE` | Maximum console history size (defaults to JLine's default) |
| `OAF_MINI_A_LIBS` | Comma-separated library paths to load automatically at startup |
| `OAF_FLAGS` | OpenAF runtime flags as a SLON/JSON map. Notable: `(MCPSERVER: (answerInTOON: true))` makes built-in MCP servers (STDIO and HTTP) return tool results in TOON instead of JSON — see [MCP Catalog deployment]({{ '/mcp-catalog' | relative_url }}#deploying-mcp-servers-in-docker--kubernetes); `(MD_DARKMODE: 'auto')` controls markdown dark mode |
| `MINI_A_GOAL` | `goal` |
| `MINI_A_PORT` | `onport` |
| `OAF_MODEL` / `OAF_LC_MODEL` `key` field | Provider API credential (recommended) |
| `GITHUB_TOKEN` | GitHub Models token (optional when `key` is provided in model config) |
