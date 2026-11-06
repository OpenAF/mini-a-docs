---
layout: page
title: Console commands
permalink: /reference/commands/
section: Reference
section_url: /reference/
description: Built-in commands and startup template helpers.
---

Slash commands run inside the interactive console and the Advanced Web command interface. Use `mini-a exec="/command ..."` for supported direct command dispatch. The list below comes from the shared session dispatcher; command-specific prerequisites still apply.

{% for command in site.data.reference.commands %}
### `{{ command.syntax }}`

{{ command.description }}
{% endfor %}

## Aliases and command-specific help

`/quit` is an alias for `/exit`; `/editor` is an alias for `/edit`.
`/context llm` (also `/context analyze`) requests a model analysis; `/context vm` shows History VM diagnostics.
The `/wiki`, `/graph`, `/skills`, `/subtask` and `/dream` families have subcommands. Use `/help` and the topic guides for their prerequisites and examples.

## Startup helpers

| Command | Purpose |
|---|---|
| `mini-a -h` / `mini-a --help` | Print grouped help |
| `mini-a --cheatsheet` | Print a compact reference |
| `mini-a --agent` | Print a Markdown agent template |
| `mini-a --command` | Print a slash-command template |
| `mini-a --skill` | Print a Markdown skill template |
| `mini-a --skills` | Print a self-contained YAML skill template |
| `mini-a --skill=virtual` | Print a wiki-backed skill template |
| `mini-a --hook` | Print a hook template |
| `mini-a --wiki-hydrate` / `wikihydrate=true` | Launch wiki hydration |
| `mini-a --wiki-dream` / `wikidream=true` | Launch wiki consolidation |
| `mini-a --wiki-query` / `wikiquery=true` | Launch read-only wiki querying |

Templates are printed, not installed. See [commands, skills, and hooks]({{ '/guides/skills/' | relative_url }}) for locations and precedence. `/reset` restores parameters; `/clear` clears conversation and metrics. Verify destructive wiki operations before running them.


## 15. Console Commands Reference
{: #console-commands-reference }

| Command | Description |
|---------|-------------|
| `/help [custom]` | Show available commands; `custom` lists discovered commands, skills and hooks |
| `/model` | Show current model info |
| `/models` | Show all configured model slots (main, LC, validation, decision, visual) with provider and source |
| `/decide [interactive\|help\|<JSON/SLON>]` | Ask the decision model directly with typed boolean/choice/score questions. See [Advanced]({{ '/advanced#direct-decisions-with-decide' | relative_url }}) |
| `/delegate [fork\|clean\|auto\|--] <goal>` | Delegate a sub-goal with the session or an explicit inheritance policy (requires `usedelegation=true`) |
| `/compact [n]` | Compact older history while keeping up to latest `n` exchanges (default 6) |
| `/summarize [n]` | Summarize older history while keeping up to latest `n` exchanges (default 6) |
| `/context [llm|analyze|vm]` | Show estimated or model-analyzed context token breakdown, or History VM diagnostics with `vm` |
| `/show [prefix]` | Display parameters, optionally filtered by prefix |
| `/set <key> <value>` | Update a Mini-A parameter (use `"""` for multi-line values) |
| `/toggle <key>` | Toggle a boolean parameter |
| `/unset <key>` | Clear a parameter |
| `/reset` | Restore default parameters |
| `/restore` | Restore a saved conversation, like `resume=true` |
| `/last [md]` | Reprint the previous final answer (raw markdown with `md`) |
| `/save <path>` | Save the previous final answer to a file |
| `/stats [mode] [out=file.json]` | Show session metrics (`summary`/`detailed`/`tools`/`memory`/`wiki`) and optionally export JSON |
| `/history [n]` | Show the latest user goals from conversation history |
| `/skills [prefix]` | List discovered skills; with `useskillswiki=true`, also `search`, `recommend`, `open`, `read`, `related`, `compose`, `context` |
| `/exit` | Exit mini-a |
| `/clear` | Reset the ongoing conversation and accumulated metrics |
| `/cls` | Clear screen |

While delegated agents stream concurrently, press **Tab** / **Shift-Tab** to switch between the main and child streams; **Esc** still stops the run. ANSI terminals show each stream on its own screen with its own viewport.
