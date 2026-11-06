---
layout: page
title: Choose an interface
permalink: /guides/interfaces/
section: Guides
section_url: /guides/
description: Use the console, browser, library, or a worker to fit your workflow.
level: Practical guide
---

## Pick the smallest interface that fits

| You want to… | Start with… |
|---|---|
| Ask follow-up questions while working | [Console]({{ '/guides/console/' | relative_url }}) |
| Use a chat window and inspect settings visually | [Web interface]({{ '/guides/web/' | relative_url }}) |
| Run one goal in a script or pipeline | [Automation]({{ '/guides/automation/' | relative_url }}) |
| Execute delegated jobs on another machine | [Workers]({{ '/advanced/delegation/' | relative_url }}) |

The same core capabilities are used across interfaces, but startup options, interactive approval, and storage can differ. The [reference]({{ '/reference/' | relative_url }}) labels where each option applies.

```bash
mini-a goal="Give me a three-item release checklist."
```

This runs one goal and exits. Omit `goal=` for an interactive console. Add `onport=8080` for the browser route. Configure a model before either form.


## Multiple Interfaces
{: #multiple-interfaces }

mini-a can be used through **four distinct interfaces**, each suited to different workflows.

### Console (Interactive REPL)
{: #console-interactive-repl }

Quote paths with spaces in multi-operand commands: `/wiki move "old path.md" "new path.md"`, `/ingest "/path/My Docs" "Team Reference" dryrun`, and `/skills read "wiki:my skill.md" "Usage examples"`. Attachments also accept `@"/path/My Document.md"`. Quote shell arguments at startup, but pass JSON/YAML tool paths as ordinary strings without extra literal quotes.

The default mode. An interactive terminal session with tab completion, command history, and real-time streaming.

```bash
mini-a
```

<div id="player-s11" style="border-radius:8px; overflow:hidden; border:1px solid rgba(160,174,192,0.3);"></div>
<script>AsciinemaPlayer.create("{{ '/assets/images/screenshots/s11-tab-completion.cast' | relative_url }}", document.getElementById('player-s11'), { cols: 127, rows: 24, autoPlay: false, loop: false, fit: 'width' });</script>

### Web UI
{: #web-ui }

Advanced now includes browser input dialogs, a five-editor Prompt workspace and a Current storage / Browser storage switch for presets and saved conversations. Applied prompt changes affect the next goal; reload reconnects pending dialogs but discards unsent drafts. See [Advanced web guidance]({{ '/guides/web/#browser-input-dialogs' | relative_url }}).

A browser-based interface with session management, conversation history, and streaming output. Each answer groups its thoughts, tool work, and status messages in a collapsible **Activity** section that stays open while the agent works and collapses when the answer completes. When planning runs, the UI shows **Planning…** as soon as the planner starts streaming. Mermaid diagrams open in a full-screen viewer with pinch-zoom and pan, and `usemaps` renders Leaflet maps with colored markers.

```bash
mini-a onport=8080
```

<img src="{{ '/assets/images/screenshots/s10-web-ui-sessions.png' | relative_url }}" alt="Web UI with conversation history sidebar showing session management" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">

#### Advanced console and attachments
{: #advanced-console-and-attachments }

Add `webadvanced=true` for authenticated console commands, operation panels, settings/presets, structured JSON/SLON editing, statistics, debug traces and live subtasks. Without a fixed `webtoken`, startup generates a token, prints an access URL and tries to open the browser. Simple and Advanced share the conversation, with reload/reconnect preserving running work. Both provide a full-screen composer and text/image/Office/PDF attachments when `useattach=true`.

See [Advanced web guide]({{ '/guides/web/#web-interface-advanced' | relative_url }}) for trusted-token authority, local history/storage, cancellation and attachment limits.

### Library (JavaScript API)
{: #library-javascript-api }

Use mini-a programmatically from your own OpenAF scripts.

```javascript
loadLib("mini-a.js");

var agent = new MiniA({
  model: "(type: openai, model: gpt-5.2, key: '...')",
  usetools: true
});

var result = agent.ask("List all running Docker containers");
print(result);
```

### Worker API
{: #worker-api }

Run mini-a as a remote agent that accepts goals via an API endpoint.

Dynamic worker registration is also available. Parents can open a registration port with `workerreg=<port>`, and worker instances can self-register with `workerregurl=<url>` and heartbeat via `workerreginterval=<ms>`.
