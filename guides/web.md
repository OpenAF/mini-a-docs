---
layout: page
title: Use mini-a in your browser
permalink: /guides/web/
section: Guides
section_url: /guides/
description: Start Simple chat or explore the Advanced console.
level: Practical guide
---

## Start with chat, add panels when needed

The browser has **Simple** chat and an optional **Advanced** console. Advanced exposes settings, model slots, history, wiki operations, and diagnostics through the same command system as the terminal.

With a model already configured:

```bash
mini-a onport=8080 webadvanced=true usestream=true
```

Open the authenticated URL printed at startup. Ask “Explain this interface in one sentence.” You should see a response arrive in the conversation. Select Advanced to inspect the current settings; no additional model call is needed merely to browse them.

If you receive an authentication error, use the URL from the current server run: automatically generated tokens change after restart. Paths entered in the browser refer to the **server's files**, not automatically to files on your laptop. Upload attachments explicitly when needed.

For container setup, see [Docker]({{ '/guides/docker/' | relative_url }}). For exact startup and session controls, see [Delegation and servers]({{ '/reference/delegation-and-servers/' | relative_url }}).


## Web Interface Advanced
{: #web-interface-advanced }

Simple chat and the opt-in Advanced console share the same conversation. Advanced adds the terminal's command dispatcher, operation panels and local session journals.

### Start Advanced
{: #start-advanced }

```bash
mini-a onport=8888 webadvanced=true useattach=true usestream=true
```

Configure a model first, as described in [Getting Started]({{ '/getting-started#model-configuration' | relative_url }}). With no nonblank `webtoken`, Advanced generates a 256-bit random token for this server run, prints an authenticated `http://localhost:8888/#token=<generated-token>` URL and tries to open the browser. Use the printed URL manually on headless systems. The token changes on restart and is not persisted.

For a fixed token, add `webtoken="YOUR_RANDOM_TOKEN"` and open `http://localhost:8888/#token=YOUR_RANDOM_TOKEN` manually (URL-encode special characters). Select **Advanced**. No extra model request is needed to inspect settings or run ordinary inspection commands.

### Authentication
{: #authentication }

Advanced always requires token authentication. The browser keeps the fragment token in tab session storage and sends it as `x-mini-a-token`; the SSE stream also accepts `?token=`. A fixed `webtoken` protects Simple mode too. Simple without a token remains open to anyone who can reach the port.

The Advanced token grants trusted console authority, including the ability to enable shell execution and filesystem/wiki writes. Use TLS and restrict access to trusted users. A reverse proxy can provide additional authentication.

### Commands and operation panels
{: #commands-and-operation-panels }

Advanced opens in **Live activity**, with searchable output and an **Auto-follow** switch. The pane selector opens Help, Settings, Models, Wiki, Graph, Ingest, Absorb, Dreams, Decisions, Skills, Context, History, Statistics, Debug and Subtasks. Controls submit the same commands as the console. Drag the centered divider handle or dock the pane right, bottom, top or left; the browser remembers its layout. **Focus pane** expands Advanced to fill the window, and **Restore split** returns to the previous layout without changing the saved one. Narrow screens stack the panes. While auto-follow is off, **new events · Resume** counts arriving events and jumps back to the latest one.

The composer offers slash/argument completion, Tab completion and Up/Down command recall. `/help` lists syntax, prerequisites, discovered commands and skills; **Insert command** fills the prompt without executing it. Server paths in `@file`, `/save`, ingestion and wiki operations refer to the server filesystem.

| Command family | Advanced behavior |
| --- | --- |
| `/show [prefix]`, `/set`, `/unset`, `/toggle`, `/reset` | Filtered Settings with validation and masked credentials |
| `/model [main\|lc\|val\|dec\|visual]`, `/models` | Model slot selection and configuration |
| `/decide [interactive\|help\|<request>]` | **Decisions** screen: guided form, step-by-step dialogs, JSON/SLON editor and result history |
| `/last [md]`, `/save [file]` | Answer reader with previous goal, Markdown/raw mode, Copy and browser Download; `/save` writes on the server, defaulting to `response.md` |
| `/history [n]`, `/restore`, `/clear`, `/rewind [n]` | Recent goals, Insert/Edit, saved-conversation picker, shared clear/rewind |
| `/context [llm\|analyze\|vm]`, `/compact [n]`, `/summarize [n]` | Context measurements, History VM details and generated summaries |
| `/wiki`, `/graph`, `/ingest`, `/absorb`, `/dream` | Readers, operation results, progress and existing approval/recovery controls |
| `/skills`, custom `/commands`, `$skill` | Discovery and shared expansion/execution |
| `/stats [modes] [out=file.json]`, `/debug [filter]` | Statistics modes/export and trace categories |
| `/delegate`, `/subtasks`, `/subtask` | Delegation, live task inspection and task result/cancellation commands |
| `/edit [last]`, `/editor [last]` | Server-managed multiline Submit goal/Cancel dialog |
| `/cls`, `/exit`, `/quit` | Clear visible activity, or end this session while leaving the server running |

Wiki panels provide breadcrumbs, page/section links, Markdown/raw reading and lint severity filters. A write without content opens a multiline editor with Preview and **Write page**. Graph exports offer Copy/Download and a Mermaid preview when available; `graph answer` retrieves evidence rather than synthesizing an answer. Mount/backend access rules and ingestion/absorption/Dream approval gates still apply. Stop does not roll back completed writes.

Each destination has **Previous results** and **Older results** for timestamped snapshots. Selecting a result loads it from the journal without repeating the command. A command selects its pane once when accepted; progress, reconnect and completion preserve your selected pane. `/cls` clears the visible activity but retains stored events and results. `/clear` resets current answer state and metrics; `/rewind` refreshes the previous answer/transcript while retaining subtask cancellation behavior.

<figure>
  <img src="{{ '/assets/images/screenshots/s25-advanced-overview.png' | relative_url }}" alt="Advanced view with a release checklist and the events that produced the answer" loading="lazy" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
  <figcaption>Live activity shows when the model received the goal, returned an answer and completed the run. The conversation uses a local demo provider.</figcaption>
</figure>

### Settings and structured data editor
{: #settings-and-structured-data-editor }

**Settings** groups parameters into Models, Tools & access, Knowledge, Execution and Output. Search matches category names, exact parameter names and descriptions; filter with **All**, **Overrides** or **Pending changes**. Settings, Models and Prompt workspace share one set of pending changes. A sticky bar shows the total and offers **Review** (current versus draft values, with conflict handling if an applied value changed meanwhile), **Apply changes** (all at once, effective on the next goal) and **Discard edits**. Switching conversations with pending edits asks you to review, discard or cancel.

Apply Settings while the conversation is idle. Transport settings are read-only. A runtime change disposes the previous agent's resources before the next goal while preserving history. Save named presets explicitly; the default preset applies to new conversations. Credentials are masked and omitted from saved presets/settings. Saved model selections reuse server credentials only when provider type and URL match; other credential-bearing compound settings must be supplied again after restart.

The **Edit data** icon on text fields in Settings, Models, forms and interaction dialogs opens nested key/value tables. Import JSON or SLON, select types, add/remove map entries, reorder arrays, and Undo/Redo. **Use value** serializes JSON or SLON into the original field; its **Apply**, **Run** or **Continue** action still controls submission. Cancel/Escape discards popup edits. Invalid numbers and duplicate keys block export, and a changed/removed originating field blocks write-back.

Editing stays local and is limited to 200,000 characters, 2,000 values and 30 nesting levels. Quote SLON datetime literals as strings. Read-only settings remain read-only.

<figure>
  <img src="{{ '/assets/images/screenshots/s27-advanced-settings-editor.png' | relative_url }}" alt="Advanced Settings with the structured JSON editor open" loading="lazy" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
  <figcaption>Demo: local JSON editor for a sample state map with an array and boolean. The sample value has not been applied.</figcaption>
</figure>

### Full-screen composer
{: #full-screen-composer }

Both views have an expand icon at the prompt's top right, including on mobile. Draft text and attachments stay in place. Enter adds a newline; **Ctrl/Cmd+Enter** or **Send** submits. Collapse/Escape returns to the normal prompt without losing the draft. Success collapses it; a failed submission leaves it open. Advanced History's **Edit** action opens this composer; `/edit` and `/editor` keep their separate server-managed dialog.

### Browser input dialogs
{: #browser-input-dialogs }

An MCP server can request a form response or ask you to visit a URL during a tool call. Review the destination and choose how to proceed in the current interactive session. [MCP tasks and input requests]({{ '/advanced/mcp/#tasks-input-requests-and-skills' | relative_url }}).

The input-dialog, Prompt workspace and Browser storage screenshots below use isolated sessions, public sample data and deterministic local demo responses. They illustrate the interface; no external model provider was called.

With `useutils=true`, Advanced agents can call `userInput`, or `question` with `usestdutils=true`. The run pauses at **Waiting for your input**; **Continue** returns answers to the same goal. Dialogs support multiline text, masked input, allowed-character choices, single/multiple-choice lists and named forms. `question` groups questions into one dialog and uses free text without options. Prompt/help/description Markdown is rendered safely; choice values and answers stay literal. `output=index` preserves indices; `max` controls list display size, not selection count.

Cancel operation, Escape or Stop cancels active work and releases pending input. Reload reconnects while the server runs, but unsent input is lost; restart interrupts the run. Concurrent requests appear sequentially. Password operations encrypt returns on the server; masked `ask` only hides typing and returns plaintext. Plaintext secrets are excluded from interaction journals/reconnect snapshots. An Advanced conversation switched to Simple retains pending dialogs; fresh Simple sessions remain noninteractive. Delegated agents do not inherit the browser adapter.

<figure>
  <img src="{{ '/assets/images/screenshots/s30-advanced-input-dialog.jpg' | relative_url }}" alt="Advanced console waiting for input with a release-note format choice and Continue button" loading="lazy" width="1920" height="874" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
  <figcaption>Demo: a real question-tool dialog waits for input. Concise overview is selected; Continue resumes the same goal.</figcaption>
</figure>

### Prompt workspace
{: #prompt-workspace }

Five multiline editors manage Agent persona (`youare`), Chatbot persona (`chatyouare`), Rules/instructions (`rules`), Knowledge/context (`knowledge`) and Goal prefix (`goalprefix`). Expand opens a viewport editor; Collapse/Escape retains drafts. Switching Advanced panes retains drafts, while reload or conversation switch clears them.

**Apply changes** submits edited fields together for the next goal; **Discard edits** restores applied values. **Reset to inherited value** stages removal of a session override. Editors show draft/applied and inherited/session state; chatbot persona is inactive outside chatbot mode. Text stays literal: changing an `@file` reference does not edit the file. Related settings include `chatbotmode`, `promptprofile`, `systempromptbudget`, `noagentsmd` and `format`. Presets save applied settings, so apply/discard drafts before using them. For comparisons with fresh history, save a preset, create a new conversation and apply it there.

<figure>
  <img src="{{ '/assets/images/screenshots/s28-advanced-prompt-workspace.jpg' | relative_url }}" alt="Advanced Prompt workspace showing an unsaved persona draft and Apply changes controls" loading="lazy" width="1920" height="874" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
  <figcaption>Demo: an unapplied persona draft beside a public sample answer. Apply changes affects the next goal.</figcaption>
</figure>

### Attachments in both views
{: #attachments-in-both-views }

Start with `useattach=true`. Text files (Markdown, source, CSV, JSON and similar) allow up to 512 KB each and enter the goal as filename/content blocks. Remove an attachment chip before sending if needed.

Binary attachments support PNG/JPEG, Word (`.doc`, `.docx`), Excel (`.xls`, `.xlsx`), PowerPoint (`.ppt`, `.pptx`) and PDF. Supply a question/instruction; Advanced slash and skill commands cannot take binary attachments.

| Limit | Value |
| --- | --- |
| Binary files per request | 4 |
| Per image | 10 MiB and 25 megapixels |
| Per document | 20 MiB |
| Combined binary input | 20 MiB |
| Extracted text per document | 30,000 characters |
| Proxy request allowance | At least 29 MiB for base64 JSON submissions |

Unsupported or oversized browser selections are skipped with a warning; the server also validates uploads. Processing uses isolated, read-only readers without requiring `useutils`, `useshell` or `readwrite`. Office/PDF extraction uses Tika (preinstall for offline use); image analysis uses `modelvisual` / `OAF_VISUAL_MODEL`, falling back to the main model, which must then support vision. Submitted images keep a small clickable thumbnail below the prompt; the preview copy (up to 768 px) is saved with conversation history. See [document/image utilities]({{ '/guides/tools/#reading-documents-and-images' | relative_url }}).

Progress/errors name the file. If any file fails processing, no goal runs from partial results. Truncation is marked and the expanded prompt must fit `maxpromptchars`. Temporary originals are deleted after processing; history retains extracted text/image analysis for follow-ups, not originals to reprocess. OCR, embedded-image extraction, document layout rendering and spreadsheet formula evaluation are not included.

### Statistics, debug and live subtasks
{: #statistics-debug-and-live-subtasks }

**Statistics** renders `/stats` Summary, Detailed, Tools, Memory and Wiki with Chart.js charts and expandable values tables. **Refresh** updates them. Some counters are shared across server sessions; these are not billing guarantees.

**Debug** shows a chronological sequence/kind/summary table with category filters. Select a row to fetch its full disk-backed record; **Load more** preserves selection and **Refresh** reloads the category. Inspection stays in Debug without adding Live activity entries. Credential redaction remains active. The latest goal or direct decision replaces the previous trace. Session shutdown removes the temporary file.

**Subtasks** displays live cards with status counts, filters, duration and expandable details/results, preserving open sections on refresh. Inspection works while the parent is busy; delegate/cancel commands wait for the parent operation to finish. **Command history (saved snapshots)** is separate from live task status.

<figure>
  <img src="{{ '/assets/images/screenshots/s26-advanced-statistics.png' | relative_url }}" alt="Advanced Statistics showing sample model usage charts" loading="lazy" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
  <figcaption>Demo: Summary charts from the isolated demo server. Some counters are shared across server sessions; these are sample usage figures.</figcaption>
</figure>

### Inspect a decision

After running a [direct decision]({{ '/advanced/models/#direct-decisions-with-decide' | relative_url }}), open **Debug → LLM prompts** to check the shared state and questions. Compare them with the structured answers under **LLM responses**. Trace capture defaults to on. Set `debugtrace=false` to disable it.

For goals that call tools, **MCP and tool calls** and **MCP and tool answers** identify the model role when available. In the console, use `/debug calls` to filter the trace.

### History and workflow panes
{: #history-and-workflow-panes }

- **History** searches saved conversation titles and IDs, groups them by date and loads results in pages of 50. Selecting an entry opens a read-only preview (up to 40 messages and 20,000 characters). **Open conversation** switches to it, and restore, clear, rewind and save live under **Current conversation operations**.
- **Wiki** leads with Search, Browse root, List pages, Tree and Browse/read. Connection, editing and maintenance commands sit in an expandable section.
- **Graph** leads with relationship exploration, showing a relationship table with neighbor actions, ordered paths and related pages. Path search, reports, exports and maintenance are expandable.
- **Ingest** has separate **Preview ingestion** and **Ingest source** actions, progress and recovery inspection. **Absorb** leads with saved-plan and recovery status. **Dream** defaults its maintenance form to a dry run and summarizes findings before showing full data.
- **Context** shows message/token totals and a role-composition table. **Debug** records offer **Copy payload** and **Download record**. **Answer** puts the reader, copy and download first.

<figure>
  <img src="{{ '/assets/images/screenshots/advanced-history.png' | relative_url }}" alt="Advanced History with Browser storage selected, a search box and a saved release checklist conversation" loading="lazy">
  <figcaption>With Browser storage selected, History lists the conversations saved in this browser. Select a title to preview it before switching.</figcaption>
</figure>

Workflow form values survive pane changes within a conversation; a reload or conversation switch clears them. Completed commands scroll their result into view once, without stealing focus.

### Conversations, reconnect and storage
{: #conversations-reconnect-and-storage }

The global **Current storage / Browser storage** switch selects the library for Advanced presets and saved conversations. The browser remembers this choice in `localStorage`. Current storage uses server presets under `webadvancedpath`; Browser storage keeps personal presets and existing browser-saved conversations. New browser history requires history saving enabled. Switching preserves both libraries without migration; active runs, wiki files and journals remain server-managed.

Browser presets omit credentials, preserve unset fields so applying clears later overrides, and can supply the default for New conversation. Storage failures are shown and failed writes do not claim success. Browser data belongs to that profile/site origin and disappears when site data is cleared.

<figure>
  <img src="{{ '/assets/images/screenshots/s29-advanced-browser-storage.jpg' | relative_url }}" alt="Advanced Settings with Browser storage selected and a saved Documentation preview preset" loading="lazy" width="1920" height="874" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
  <figcaption>Demo: Browser storage selected, with a locally saved Documentation preview preset and filtered settings.</figcaption>
</figure>

Switching Simple/Advanced preserves the conversation. Reload reconnects to the current session without resubmitting model requests, writes or exports. Running work and pending dialogs survive browser disconnects. Stop/Escape cancels active work; closing the browser does not. Server restarts restore saved history/settings and report interrupted jobs rather than resuming them automatically.

Advanced stores conversations under the console's `~/.openaf-mini-a/history` (`homedir` relocates `.openaf-mini-a`). Settings, event journals and presets use `~/.openaf-mini-a/web` or `webadvancedpath`. Existing conversation files under `webadvancedpath` remain readable. These local console histories are separate from Simple's `historypath` and S3 settings, even though both views share current turns.

New conversations and idle expiry retain Advanced history. `historyretention` governs idle session cleanup. Shared console housekeeping uses `historykeepperiod` (minutes) and `historykeepcount` on session opening and periodic cleanup; active conversations/running subtasks are protected. Pruning removes associated History VM sidecars and Advanced settings/journals. Retention applies across the shared console history folder.

### Reverse Proxy Setup
{: #reverse-proxy-setup }

Use TLS termination and permit large attachment requests. Streaming uses SSE, so disable buffering and allow long-lived HTTP responses:

```nginx
server {
    listen 443 ssl;
    server_name mini-a.example.com;
    ssl_certificate     /etc/ssl/certs/mini-a.crt;
    ssl_certificate_key /etc/ssl/private/mini-a.key;
    client_max_body_size 29m;

    location / {
        proxy_pass http://localhost:8888;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_http_version 1.1;
        proxy_buffering off;
        proxy_cache off;
        proxy_read_timeout 3600s;
    }
}
```

Forward `x-mini-a-token` and the stream query string unchanged. `/stream` sends SSE heartbeats; it does not use a WebSocket upgrade.

### Custom Branding
{: #custom-branding }

The shipped Simple and Advanced interfaces share the site's light/dark theme. Custom logos or wording require editing the frontend assets; there is no documented runtime branding parameter.

## More browser workflows

Use a diagram's **⋯** menu to export its SVG or choose a PNG size at the current zoom. [Diagram export controls]({{ '/guides/output/#visual-output-skill-and-browser-controls' | relative_url }}).

The Advanced **Plugins** screen can inspect, acquire, create, convert and manage [plugins]({{ '/agent-plugins/#manage-installed-plugins' | relative_url }}). Responses have [chart controls and optional artifact downloads]({{ '/guides/output/#visual-output-skill-and-browser-controls' | relative_url }}). Applications can opt into [iframe context and an initial goal handoff]({{ '/guides/automation/#embed-a-browser-conversation' | relative_url }}). For local knowledge-base editing outside chat, use [Wiki Studio]({{ '/guides/wiki-studio/' | relative_url }}).

## Inspect a conversation’s call flow

Open **Advanced → Call flow** to follow model requests and MCP calls. **Events and timestamps** lists the exchanges in order. **Call measurements** shows call status, token counts, and bytes sent and received. The view retains the latest 128 calls per conversation, including failed attempts. A dash indicates a missing measurement. Byte labels distinguish provider measurements from local payload sizes and exclude HTTP headers. For a compatible OpenAI endpoint, set `streamUsage: true` in the model configuration to request streaming token counts.

<figure>
  <a href="{{ '/assets/images/screenshots/web-call-flow.png' | relative_url }}"><img src="{{ '/assets/images/screenshots/web-call-flow.png' | relative_url }}" alt="Advanced Call flow sequence diagram and measurement table for model requests and an MCP tool call" loading="lazy" width="1140" height="1190"></a>
  <figcaption>A local demo model calls a sample MCP server before answering. The table lists token and byte measurements alongside each call.</figcaption>
</figure>
