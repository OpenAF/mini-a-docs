---
layout: page
title: Manage wikis in Wiki Studio
permalink: /guides/wiki-studio/
section: Guides
section_url: /guides/
description: Browse, edit, import, graph and maintain local knowledge wikis in a separate browser application.
---

## Start with a local wiki

Wiki Studio is a separate browser application for managing knowledge bases. You can browse, edit Markdown, search, export structural graphs and preview maintenance without a model. Configure `OAF_MODEL` only when you want model-backed imports, semantic enrichment, dreams or test conversations.

Create a dedicated parent directory for wikis and a separate directory for Studio state. Run the job from your Mini-A installation, or use its absolute path:

```sh
mkdir -p /private/tmp/studio-demo/wikis
ojob /path/to/mini-a/mini-a-wiki-studio.yaml \
  onport=8890 studiohome=/private/tmp/studio-demo/state \
  studioallowroots='["/private/tmp/studio-demo/wikis"]'
```

Open `http://127.0.0.1:8890`. Studio prints a process-scoped access token at startup. A trusted `STUDIO_TOKEN` environment variable with at least 32 high-entropy characters gives a stable token. Keep it out of arguments and bookmarks. Use `openbrowser=false` to disable automatic browser opening. The browser keeps authentication in memory; reloading requires signing in again.

Studio supports local filesystem wikis and a single operator. It binds to loopback only; remote-origin/proxy configuration is unavailable. Wiki roots must be canonical absolute paths below `studioallowroots`, outside Studio state, and must not overlap other registrations. On macOS use `/private/tmp` rather than its `/tmp` alias. Unsupported remote backends and mounts are disabled.

## Add a wiki and read its pages

1. Choose **Add Wiki** and use **Browse…** to select an existing folder beneath an allowed root, or propose a new folder. Nothing is created until you add it; new wikis require read/write access.
2. Open the wiki. **Pages** shows an expandable folder tree, reading preview, search, frontmatter and backlinks. Resize the tree divider to fit your workspace.
3. Choose **Edit** for raw Markdown. Saves check the revision; a conflict preserves your draft for comparison. Frontmatter comments and newline style survive saves. The preview is deliberately limited: HTML is text, images are not embedded, and it is not a full Markdown renderer.
4. Use **Overview**, **Import**, **Maintenance**, **Activity** and **Settings** for the remaining tasks. **Change root** re-points a registration at an existing folder without moving files. Unregistering keeps wiki data.

Search can use **Index**, **Graph**, or **Combined** rankings, for one wiki or all registered wikis. Graph search requires an enabled built snapshot. Combined merges ranks rather than comparing raw engine scores. Check coverage warnings before interpreting an empty result. Graph/combined searches stop at 200 ranked pages per wiki; all-wiki searches cover at most 20 wikis.

<figure>
  <img src="{{ '/assets/images/screenshots/s28-wiki-studio-pages.png' | relative_url }}" alt="Wiki Studio Pages view with a folder explorer, selected handbook page and reading preview" loading="lazy">
  <figcaption>Wiki Studio Pages in Chrome, using an isolated illustrative engineering handbook. Captured from main source 70431e3 on November 15, 2026; no model was configured.</figcaption>
</figure>

## Import documents with a preview

Choose a source method, upload or download its content, prepare the revision, then **Preview changes** before **Import into wiki**. Webpage and YouTube methods have adjacent download actions. Local directory/Git-checkout intake requires explicit `studiosourcedirs` entries. Use public demo content first.

The source library retains revisions for later incremental updates. **Ad-hoc import** follows the same preview and import steps but discards the registration and staging after success; failed or abandoned sources stay available for recovery. Deleting a source registration leaves already imported pages in place. Changed options invalidate the preview, and model-backed previews do not guarantee identical later model output. Importing another wiki uses the existing [absorption plan workflow]({{ '/wiki-absorption/' | relative_url }}).

**Advanced options** starts closed. Open it for file/chunk limits, concurrency, model call/token budgets and workflow-specific defaults. **Save defaults for this wiki** persists tuning, not credentials, approvals or source choices. Force reprocessing remains a per-run choice.

<figure>
  <img src="{{ '/assets/images/screenshots/s29-wiki-studio-import.png' | relative_url }}" alt="Wiki Studio Add source form showing source method, ad-hoc import, source name and file upload controls" loading="lazy">
  <figcaption>The guided Add source form, before selecting any files. Same isolated model-free demo; this capture demonstrates the form, not a completed import.</figcaption>
</figure>

## Build graphs and test retrieval

Open Graph from the Pages toolbar to inspect relationships or download offline HTML. A stored snapshot is labelled a knowledge graph; without one the exporter scans Markdown links. Snapshot presence alone does not establish freshness or semantic enrichment. Use [graph builds]({{ '/advanced/wiki-maintenance/#graph-builds' | relative_url }}) to choose structural extraction, deterministic semantic extraction, or bounded model help.

**Test in Mini-A Web** launches a separate test conversation. It requires configured models; changed launch limits require stopping the old test server first. The graph HTML and page list remain useful without models.

## Organize and recover safely

Mark pages or folders, then move or delete the selection after reviewing its preview. Recursive folder operations include attachments, nested and empty directories. Moves reject existing destinations and update links and ownership. Deletion requires an explicit confirmation and leaves incoming links for lint to report. See [folder transactions]({{ '/advanced/wiki-maintenance/#folder-transactions-and-recovery' | relative_url }}).

**Activity** identifies queued/running work and provides cancellation, processing logs and results. Cancellation stops new work; model calls already in flight may finish. Snapshots, restore and pending recovery are under **Maintenance**. Restore rolls back the whole wiki, so review its snapshot and confirmation carefully. History/snapshot cleanup offers previews and protects recovery resources; it does not remove wiki pages.

Keep `studiohome` and verified recovery snapshots until pending operations are resolved. Stop Studio and drain workers before upgrading, then restart and reopen the browser. Shared old/new workers can use incompatible locks. The [pinned Studio manual](https://github.com/OpenAF/mini-a/blob/{{ site.data.reference.revision }}/docs/WIKI-STUDIO.md) includes migration details, HTTP API examples and limits.
