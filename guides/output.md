---
layout: page
title: Save, stream, and inspect results
permalink: /guides/output/
section: Guides
section_url: /guides/
description: Choose output formats, visualizations, and usage diagnostics.
level: Practical guide
---

## Ask for a format, then check the result

Mini-a can stream a response, save the final answer, and report usage. Visual options guide the model to produce formats that the selected interface can render; they do not guarantee a correct chart or diagram.

```bash
mini-a goal="List three documentation checks with a name and purpose." \
  format=json outfile=checks.json
```

Open `checks.json` and validate it before another program consumes it. Use `valgoal` for a model-based acceptance check, or an external parser for deterministic JSON validation. In the console, `/stats` shows usage and `/save` writes the last answer.

Use `usestream=true` to display tokens as they arrive. Audit and debug channels are separate from the final answer and can contain sensitive request content; store them deliberately. See [channel storage]({{ '/channels/' | relative_url }}) and [output options]({{ '/reference/output-and-diagnostics/' | relative_url }}).


## Streaming, Debugging, and Safety
{: #streaming-debugging-and-safety }

Recent releases added several runtime improvements that are useful in production setups:

- `planner_stream` SSE events distinguish planning tokens from normal answer tokens when `usestream=true`.
- `showthinking=true` surfaces XML-tagged `<thinking>...</thinking>` blocks as thought logs for providers that emit them.
- `debugfile=<path>` writes debug output as NDJSON instead of flooding the console with raw blocks.
- `debugvalch` routes validation-model debugging to its own channel; `debugdecch` captures stateless decision-model traffic.
- `maxpromptchars` caps inbound web prompt size before any model call is made.
- Untrusted input blocks and prompt normalization reduce prompt-injection risk from goals, chat text, and attachments.

```bash
mini-a workermode=true onport=9090
```

Other agents or applications can then delegate tasks to this worker instance.

---

## Streaming Responses
{: #streaming-responses }

mini-a supports **real-time token streaming** in both the console and web interfaces. Responses appear word by word as the model generates them, rather than waiting for the full response.

```bash
mini-a usestream=true
```

Streaming is enabled by default in most configurations. It provides a more responsive experience, especially for long-form outputs.

When `usestream=true` and the agent is in the planning phase, tokens are emitted as `planner_stream` events (distinct from regular `stream` events). In the console these render in a different color; in the web UI clients can handle the `planner_stream` SSE event type to display planner output in a separate pane.

---

## Metrics & Usage Tracking
{: #metrics--usage-tracking }

Track exactly how many tokens you are using and what they cost with built-in **metrics and usage tracking**.

```
> /stats
```

The `/stats` command displays:

- **Token counts** — Input and output tokens for the current session
- **Prompt-cache tokens** — Cache writes, reads, and cached-token figures reported by the provider, shown separately because providers account for them differently
- **Cost estimates** — Estimated cost based on provider pricing
- **Model usage** — Breakdown by main model vs. light model
- **Request counts** — Number of API calls made

This data helps you understand usage patterns, optimize model selection, and budget API costs.

---

## Visual Outputs
{: #visual-outputs }

mini-a can generate **rich visual outputs** directly in the terminal or web UI by enabling the appropriate flags.

| Parameter | Output Type | Example Use |
|-----------|------------|-------------|
| `useascii=true` | ASCII art | Banners, logos, decorative text |
| `usesvg=true` | SVG visuals | Infographics, custom diagrams, UI mock visuals |
| `usediagrams=true` | Diagrams | Flowcharts, architecture diagrams, sequence diagrams |
| `usecharts=true` | Charts | Bar charts, histograms, data visualizations |
| `usevectors=true` | Vector bundle | Prefer Mermaid for structural diagrams and SVG for infographics/custom visuals |
| `usemaps=true` | Maps | Geographic data, network topology |
| `usemath=true` | Math rendering | Inline or block LaTeX formulas rendered via KaTeX in web UI |

```bash
# Enable all visual outputs
mini-a useascii=true usevectors=true usecharts=true usemaps=true usemath=true
```

These features instruct the LLM to include visual representations in its responses when appropriate, making outputs more informative and easier to understand at a glance. `usevectors=true` is the convenient bundle for vector-first output because it enables both SVG and diagram guidance together.

---

## Real-Time Progress Messages (`showMessage`)
{: #real-time-progress-messages-showmessage }

When `useutils=true`, the agent can call the `showMessage` utility to display progress updates, status messages, and notifications directly in the console **during** execution — before the final answer.

Five display levels are supported, each with a distinct color and icon: `info` (cyan), `warn` (yellow ⚠️), `error` (red ❌), `success` (green ✅), `debug` (faint 🪳). An optional `title` field prints a bold header above the message.

```bash
mini-a goal="analyze project and report findings" useutils=true
# Agent emits real-time status updates as it works
```
