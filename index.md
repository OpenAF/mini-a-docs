---
layout: home
title: mini-a documentation
permalink: /
---

<section class="home-hero">
  <div>
    <p class="eyebrow">A small agent. A useful next step.</p>
    <h1>Give your model<br>a goal. Let it work.</h1>
    <p class="intro">mini-a connects your chosen AI model to files, tools, and services. Ask it to summarize a document, investigate a problem, or work through a task—from your terminal or browser.</p>
    <div class="home-actions">
      <a class="primary" href="{{ '/getting-started/' | relative_url }}">Run your first task →</a>
      <a href="{{ '/guides/web/' | relative_url }}">Use the Web interface</a>
    </div>
  </div>
  <div class="terminal-demo" id="quick-example">
    <span id="see-it-in-action"></span>
    <div class="terminal-label">ONE MODEL · ONE TASK</div>
    <pre><code>$ mini-a knowledge=notes.md goal="Summarize the notes in three bullets."</code></pre>
    <div class="demo-answer"><p>• The documentation is ready for review.<br>• Check the installation steps.<br>• Publish after the examples pass.</p></div>
    <small>Illustrative input and output. Your answer depends on the file and model.</small>
  </div>
</section>

<section class="home-section" id="features">
  <p class="eyebrow">Choose your next step</p>
  <h2>Start small. Add what your task needs.</h2>
  <div class="doc-cards">
    <div class="doc-card"><h3><a href="{{ '/getting-started/' | relative_url }}">I'm new to mini-a →</a></h3><p>Install it, connect one model, and save your first useful answer. No OpenAF or MCP knowledge required.</p></div>
    <div class="doc-card"><h3><a href="{{ '/guides/' | relative_url }}">I have a task in mind →</a></h3><p>Read documents, connect tools, reuse instructions, or build a searchable wiki.</p></div>
    <div class="doc-card"><h3><a href="{{ '/advanced/' | relative_url }}">I want more control →</a></h3><p>Explore model strategies, delegated work, long conversations, and reliable automation.</p></div>
    <div class="doc-card"><h3><a href="{{ '/reference/' | relative_url }}">I need an exact option →</a></h3><p>Search parameters, defaults, commands, MCP servers, and integration formats.</p></div>
  </div>
</section>

<section class="home-section" markdown="1">
<span id="how-it-works"></span>
<p class="eyebrow">How it works</p>

## A goal, a model, and the right tools

You describe the result. Your model chooses steps. Mini-a runs the tools you enable and returns the answer. Planning, memory, and additional agents are available when the work needs them.

| Start with | Add when useful |
|---|---|
| One model and a question | [Tools]({{ '/guides/tools/' | relative_url }}) to inspect files or call services |
| A conversation | [An agent file]({{ '/agents/' | relative_url }}) to reuse its setup |
| A few documents | [A wiki]({{ '/guides/wiki/' | relative_url }}) to retrieve relevant evidence |
| One task | [Planning and delegation]({{ '/advanced/planning/' | relative_url }}) for larger work |

</section>

<section class="home-section">
  <h2>Build on something that already works.</h2>
  <p>The companion Toolkit has reusable agents, slash commands, skills, and hooks. The docs explain how they work; the Toolkit gives you examples to adapt.</p>
  <div class="home-actions"><a href="https://tk.mini-a.ai/">Browse the Toolkit ↗</a><a href="{{ '/whats-new/' | relative_url }}">What's new</a></div>
</section>
