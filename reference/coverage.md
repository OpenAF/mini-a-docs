---
layout: page
title: Documentation coverage
permalink: /reference/coverage/
section: Reference
section_url: /reference/
description: How this site stays aligned with released main-branch functionality.
---

This site documents the pinned main revision shown in the footer. The development checkout may contain additional features; they are not treated as available until they reach main.

## Capability coverage

{% for feature in site.data.features %}
- [{{ feature.name }}]({{ feature.url | relative_url }})
{% endfor %}

## Public interface inventory

- **{{ site.data.reference.parameters | size }} parameters** from the shared session definitions, console launcher keys, and agent/Web/worker/ingest/absorb/evaluation job help.
- **{{ site.data.reference.commands | size }} console commands**, plus template-printing and wiki lifecycle startup helpers.
- **{{ site.data.reference.modes | size }} mode presets**, with inherited settings recorded.
- **{{ site.data.reference.mcps | size }} bundled MCP server descriptors**.
- **{{ site.data.reference.utilities | size }} wiki utility jobs**, including their own help arguments.
- Environment variables, configuration formats, and integration interfaces have separate references.

## Internal or inactive settings

These source names are deliberately not advertised as usable options:

{% for entry in site.data.reference.excluded %}
- `{{ entry[0] }}`: {{ entry[1] }}
{% endfor %}

## Updating the documentation

The repository's maintenance script extracts the inventory from an explicitly selected source snapshot. Validation checks substantive option records, source fingerprints, canonical destinations, links, preserved legacy anchors, and the rendered search index. A normal site build uses the checked-in inventory and does not access the sibling repository or call a model.

Model examples depend on the providers available to you. Source inspection and isolated demonstrations verify configuration and interface behavior; they do not establish model quality or a fixed cost saving.
