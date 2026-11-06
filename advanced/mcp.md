---
layout: page
title: Connect and scale MCP tools
permalink: /advanced/mcp/
section: Advanced
section_url: /advanced/
description: Combine servers, control tool selection, and call tools from scripts.
level: Advanced guide
---

## The idea: one connection, many tools

An **MCP proxy** gives the agent one dispatch interface in front of several servers. It can reduce the number of tool definitions shown to the model. It does not grant permissions that the downstream servers do not have.

**Before you start:** make each server work independently. Then combine two:

```bash
mini-a usetools=true mcpproxy=true \
  mcp="[(type: ojob, options: (job: mcps/mcp-time.yaml)), (type: ojob, options: (job: mcps/mcp-math.yaml))]" \
  goal="Use tools to report the UTC time and calculate 12 times 7."
```

A successful result includes both observations. If a tool is missing, inspect the configured allow/deny lists and server catalog before increasing retry limits. Use **programmatic calls** when generated code needs several tool calls in a loop; the bridge has separate limits and must be explicitly enabled.

Exact options are in [Tools and permissions]({{ '/reference/tools-and-permissions/' | relative_url }}). The [MCP catalog]({{ '/mcp-catalog/' | relative_url }}) covers individual servers and deployment.


## MCP Advanced
{: #mcp-advanced }

mini-a's MCP (Model Context Protocol) support goes well beyond basic server connections. These advanced options give you fine-grained control over how MCP servers are loaded, aggregated, and accessed.

### Proxy Mode
{: #proxy-mode }

When connecting to multiple MCP servers, their tool schemas can add prompt overhead. Enable proxy mode to present one dispatch interface to the model:

```bash
mini-a mcpproxy=true mcp="[(cmd: 'ojob mcps/mcp-time.yaml'), (cmd: 'ojob mcps/mcp-web.yaml'), (cmd: 'ojob mcps/mcp-db.yaml jdbc=jdbc:h2:./data user=sa pass=sa')]"
```

The proxy consolidates tool listings from all servers into a single interface. The downstream connections remain active; the reduction is in the tool definitions presented to the model.

### Custom MCP Servers
{: #custom-mcp-servers }

Point mini-a to custom STDIO-based MCP servers by providing the full path to the server executable:

```bash
mini-a mcp="(cmd: '/path/to/my-custom-mcp-server')"
```

You can also point to multiple custom servers by passing an array of MCP descriptors.

### Remote HTTP MCPs
{: #remote-http-mcps }

Connect to MCP servers running on remote machines over HTTP or SSE:

```bash
mini-a mcp="(type: remote, url: 'http://remote-server:3000/mcp')"
```

This is useful for centralized tool servers shared across teams, or for connecting to MCP servers running in cloud environments. Multiple remote endpoints can be combined:

```bash
mini-a mcp="[(type: remote, url: 'http://tools1:3000/mcp'), (type: remote, url: 'http://tools2:3001/mcp')]"
```

### Dynamic MCPs
{: #dynamic-mcps }

Enable dynamic MCP discovery to let the agent find and load MCP servers at runtime based on the task at hand:

```bash
mini-a mcpdynamic=true
```

When enabled, mini-a inspects the available MCP registry and loads servers that match the tools needed for the current goal. This avoids loading unnecessary servers upfront.

### Session preparation and lazy loading
{: #session-preparation-and-lazy-loading }

Console and web sessions now prepare resources in the background while you type your first prompt (`sessionprewarm=true`, the default). Read-only wikis, mounts and skill wikis are opened ahead of time, and up to two configured external stdio/HTTP MCP transports negotiate their connection early. On submission, Mini-A checks that configuration, file-access boundaries and published artifacts are unchanged before adopting the prepared resources. Tool catalogs are always fetched at submission.

Some setup still happens in the foreground: writable wikis, local `type: ojob` and dummy MCPs, plugin-discovered connections, and interactive OAuth flows.

```bash
# Keep all setup at submission time
mini-a sessionprewarm=false
./mini-a-web.sh onport=8888 sessionprewarm=false
```

`mcplazy=true` is kept for compatibility only. Direct MCP connections still initialize and list tools before the first model request, so use session preparation to move connection work ahead of submission.

For embedded agents, call `agent.prepareSession(options)` before the user submits, then `agent.start(runOptions)` on the same agent. `agent.getStartupTimings()` (also `getMetrics().startup`) reports the time from submission to the first provider call and to the first main-model call, plus per-phase timings for memory, wiki, MCP, prompt build, tool selection and skills.

### Republishing MCPs with mcp-pass (gateway pattern)
{: #republishing-mcps-with-mcp-pass-gateway-pattern }

While `mcpproxy=true` aggregates MCPs *inside* a running mini-a session, `mcp-pass` republishes one or more MCP servers as a single standalone MCP endpoint that any client (mini-a, Claude, IDEs, other agents) can consume. The downstream tools are forwarded directly — clients see them as native tools, not behind a dispatcher:

```bash
ojob mcps/mcp-pass.yaml onport=9091 uri=/mcp \
  mainmcp="(type: remote, url: 'http://internal-mcp:8080/mcp')" \
  othermcps="[(cmd: 'ojob mcps/mcp-time.yaml'), (cmd: 'ojob mcps/mcp-random.yaml')]" \
  useprefix="core-,time-,rand-" excludeTool="rand-pick"
```

Use `includeTool`/`excludeTool` to curate the exposed surface, `useprefix` to avoid name collisions, and `serverdesc` to override the advertised server identity.

### TOON tool results
{: #toon-tool-results }

Set the OpenAF runtime flag `MCPSERVER.answerInTOON` to make built-in MCP servers serialize tool results as TOON (Token-Oriented Object Notation) instead of JSON — a more token-efficient encoding for structured data:

```bash
OAF_FLAGS="(MCPSERVER: (answerInTOON: true))" ojob mcps/mcp-time.yaml onport=8888
```

Combined with `mcp-pass`, this turns a container into a drop-in gateway that converts existing MCPs' JSON output to TOON. See [Deploying MCP Servers in Docker & Kubernetes]({{ '/mcp-catalog' | relative_url }}#deploying-mcp-servers-in-docker--kubernetes) for Docker and Kubernetes recipes.

<img src="{{ '/assets/images/screenshots/s15-mcp-proxy-diagram.svg' | relative_url }}" alt="MCP proxy aggregation diagram showing multiple MCP servers collapsed into a single proxy-dispatch tool" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3); width:100%;">
