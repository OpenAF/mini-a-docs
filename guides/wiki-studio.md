---
layout: page
title: Manage wikis in Wiki Studio
permalink: /guides/wiki-studio/
section: Guides
section_url: /guides/
description: Browse, edit, import, graph and maintain local knowledge wikis in a separate browser application.
---

## Start with a local wiki

Wiki Studio is a browser application for managing local Markdown wikis. You can edit pages, search, import text, build structural graphs and preview maintenance without a model. After signing in, expand **Model availability** to see which settings enable image descriptions, model-assisted processing and test conversations. Restart Studio after changing those settings.

Create a dedicated parent directory for wikis and a separate directory for Studio state. Run the job from your Mini-A installation, or use its absolute path:

```sh
mkdir -p /private/tmp/studio-demo/wikis
ojob /path/to/mini-a/mini-a-wiki-studio.yaml \
  onport=8890 studiohome=/private/tmp/studio-demo/state \
  studioallowroots='["/private/tmp/studio-demo/wikis"]'
```

See [Wiki Studio startup options]({{ '/reference/evaluation-and-launchers/#param-studioallowroots' | relative_url }}) for allowed directories, upload limits and listener settings.

Open `http://127.0.0.1:8890`. Studio prints a process-scoped access token at startup. A trusted `STUDIO_TOKEN` environment variable with at least 32 high-entropy characters gives a stable token. Keep it out of arguments and bookmarks. Use `openbrowser=false` to disable automatic browser opening. The browser keeps authentication in memory; reloading requires signing in again.

Studio serves one operator and binds to `127.0.0.1` by default. Each registered wiki needs its own local directory beneath an allowed root, outside Studio state and other registered wikis. Use the canonical path, such as `/private/tmp` on macOS.

In Docker, mount a parent folder at `/data`, pass `studioallowroots='["/data"]' studiohost=0.0.0.0 openbrowser=false` to the job and publish the port with `-p 127.0.0.1:8890:8890`. Open `http://localhost:8890` on the host. If the published hostname, scheme or port differs, set `studioorigin` to the exact browser origin. A TLS proxy must preserve the Host header. Keep the plain HTTP listener private because the token grants administrative access.

## Add a wiki and read its pages

1. Choose **Add Wiki** and use **Browse…** to select an existing folder beneath an allowed root, or propose a new folder. Nothing is created until you add it; new wikis require read/write access.
2. Open the wiki. **Pages** opens the last page you viewed in the session, or the root index when available. On desktop the Explorer stays beside the reader. On a phone, **Back to pages** restores the tree and your search.
3. Choose **Edit** for raw Markdown. Saves check the revision; a conflict preserves your draft for comparison. Frontmatter comments and newline style survive saves. The preview is deliberately limited: HTML is text, images are not embedded, and it is not a full Markdown renderer.
4. Open **Page actions** to move, rename or delete the current page. To repair a registration whose folder moved, use **Change root** on the initial wiki list. You can also unregister it there and keep the files on disk.

In **Pages**, choose **Index**, **Graph** or **Combined** beside the search box. To include all registered wikis, change **Search in** under **Advanced options**. Graph search needs an enabled graph and a built snapshot. Combined merges the two rankings. Check coverage warnings before interpreting an empty result. Graph and combined searches return up to 200 ranked pages per wiki, and all-wiki searches cover up to 20 wikis.

<figure>
  <a href="{{ '/assets/images/screenshots/s28-wiki-studio-pages.png' | relative_url }}"><img src="{{ '/assets/images/screenshots/s28-wiki-studio-pages.png' | relative_url }}" alt="The Team Handbook index beside the page explorer, with Search mode and Browse wiki in the toolbar" loading="lazy" width="1280" height="775"></a>
  <figcaption>Use the Explorer or the links in the Team Handbook index to open a page. Use Browse wiki to open the reader in a separate tab.</figcaption>
</figure>

Choose **Browse wiki** to read the wiki in a separate tab. Follow folders and breadcrumbs from `/browse`, or link directly to `/browse?wiki=<id>`. Set `studiobrowseuri` to change the route. Opening a link directly or reloading it requires the Studio token.

For work across several pages, mark files or folders and select **Work with pages…**. Compare two folders to identify additions, edits and moves, build a linked folder index, or review identical pages and choose which copy to keep. **Consolidate pages** uses the main model to draft a new page with links to the originals. Review the draft before saving or archiving anything.

## Import documents with a preview

Choose a source method, upload or download its content, prepare the revision, then **Preview changes** before **Import into wiki**. Webpage and YouTube methods have adjacent download actions. Local directory/Git-checkout intake requires explicit `studiosourcedirs` entries. Use public demo content first.

The source library retains revisions for later incremental updates. **Ad-hoc import** follows the same preview and import steps but discards the registration and staging after success; failed or abandoned sources stay available for recovery. Deleting a source registration leaves already imported pages in place. Changed options invalidate the preview, and model-backed previews do not guarantee identical later model output. Importing another wiki uses the existing [absorption plan workflow]({{ '/wiki-absorption/' | relative_url }}).

**Advanced options** starts closed. Open it for file/chunk limits, concurrency, model call/token budgets and workflow-specific defaults. **Save defaults for this wiki** persists tuning, not credentials, approvals or source choices. Force reprocessing remains a per-run choice.

<figure>
  <a href="{{ '/assets/images/screenshots/s29-wiki-studio-import.png' | relative_url }}"><img src="{{ '/assets/images/screenshots/s29-wiki-studio-import.png' | relative_url }}" alt="Wiki Studio import preview with the Folder indexes policy, proposed page paths and Import into wiki button" loading="lazy" width="1050" height="915"></a>
  <figcaption>Review the proposed pages before you import. In this example, Studio preserves the supplied folder index and its links.</figcaption>
</figure>

For HTML pages imported by URL, Studio uses the Tika oPack (20261217 or newer) when available and falls back to basic text conversion. Plain text and Markdown pass through unchanged.

### Import a large Office document

Upload Word, Excel or PowerPoint files up to **128 MiB per file** by default. Other files, including PDF and RTF, default to **8 MiB each**. The default batch limit is **256 MiB**, and a ZIP upload has its own **20 MiB** archive limit. Office, RTF and PDF extraction uses the Tika oPack on the Studio server. Scanned PDFs need a separate OCR step.

New Studio imports group the whole Office document by default. In **Preview and import → Choose Office content…**, select worksheets, Word headings or slide ranges to create searchable groups. Studio remembers the selection for later imports. Review positional selections when a document changes. The structured reader needs Java 17 or newer and Tika oPack version 20261130 or newer. Selecting dividers requires version 20261201 or newer. For printed Word page ranges, configure a local LibreOffice Writer image with `STUDIO_OFFICE_RENDER_IMAGE`, then use **Rendered pages** to check pagination. Run `opack update Tika` if Studio reports the reader missing.

<figure>
  <a href="{{ '/assets/images/screenshots/wiki-studio-office-content.png' | relative_url }}"><img src="{{ '/assets/images/screenshots/wiki-studio-office-content.png' | relative_url }}" alt="Office content picker for Quarterly plan.xlsx with Budget selected and Schedule cleared" loading="lazy" width="1050" height="670"></a>
  <figcaption>Select the worksheets you want, then choose Preview changes to review the resulting wiki pages.</figcaption>
</figure>

Studio defaults to **Normalize** when there is no main model. If a mixed upload includes images that need a vision model, review the skipped files and choose **Import eligible files**. Studio keeps a partially imported ad-hoc source available to retry. Clear **File size override (bytes)** to inherit the server's per-format limits. Operators can change the ceilings with `studiomaxsourcebytes`, `studiomaxofficesourcebytes`, `studiomaxbatchbytes` and `studiomaxstagebytes`. An explicit general per-file ceiling also applies to Office unless an Office-specific ceiling is set.

### Import an MCP tool result

1. Start Studio with a connection such as `mcp='(id:math,type:ojob,options:(job:mcps/mcp-math.yaml))'`, or enable a plugin that supplies one. Use a stable connection ID if you plan to refresh the source.
2. In **Import → Add source**, select **MCP tool call**, name the source and choose the connection and tool. Fill in required arguments and tick **Include** for each optional value to send. **Call tool** executes immediately, before the wiki preview. If a call times out, check the connected service before retrying.
3. Keep the whole result or select fields. Selecting fields under a list keeps those fields for every item. **Use this result** stages the displayed Markdown. **Preview changes** and **Import into wiki** reuse that capture. A later library update restores the tool and field selection and asks for fresh arguments.

<figure>
  <img src="{{ '/assets/images/screenshots/wiki-studio-mcp-result.png' | relative_url }}" alt="Studio shows the selected value and isEven fields and previews a two-row Markdown table for the number 42" loading="lazy">
  <figcaption>The math server returned several properties of 42. Only the two checked fields appear in the document that Studio will stage.</figcaption>
</figure>

## Build graphs and test retrieval

Open Graph from the Pages toolbar to inspect relationships or download offline HTML. A stored snapshot is labelled a knowledge graph; without one the exporter scans Markdown links. Snapshot presence alone does not establish freshness or semantic enrichment. Use [graph builds]({{ '/advanced/wiki-maintenance/#graph-builds' | relative_url }}) to choose structural extraction, deterministic semantic extraction, or bounded model help.

Choose a document node in **Pages → Graph** and select **Open page** to read its evidence. **Build or update graph** reveals the build controls. For a graph-wide change, preview the upgrade and inspect meaningful connectivity before starting the [resumable upgrade]({{ '/advanced/wiki-maintenance/#reconcile-and-upgrade-a-graph' | relative_url }}).

For a graph too large to embed, choose **Generate in background** and continue browsing. Return to Graph and choose **Open graph** for the interactive viewer or **Download HTML** for a standalone copy. The browser computes the layout on opening. Studio reuses matching exports and keeps up to three recent exports of each kind per wiki. If either the snapshot or output exceeds 64 MiB, use `ojob utils/wikiGraph.yaml` from the Mini-A checkout.

**Overview → Open wiki test in new tab** starts a separate Mini-A Web conversation with the selected wiki read-only. It requires `OAF_MODEL`. **Enable Advanced view** opts in to trusted console controls for that test.

## Organize and recover safely

In **Maintenance → Dream tasks**, select **Preserve existing pages** for this visit. **Save as wiki default** also applies the [Dream write policy]({{ '/advanced/wiki-maintenance/#preserve-existing-pages' | relative_url }}) to future console and CLI runs. Queued jobs keep the policy selected when they were submitted.

Mark pages or folders, then move or delete the selection after reviewing its preview. Recursive folder operations include attachments, nested and empty directories. Moves reject existing destinations and update links and ownership. Deletion requires an explicit confirmation and leaves incoming links for lint to report. See [folder transactions]({{ '/advanced/wiki-maintenance/#folder-transactions-and-recovery' | relative_url }}).

Snapshots allow 1 GiB of uncompressed hidden wiki files by default, including graph state and indexes. If Studio reports a higher total, set `studiomaxbackupinternalbytes` to cover it before creating, verifying or restoring a snapshot.

**Activity** identifies queued/running work and provides cancellation, processing logs and results. Cancellation stops new work; model calls already in flight may finish. Snapshots, restore and pending recovery are under **Maintenance**. Restore rolls back the whole wiki, so review its snapshot and confirmation carefully. History/snapshot cleanup offers previews and protects recovery resources; it does not remove wiki pages.

If a writable console reports `incompatible-generation` after a Studio import, run `/wiki context` to inspect the differing fields. Studio and its workers inherit the published lexical settings unless you explicitly set `OAF_MINI_A_WIKI_LEXICAL`. To change the published settings, run `/wiki reindex` from a writable console configured for the intended analysis.

Keep `studiohome` and verified recovery snapshots until pending operations are resolved. Stop Studio and drain workers before upgrading, then restart and reopen the browser. Shared old/new workers can use incompatible locks. The [pinned Studio manual](https://github.com/OpenAF/mini-a/blob/{{ site.data.reference.revision }}/docs/WIKI-STUDIO.md) includes migration details, HTTP API examples and limits.
