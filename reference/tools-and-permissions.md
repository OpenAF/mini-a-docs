---
layout: page
title: Tools and permissions
permalink: /reference/tools-and-permissions/
section: Reference
section_url: /reference/
description: Types, defaults, behavior, and applicable entry points.
parameter_group: tools-and-permissions
---

Options in this group use the same names as Mini-A help. **Unset** means the entry point leaves the value unspecified; the description explains conditional behavior. Explicit CLI arguments override agent-file settings and mode defaults.

Start with the [related guide]({{ '/guides/tools/' | relative_url }}) for a worked example.

{% include parameter-group.html group=page.parameter_group %}


## Configuration recipes

## 3. MCP Configuration
{: #mcp-configuration }

Option definitions: [`mcp`]({{ '/reference/tools-and-permissions/#param-mcp' | relative_url }}), [`mcpproxy`]({{ '/reference/tools-and-permissions/#param-mcpproxy' | relative_url }}), [`mcpproxythreshold`]({{ '/reference/tools-and-permissions/#param-mcpproxythreshold' | relative_url }}), [`mcpproxytoon`]({{ '/reference/tools-and-permissions/#param-mcpproxytoon' | relative_url }}), [`mcpproxyallow`]({{ '/reference/tools-and-permissions/#param-mcpproxyallow' | relative_url }}), [`mcpproxydeny`]({{ '/reference/tools-and-permissions/#param-mcpproxydeny' | relative_url }}), [`mcpprogcall`]({{ '/reference/tools-and-permissions/#param-mcpprogcall' | relative_url }}), [`mcpprogcallport`]({{ '/reference/tools-and-permissions/#param-mcpprogcallport' | relative_url }}), [`mcpprogcallmaxbytes`]({{ '/reference/tools-and-permissions/#param-mcpprogcallmaxbytes' | relative_url }}), [`mcpprogcallresultttl`]({{ '/reference/tools-and-permissions/#param-mcpprogcallresultttl' | relative_url }}), [`mcpprogcalltools`]({{ '/reference/tools-and-permissions/#param-mcpprogcalltools' | relative_url }}), [`mcpprogcallbatchmax`]({{ '/reference/tools-and-permissions/#param-mcpprogcallbatchmax' | relative_url }}), [`mcpproxynative`]({{ '/reference/tools-and-permissions/#param-mcpproxynative' | relative_url }}), [`mcpdynamic`]({{ '/reference/tools-and-permissions/#param-mcpdynamic' | relative_url }}), [`mcplazy`]({{ '/reference/tools-and-permissions/#param-mcplazy' | relative_url }}), [`nosetmcpwd`]({{ '/reference/tools-and-permissions/#param-nosetmcpwd' | relative_url }}), [`noagentsmd`]({{ '/reference/session/#param-noagentsmd' | relative_url }}).



---

## 4. Tool Configuration
{: #tool-configuration }

Option definitions: [`useutils`]({{ '/reference/tools-and-permissions/#param-useutils' | relative_url }}), [`usestdutils`]({{ '/reference/tools-and-permissions/#param-usestdutils' | relative_url }}), [`useskills`]({{ '/reference/tools-and-permissions/#param-useskills' | relative_url }}), [`skillmaxautoload`]({{ '/reference/tools-and-permissions/#param-skillmaxautoload' | relative_url }}), [`skillcontextchars`]({{ '/reference/tools-and-permissions/#param-skillcontextchars' | relative_url }}), [`skillmanifestchars`]({{ '/reference/tools-and-permissions/#param-skillmanifestchars' | relative_url }}), [`utilsroot`]({{ '/reference/tools-and-permissions/#param-utilsroot' | relative_url }}), [`fileallow`]({{ '/reference/tools-and-permissions/#param-fileallow' | relative_url }}), [`mini-a-docs`]({{ '/reference/tools-and-permissions/#param-mini-a-docs' | relative_url }}), [`miniadocs`]({{ '/reference/tools-and-permissions/#param-miniadocs' | relative_url }}), [`usetools`]({{ '/reference/tools-and-permissions/#param-usetools' | relative_url }}), [`usetoolslc`]({{ '/reference/tools-and-permissions/#param-usetoolslc' | relative_url }}), [`usejsontool`]({{ '/reference/tools-and-permissions/#param-usejsontool' | relative_url }}), [`libs`]({{ '/reference/session/#param-libs' | relative_url }}), [`toolcachettl`]({{ '/reference/tools-and-permissions/#param-toolcachettl' | relative_url }}), [`toolfallback`]({{ '/reference/tools-and-permissions/#param-toolfallback' | relative_url }}), [`utilsallow`]({{ '/reference/tools-and-permissions/#param-utilsallow' | relative_url }}), [`utilsdeny`]({{ '/reference/tools-and-permissions/#param-utilsdeny' | relative_url }}).



---

## 8. Shell Access
{: #shell-access }

Option definitions: [`useshell`]({{ '/reference/tools-and-permissions/#param-useshell' | relative_url }}), [`shell`]({{ '/reference/tools-and-permissions/#param-shell' | relative_url }}), [`readwrite`]({{ '/reference/tools-and-permissions/#param-readwrite' | relative_url }}), [`shelltimeout`]({{ '/reference/tools-and-permissions/#param-shelltimeout' | relative_url }}), [`shellmaxbytes`]({{ '/reference/tools-and-permissions/#param-shellmaxbytes' | relative_url }}), [`shellallow`]({{ '/reference/tools-and-permissions/#param-shellallow' | relative_url }}), [`shellallowpipes`]({{ '/reference/tools-and-permissions/#param-shellallowpipes' | relative_url }}), [`shellbanextra`]({{ '/reference/tools-and-permissions/#param-shellbanextra' | relative_url }}), [`checkall`]({{ '/reference/tools-and-permissions/#param-checkall' | relative_url }}), [`shellbatch`]({{ '/reference/tools-and-permissions/#param-shellbatch' | relative_url }}), [`shellprefix`]({{ '/reference/tools-and-permissions/#param-shellprefix' | relative_url }}), [`shellguard`]({{ '/reference/tools-and-permissions/#param-shellguard' | relative_url }}), [`shellguardask`]({{ '/reference/tools-and-permissions/#param-shellguardask' | relative_url }}), [`shellguarddeny`]({{ '/reference/tools-and-permissions/#param-shellguarddeny' | relative_url }}), [`shellguardtimeout`]({{ '/reference/tools-and-permissions/#param-shellguardtimeout' | relative_url }}).

With `readwrite=true`, token and pipe checks are skipped, but the shell guard still applies. See [Advanced → Decision-based shell guard]({{ '/guides/safety/#decision-based-shell-guard' | relative_url }}).

### Shell Sandbox
{: #shell-sandbox }

Option definitions: [`usesandbox`]({{ '/reference/tools-and-permissions/#param-usesandbox' | relative_url }}), [`sandboxprofile`]({{ '/reference/tools-and-permissions/#param-sandboxprofile' | relative_url }}), [`sandboxnonetwork`]({{ '/reference/tools-and-permissions/#param-sandboxnonetwork' | relative_url }}).



---

## 10c-2. Virtual Skill Library
{: #c-2-virtual-skill-library }

A wiki whose pages carry `type: skill` front matter can serve as a searchable skill library that never loads its catalog into context. See [Virtual Skills]({{ '/virtual-skills' | relative_url }}) for authoring, tools, and the MCP servers.

Option definitions: [`useskillswiki`]({{ '/reference/tools-and-permissions/#param-useskillswiki' | relative_url }}), [`skillwikibackend`]({{ '/reference/tools-and-permissions/#param-skillwikibackend' | relative_url }}), [`skillwikiroot`]({{ '/reference/tools-and-permissions/#param-skillwikiroot' | relative_url }}), [`skillwikimounts`]({{ '/reference/tools-and-permissions/#param-skillwikimounts' | relative_url }}), [`skillsautosearch`]({{ '/reference/tools-and-permissions/#param-skillsautosearch' | relative_url }}), [`skillsautolimit`]({{ '/reference/tools-and-permissions/#param-skillsautolimit' | relative_url }}), [`skillsmaxloaded`]({{ '/reference/tools-and-permissions/#param-skillsmaxloaded' | relative_url }}), [`skillsmaxchars`]({{ '/reference/tools-and-permissions/#param-skillsmaxchars' | relative_url }}).



---

## 10d. Adaptive Routing
{: #d-adaptive-routing }

A rule-based routing layer that selects how each tool action is dispatched. When disabled, mini-a uses legacy behavior.

Option definitions: [`adaptiverouting`]({{ '/reference/models-and-execution/#param-adaptiverouting' | relative_url }}), [`routerorder`]({{ '/reference/models-and-execution/#param-routerorder' | relative_url }}), [`routerallow`]({{ '/reference/models-and-execution/#param-routerallow' | relative_url }}), [`routerdeny`]({{ '/reference/models-and-execution/#param-routerdeny' | relative_url }}), [`routerproxythreshold`]({{ '/reference/models-and-execution/#param-routerproxythreshold' | relative_url }}).

**Route types**: `direct_local_tool`, `mcp_direct_call`, `mcp_proxy_path`, `shell_execution`, `utility_wrapper`, `delegated_subtask`.

Route selection is based on intent hints (read/write, payload size, latency sensitivity, risk level, structured output preference) and historical route success. Fallback chains are attempted in order; each failed attempt is appended to an `errorTrail`. Route decisions are visible in debug/audit output as `[ROUTE ...]` records when `debug=true`.
