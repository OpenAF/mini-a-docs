---
layout: page
title: Evaluation and launchers
permalink: /reference/evaluation-and-launchers/
section: Reference
section_url: /reference/
description: Types, defaults, behavior, and applicable entry points.
parameter_group: evaluation-and-launchers
---

Options in this group use the same names as Mini-A help. **Unset** means the entry point leaves the value unspecified; the description explains conditional behavior. Explicit CLI arguments override agent-file settings and mode defaults.

Start with the [related guide]({{ '/advanced/reliability/' | relative_url }}) for a worked example.

{% include parameter-group.html group=page.parameter_group %}


## Configuration recipes

## 2a. Durable Runs, Policy, and Evaluation
{: #a-durable-runs-policy-and-evaluation }

Option definitions: [`durable`]({{ '/reference/session/#param-durable' | relative_url }}), [`runid`]({{ '/reference/session/#param-runid' | relative_url }}), [`resumerun`]({{ '/reference/session/#param-resumerun' | relative_url }}), [`runstatus`]({{ '/reference/session/#param-runstatus' | relative_url }}), [`runroot`]({{ '/reference/session/#param-runroot' | relative_url }}), [`capabilityselection`]({{ '/reference/tools-and-permissions/#param-capabilityselection' | relative_url }}), [`capabilitylimit`]({{ '/reference/tools-and-permissions/#param-capabilitylimit' | relative_url }}), [`policy`]({{ '/reference/tools-and-permissions/#param-policy' | relative_url }}), [`policyfile`]({{ '/reference/tools-and-permissions/#param-policyfile' | relative_url }}), [`eval`]({{ '/reference/evaluation-and-launchers/#param-eval' | relative_url }}), [`evalfile`]({{ '/reference/evaluation-and-launchers/#param-evalfile' | relative_url }}), [`evalout`]({{ '/reference/evaluation-and-launchers/#param-evalout' | relative_url }}), [`evalbaseline`]({{ '/reference/evaluation-and-launchers/#param-evalbaseline' | relative_url }}), [`evalwritebaseline`]({{ '/reference/evaluation-and-launchers/#param-evalwritebaseline' | relative_url }}).

The default policy is allow-all. Supported initial rules are `shell: deny`, `delegation: deny`, `mcp: deny`, `wiki: (write: deny)`, `filesystem: (write: deny)`, `deniedTools: [...]`, and `network: (allowDomains: [...])`. See [Advanced]({{ '/advanced' | relative_url }}) for [durable runs]({{ '/advanced/reliability/#durable-runs-and-traces' | relative_url }}), [capability selection and policies]({{ '/advanced/reliability/#capability-selection-and-policies' | relative_url }}), and [evaluation suites]({{ '/advanced/reliability/#evaluation-suites' | relative_url }}).



---

## Advanced Topics
{: #advanced-topics }

For power-user configuration, deployment patterns, and provider-specific guides, see the **[Advanced]({{ '/advanced' | relative_url }})** page. Topics covered:

- Dual-model setup and advisor strategy mode
- MCP advanced options — proxy, dynamic discovery, lazy loading
- Custom slash commands, skills, and hooks
- Performance tuning and context management
- Shell sandboxing — OS-level (`usesandbox`), Docker, Podman, Apple container CLI
- Delegation and dynamic worker registration (including Kubernetes HPA patterns)
- Dreams (sleep pass) — LLM-powered memory and wiki consolidation
- JavaScript and oJob library integration
- Debugging techniques and provider-specific guides (AWS Bedrock, GitHub Models, Ollama)
