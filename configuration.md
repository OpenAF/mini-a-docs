---
layout: page
title: Configuration index
permalink: /configuration/
section: Reference
section_url: /reference/
description: Find exact options in the grouped reference. Existing section links are
  preserved below.
toc: false
search_exclude: true
---


## Structured arguments

Quote the whole argument so the shell passes it as one value. JSON separates array entries with commas. SLON separates them with `|` and wraps each map in parentheses. These commands connect the same two MCP servers:

```bash
# JSON
mini-a mcptest=true mcp='[{"cmd":"ojob mcps/mcp-time.yaml"},{"cmd":"ojob mcps/mcp-math.yaml"}]'

# SLON
mini-a mcptest=true mcp='[(cmd: "ojob mcps/mcp-time.yaml") | (cmd: "ojob mcps/mcp-math.yaml")]'
```

For a CLI `state=` string, use a JSON object. The source guide includes paired examples for models, channels, workers, wiki mounts and import filters. [JSON and SLON parameter examples](https://github.com/OpenAF/mini-a/blob/{{ site.data.reference.revision }}/USAGE.md#json-and-slon-parameter-examples).

<div class="doc-cards">
<div class="doc-card"><h2><a href="{{ '/reference/models-and-execution/' | relative_url }}">Models And Execution</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/session/' | relative_url }}">Session</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/evaluation-and-launchers/' | relative_url }}">Evaluation And Launchers</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/tools-and-permissions/' | relative_url }}">Tools And Permissions</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/output-and-diagnostics/' | relative_url }}">Output And Diagnostics</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/delegation-and-servers/' | relative_url }}">Delegation And Servers</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/memory-and-knowledge/' | relative_url }}">Memory And Knowledge</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/environment/' | relative_url }}">Environment</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/commands/' | relative_url }}">Commands</a></h2></div>
<div class="doc-card"><h2><a href="{{ '/reference/modes/' | relative_url }}">Modes</a></h2></div>
</div>

<details class="compatibility-links"><summary>Looking for a section from the previous site?</summary>

<div id="model-configuration"><p><a href="{{ '/reference/models-and-execution/#model-configuration' | relative_url }}">1. Model Configuration</a></p></div>
<div id="core-parameters"><p><a href="{{ '/reference/session/#core-parameters' | relative_url }}">2. Core Parameters</a></p></div>
<div id="a-durable-runs-policy-and-evaluation"><p><a href="{{ '/reference/evaluation-and-launchers/#a-durable-runs-policy-and-evaluation' | relative_url }}">2a. Durable Runs, Policy, and Evaluation</a></p></div>
<div id="mcp-configuration"><p><a href="{{ '/reference/tools-and-permissions/#mcp-configuration' | relative_url }}">3. MCP Configuration</a></p></div>
<div id="tool-configuration"><p><a href="{{ '/reference/tools-and-permissions/#tool-configuration' | relative_url }}">4. Tool Configuration</a></p></div>
<div id="context-management"><p><a href="{{ '/reference/session/#context-management' | relative_url }}">5. Context Management</a></p></div>
<div id="deep-research"><p><a href="{{ '/reference/models-and-execution/#deep-research' | relative_url }}">6. Deep Research</a></p></div>
<div id="planning"><p><a href="{{ '/reference/models-and-execution/#planning' | relative_url }}">7. Planning</a></p></div>
<div id="a-outer-loop-autonomous-coding"><p><a href="{{ '/reference/models-and-execution/#a-outer-loop-autonomous-coding' | relative_url }}">7a. Outer Loop Autonomous Coding</a></p></div>
<div id="shell-access"><p><a href="{{ '/reference/tools-and-permissions/#shell-access' | relative_url }}">8. Shell Access</a></p></div>
<div id="shell-sandbox"><p><a href="{{ '/reference/tools-and-permissions/#shell-sandbox' | relative_url }}">Shell Sandbox</a></p></div>
<div id="visual--output"><p><a href="{{ '/reference/output-and-diagnostics/#visual--output' | relative_url }}">9. Visual &amp; Output</a></p></div>
<div id="delegation"><p><a href="{{ '/reference/delegation-and-servers/#delegation' | relative_url }}">10. Delegation</a></p></div>
<div id="a-agent-files"><p><a href="{{ '/reference/session/#a-agent-files' | relative_url }}">10a. Agent Files</a></p></div>
<div id="b-conversation-history"><p><a href="{{ '/reference/session/#b-conversation-history' | relative_url }}">10b. Conversation History</a></p></div>
<div id="b-working-memory"><p><a href="{{ '/reference/memory-and-knowledge/#b-working-memory' | relative_url }}">10b. Working Memory</a></p></div>
<div id="memory-classification-taxonomy"><p><a href="{{ '/reference/memory-and-knowledge/#memory-classification-taxonomy' | relative_url }}">Memory Classification (Taxonomy)</a></p></div>
<div id="memory-sections"><p><a href="{{ '/reference/memory-and-knowledge/#memory-sections' | relative_url }}">Memory Sections</a></p></div>
<div id="convenience-presets"><p><a href="{{ '/reference/memory-and-knowledge/#convenience-presets' | relative_url }}">Convenience Presets</a></p></div>
<div id="durable-memory-and-context-injection"><p><a href="{{ '/reference/memory-and-knowledge/#durable-memory-and-context-injection' | relative_url }}">Durable Memory and Context Injection</a></p></div>
<div id="configuration-examples"><p><a href="{{ '/reference/memory-and-knowledge/#configuration-examples' | relative_url }}">Configuration Examples</a></p></div>
<div id="c-wiki-knowledge-base"><p><a href="{{ '/reference/memory-and-knowledge/#c-wiki-knowledge-base' | relative_url }}">10c. Wiki Knowledge Base</a></p></div>
<div id="wiki-ingestion"><p><a href="{{ '/reference/memory-and-knowledge/#wiki-ingestion' | relative_url }}">Wiki ingestion</a></p></div>
<div id="ingestion-model-limits"><p><a href="{{ '/reference/memory-and-knowledge/#ingestion-model-limits' | relative_url }}">Ingestion model limits</a></p></div>
<div id="ingestion-formats-and-recovery"><p><a href="{{ '/reference/memory-and-knowledge/#ingestion-formats-and-recovery' | relative_url }}">Ingestion formats and recovery</a></p></div>
<div id="wiki-absorption"><p><a href="{{ '/reference/memory-and-knowledge/#wiki-absorption' | relative_url }}">Wiki absorption</a></p></div>
<div id="wiki-retrieval-v2"><p><a href="{{ '/reference/memory-and-knowledge/#wiki-retrieval-v2' | relative_url }}">Wiki retrieval v2</a></p></div>
<div id="published-analysis-and-source-reads"><p><a href="{{ '/reference/memory-and-knowledge/#published-analysis-and-source-reads' | relative_url }}">Published analysis and source reads</a></p></div>
<div id="wiki-knowledge-graph"><p><a href="{{ '/reference/memory-and-knowledge/#wiki-knowledge-graph' | relative_url }}">Wiki Knowledge Graph</a></p></div>
<div id="mcp-deployment-storage-and-search-behavior"><p><a href="{{ '/reference/memory-and-knowledge/#mcp-deployment-storage-and-search-behavior' | relative_url }}">MCP deployment, storage, and search behavior</a></p></div>
<div id="c-1-dreams-sleep-pass"><p><a href="{{ '/reference/memory-and-knowledge/#c-1-dreams-sleep-pass' | relative_url }}">10c-1. Dreams (Sleep Pass)</a></p></div>
<div id="c-2-virtual-skill-library"><p><a href="{{ '/reference/tools-and-permissions/#c-2-virtual-skill-library' | relative_url }}">10c-2. Virtual Skill Library</a></p></div>
<div id="d-adaptive-routing"><p><a href="{{ '/reference/tools-and-permissions/#d-adaptive-routing' | relative_url }}">10d. Adaptive Routing</a></p></div>
<div id="web-interface"><p><a href="{{ '/reference/delegation-and-servers/#web-interface' | relative_url }}">11. Web Interface</a></p></div>
<div id="knowledge--persona"><p><a href="{{ '/reference/session/#knowledge--persona' | relative_url }}">12. Knowledge &amp; Persona</a></p></div>
<div id="rate-limiting"><p><a href="{{ '/reference/models-and-execution/#rate-limiting' | relative_url }}">13. Rate Limiting</a></p></div>
<div id="docker-environment-variables"><p><a href="{{ '/reference/environment/#docker-environment-variables' | relative_url }}">14. Docker Environment Variables</a></p></div>
<div id="console-commands-reference"><p><a href="{{ '/reference/commands/#console-commands-reference' | relative_url }}">15. Console Commands Reference</a></p></div>
<div id="mode-presets"><p><a href="{{ '/reference/modes/#mode-presets' | relative_url }}">16. Mode Presets</a></p></div>
<div id="channels"><p><a href="{{ '/reference/output-and-diagnostics/#channels' | relative_url }}">Channels</a></p></div>
<div id="advanced-topics"><p><a href="{{ '/reference/evaluation-and-launchers/#advanced-topics' | relative_url }}">Advanced Topics</a></p></div>
</details>
