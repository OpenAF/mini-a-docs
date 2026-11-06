---
layout: page
title: Run your first task
permalink: /getting-started/
section: Start here
section_url: /getting-started/
description: Install mini-a, connect one model, and turn a small document into a useful
  answer.
level: Start here
next:
  title: Give your agent tools
  url: /guides/tools/
---

## Before you start
{: #prerequisites }

You need a terminal, [OpenAF](https://openaf.io), and access to one language model. OpenAF is the runtime that runs mini-a. You can use a hosted provider with an API key or a local model through Ollama.

Prefer a container? Follow the [Docker quickstart]({{ '/guides/docker/' | relative_url }}). Prefer a browser? Complete installation and model setup below, then open the [Web interface]({{ '/guides/web/' | relative_url }}).

## Install mini-a
{: #installation }

If OpenAF is not installed, use the [official installation instructions](https://openaf.io). Then run:

```bash
opack install mini-a
opack exec mini-a -h
```

The second command should print help. `opack` is OpenAF's package manager; `exec mini-a` starts this package.

For shorter commands in your current Bash or Zsh terminal:

```bash
alias mini-a='opack exec mini-a'
```

The examples below use that alias. You can always replace `mini-a` with `opack exec mini-a`. To keep the alias between sessions, add it to your shell configuration.

## Connect one model
{: #model-configuration }

Set `OAF_MODEL` in the same terminal. For example, with a hosted OpenAI-compatible configuration:

```bash
export OAF_MODEL="(type: openai, model: gpt-5-mini, key: 'YOUR_API_KEY')"
```

Replace the placeholder key and choose a model available in your account. This configuration stays in your terminal environment; do not put real credentials in files you share.

For a local Ollama model, start Ollama, pull your chosen model, and use:

```bash
export OAF_MODEL="(type: ollama, model: 'llama3', url: 'http://localhost:11434')"
```

Use **one** of these configurations. See [model configuration]({{ '/guides/models/' | relative_url }}) for other providers and the model manager. Extra model roles are optional.

## Run your first task
{: #your-first-run }

```bash
mini-a goal="Explain what a Markdown file is in one sentence."
```

Expect a short answer followed by the command returning. If you get a connection, authentication, or model-not-found error, fix the model configuration before adding tools.

## Summarize a file and save the answer
{: #file-inclusion }

Download [sample notes]({{ '/assets/examples/notes.md' | relative_url }}) into your current directory as `notes.md`, or create the file with this content:

```text
# Release notes
The documentation is ready for review.
Check installation instructions on a clean environment.
Publish only after the examples pass.
```

Now run:

```bash
mini-a knowledge=notes.md goal="Summarize the supplied notes in three bullets." \
  format=md outfile=summary.md
```

`knowledge=notes.md` loads the file as context before the model runs. In an interactive console prompt, you can also include files with `@notes.md`. `outfile` saves the final answer. Open `summary.md`: it should reflect the review, installation check, and publication condition in the sample. The exact wording will vary.

This task does not require shell execution or another MCP server. If the file is missing, check your working directory and spelling.

## Ask a follow-up
{: #console-interactive }

```bash
mini-a
```

Type a goal at the prompt, then a follow-up question. Type `/help` for commands, `/save answer.md` to save the last answer, and `/exit` to leave. See [console sessions]({{ '/guides/console/' | relative_url }}) for history and resuming work.

## Use the browser instead
{: #web-ui }

```bash
mini-a onport=8080 webadvanced=true usestream=true
```

Open the authenticated URL printed at startup. It may open automatically. You can chat in Simple mode and select Advanced when you need settings or diagnostic panels. The generated access token changes after restart; use the current URL. See the [Web guide]({{ '/guides/web/' | relative_url }}).

## Choose your next step
{: #next-steps }

- [Connect a tool]({{ '/guides/tools/' | relative_url }}) to inspect files or call a service.
- [Reuse an assistant]({{ '/guides/customize/' | relative_url }}) so you do not repeat its setup.
- [Search your documents]({{ '/guides/wiki/' | relative_url }}) with a knowledge wiki.
- [Browse the Toolkit](https://tk.mini-a.ai/) for ready-to-adapt examples.

## Common issues

| Problem | What to do |
|---|---|
| `opack` is not found | Finish OpenAF installation and check the terminal's `PATH` |
| `mini-a` is not found | Define the alias or use `opack exec mini-a` |
| Model configuration is missing | Export `OAF_MODEL` in the same terminal |
| Invalid key or unavailable model | Check the provider's response and your model identifier |
| A file cannot be read | Check the current directory and the file path |

For more help, use [Troubleshooting]({{ '/guides/troubleshooting/' | relative_url }}) or the [FAQ]({{ '/faq/' | relative_url }}).

<details class="compatibility-links"><summary>More setup references</summary>
<p id="model-manager"><a href="{{ '/guides/models/' | relative_url }}">Model Manager</a></p>
<p id="direct-goal"><a href="{{ '/guides/console/' | relative_url }}">Direct Goal</a></p>
<p id="docker-quick-start"><a href="{{ '/guides/docker/' | relative_url }}">Docker Quick Start</a></p>
<p id="console-commands"><a href="{{ '/reference/commands/' | relative_url }}">Console Commands</a></p>
<p id="mode-presets"><a href="{{ '/reference/modes/' | relative_url }}">Mode Presets</a></p>
<p id="cheatsheet"><a href="{{ '/cheatsheet/' | relative_url }}">Cheatsheet</a></p>
</details>
