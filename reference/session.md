---
layout: page
title: Session
permalink: /reference/session/
section: Reference
section_url: /reference/
description: Types, defaults, behavior, and applicable entry points.
parameter_group: session
---

Options in this group use the same names as Mini-A help. **Unset** means the entry point leaves the value unspecified; the description explains conditional behavior. Explicit CLI arguments override agent-file settings and mode defaults.

Start with the [related guide]({{ '/guides/console/' | relative_url }}) for a worked example.

{% include parameter-group.html group=page.parameter_group %}


## Configuration recipes

## 2. Core Parameters
{: #core-parameters }

Option definitions: [`goal`]({{ '/reference/session/#param-goal' | relative_url }}), [`verbose`]({{ '/reference/output-and-diagnostics/#param-verbose' | relative_url }}), [`useshell`]({{ '/reference/tools-and-permissions/#param-useshell' | relative_url }}), [`chatbotmode`]({{ '/reference/session/#param-chatbotmode' | relative_url }}), [`maxsteps`]({{ '/reference/models-and-execution/#param-maxsteps' | relative_url }}), [`rtm`]({{ '/reference/models-and-execution/#param-rtm' | relative_url }}), [`format`]({{ '/reference/output-and-diagnostics/#param-format' | relative_url }}), [`youare`]({{ '/reference/session/#param-youare' | relative_url }}), [`chatyouare`]({{ '/reference/session/#param-chatyouare' | relative_url }}), [`rules`]({{ '/reference/session/#param-rules' | relative_url }}), [`knowledge`]({{ '/reference/session/#param-knowledge' | relative_url }}), [`conversation`]({{ '/reference/session/#param-conversation' | relative_url }}), [`state`]({{ '/reference/session/#param-state' | relative_url }}), [`raw`]({{ '/reference/output-and-diagnostics/#param-raw' | relative_url }}), [`showthinking`]({{ '/reference/output-and-diagnostics/#param-showthinking' | relative_url }}), [`debug`]({{ '/reference/output-and-diagnostics/#param-debug' | relative_url }}), [`debugfile`]({{ '/reference/output-and-diagnostics/#param-debugfile' | relative_url }}), [`debugch`]({{ '/reference/output-and-diagnostics/#param-debugch' | relative_url }}), [`debuglcch`]({{ '/reference/output-and-diagnostics/#param-debuglcch' | relative_url }}), [`debugdecch`]({{ '/reference/output-and-diagnostics/#param-debugdecch' | relative_url }}), [`debugvisualch`]({{ '/reference/output-and-diagnostics/#param-debugvisualch' | relative_url }}), [`debugvalch`]({{ '/reference/output-and-diagnostics/#param-debugvalch' | relative_url }}), [`outfile`]({{ '/reference/output-and-diagnostics/#param-outfile' | relative_url }}), [`outfileall`]({{ '/reference/output-and-diagnostics/#param-outfileall' | relative_url }}), [`outputfile`]({{ '/reference/output-and-diagnostics/#param-outputfile' | relative_url }}), [`extracommands`]({{ '/reference/tools-and-permissions/#param-extracommands' | relative_url }}), [`extraskills`]({{ '/reference/tools-and-permissions/#param-extraskills' | relative_url }}), [`extrahooks`]({{ '/reference/tools-and-permissions/#param-extrahooks' | relative_url }}), [`plugins`]({{ '/reference/tools-and-permissions/#param-plugins' | relative_url }}), [`pluginsroot`]({{ '/reference/tools-and-permissions/#param-pluginsroot' | relative_url }}), [`pluginsroots`]({{ '/reference/tools-and-permissions/#param-pluginsroots' | relative_url }}), [`secpass`]({{ '/reference/models-and-execution/#param-secpass' | relative_url }}), [`auditch`]({{ '/reference/output-and-diagnostics/#param-auditch' | relative_url }}), [`toollog`]({{ '/reference/output-and-diagnostics/#param-toollog' | relative_url }}), [`metricsch`]({{ '/reference/output-and-diagnostics/#param-metricsch' | relative_url }}), [`goalprefix`]({{ '/reference/session/#param-goalprefix' | relative_url }}), [`homedir`]({{ '/reference/session/#param-homedir' | relative_url }}), [`compressgoal`]({{ '/reference/session/#param-compressgoal' | relative_url }}), [`compressgoaltokens`]({{ '/reference/session/#param-compressgoaltokens' | relative_url }}), [`compressgoalchars`]({{ '/reference/session/#param-compressgoalchars' | relative_url }}), [`nologtrunc`]({{ '/reference/output-and-diagnostics/#param-nologtrunc' | relative_url }}), [`promptprofile`]({{ '/reference/models-and-execution/#param-promptprofile' | relative_url }}), [`systempromptbudget`]({{ '/reference/models-and-execution/#param-systempromptbudget' | relative_url }}), [`sessionprewarm`]({{ '/reference/tools-and-permissions/#param-sessionprewarm' | relative_url }}), [`exec`]({{ '/reference/evaluation-and-launchers/#param-exec' | relative_url }}), [`useeditor`]({{ '/reference/session/#param-useeditor' | relative_url }}), [`editor`]({{ '/reference/session/#param-editor' | relative_url }}).

> [!NOTE]
> **Automatic `AGENTS.md` loading**: on startup, Mini-A walks up from the current directory looking for the nearest project-level `AGENTS.md` file. If found, its content is automatically appended to `rules` as a "Follow AGENTS.md instructions from `<path>`" entry. This is the coding-agent convention (similar to `CLAUDE.md`) and is unrelated to the protected `AGENTS.md` page inside a [Wiki Knowledge Base]({{ '/reference/memory-and-knowledge/#c-wiki-knowledge-base' | relative_url }}). Set `noagentsmd=true` to disable this automatic discovery and injection.



---

## 5. Context Management
{: #context-management }

Option definitions: [`adaptivecontext`]({{ '/reference/session/#param-adaptivecontext' | relative_url }}), [`maxcontextdiscovery`]({{ '/reference/session/#param-maxcontextdiscovery' | relative_url }}), [`maxcontext`]({{ '/reference/session/#param-maxcontext' | relative_url }}), [`maxcontent`]({{ '/reference/session/#param-maxcontent' | relative_url }}), [`contextguard`]({{ '/reference/session/#param-contextguard' | relative_url }}), [`contextguardbudget`]({{ '/reference/session/#param-contextguardbudget' | relative_url }}), [`toolresultmaxinline`]({{ '/reference/tools-and-permissions/#param-toolresultmaxinline' | relative_url }}), [`readresultmaxmatches`]({{ '/reference/tools-and-permissions/#param-readresultmaxmatches' | relative_url }}), [`historyvm`]({{ '/reference/session/#param-historyvm' | relative_url }}), [`historyvmmode`]({{ '/reference/session/#param-historyvmmode' | relative_url }}), [`historyvmshadow`]({{ '/reference/session/#param-historyvmshadow' | relative_url }}), [`contextvirtualization`]({{ '/reference/session/#param-contextvirtualization' | relative_url }}), [`contextvirtualizationshadow`]({{ '/reference/session/#param-contextvirtualizationshadow' | relative_url }}).

See [Advanced → History VM and Context Virtualization]({{ '/advanced/context/#history-vm-and-context-virtualization' | relative_url }}) for policies, retrieval tools, and S3 mirroring.



---

## 10a. Agent Files
{: #a-agent-files }

Load a preconfigured mini-a profile from a markdown file with YAML frontmatter.

```bash
mini-a agent=examples/my-agent.agent.md goal="..."
mini-a agent="---\nname: quick\ncapabilities:\n  - useutils\n---" goal="..."
mini-a --agent   # Print a starter template
```

Option definitions: [`agent`]({{ '/reference/session/#param-agent' | relative_url }}), [`agentfile`]({{ '/reference/session/#param-agentfile' | relative_url }}).

See the [Agent Files]({{ '/agents' | relative_url }}) page for the complete reference: all frontmatter keys, tool entry types, `mini-a:` overrides, relative file resolution, precedence rules, and a full annotated example.



---

## 10b. Conversation History
{: #b-conversation-history }

Option definitions: [`historykeep`]({{ '/reference/session/#param-historykeep' | relative_url }}), [`historykeepperiod`]({{ '/reference/session/#param-historykeepperiod' | relative_url }}), [`historykeepcount`]({{ '/reference/session/#param-historykeepcount' | relative_url }}).



---

## 12. Knowledge & Persona
{: #knowledge--persona }

Option definitions: [`knowledge`]({{ '/reference/session/#param-knowledge' | relative_url }}), [`youare`]({{ '/reference/session/#param-youare' | relative_url }}), [`chatyouare`]({{ '/reference/session/#param-chatyouare' | relative_url }}), [`rules`]({{ '/reference/session/#param-rules' | relative_url }}).
