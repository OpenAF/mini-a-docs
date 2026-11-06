---
layout: page
title: Automate and embed mini-a
permalink: /guides/automation/
section: Guides
section_url: /guides/
description: Run goals in scripts, oJob pipelines, or JavaScript applications.
level: Practical guide
---

## Turn a useful interaction into a repeatable job

Use a direct goal for a single scripted task. Use an **oJob pipeline** when you need input validation, multiple steps, post-processing, or scheduling. Embed the JavaScript library when your application owns the surrounding control flow.

```bash
mini-a knowledge=README.md goal="Summarize the project in three bullets." format=md outfile=summary.md
```

This writes the final answer to `summary.md`. Your script should inspect the result and handle errors; a model-generated answer is not itself a deterministic test.

For a pipeline, follow the [oJob agent examples]({{ '/agents/#ojob-based-agents' | relative_url }}). Job arguments and CLI arguments have different entry points: the reference labels where each option applies. For scheduled runs, configure model credentials and output paths in the execution environment, and avoid prompts requiring interactive approval.

The integration examples below cover the library. The [integration interface reference]({{ '/reference/interfaces/' | relative_url }}) links to the pinned request formats and worker contracts.


## Library Integration
{: #library-integration }

mini-a can be used programmatically from JavaScript code and integrated into OpenAF automation workflows.

### JavaScript API
{: #javascript-api }

Load the installed package and call its `MiniA` class from OpenAF JavaScript:

```javascript
loadLib(getOPackPath("mini-a") + "/mini-a.js");
var agent = new MiniA();
var result = agent.start({
  goal: "Describe the purpose of a release checklist in one sentence.",
  useshell: false
});
print(result);
```

Configure `OAF_MODEL` in the process environment first. This is OpenAF JavaScript, not Node.js. The returned final result depends on the requested output format; do not assume a wrapper with an `output` property.

### oJob Workflow Integration
{: #ojob-workflow-integration }

Include the package's `MiniAgent` job and pass the goal under `args`:

```yaml
ojob:
  opacks:
    - mini-a
jobsInclude:
  - mini-a.yaml
todo:
  - Summarize
jobs:
  - name: Summarize
    args:
      goal: "Summarize @README.md in three bullets."
      outfile: summary.md
    to:
      - MiniAgent
```

Run this with `ojob summary.yaml`. See [oJob-based agents]({{ '/agents/#ojob-based-agents' | relative_url }}) for typed inputs, templates, and post-processing.

---

## Custom Tools
{: #custom-tools }

Expose a custom operation through an MCP server, then add that server to `mcp=`. This keeps the tool's argument schema, implementation, and transport together.

### JavaScript-backed MCP tools
{: #javascript-tool-definition }

Follow the [MCP authoring guide](https://github.com/OpenAF/mini-a/blob/{{ site.data.reference.revision }}/mcps/CREATING.md) for the supported oJob descriptor and tool schema. Test the server independently, then connect it to mini-a with `usetools=true`. A standalone JavaScript object is not automatically registered as a Mini-a tool.
