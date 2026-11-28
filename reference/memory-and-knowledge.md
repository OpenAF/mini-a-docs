---
layout: page
title: Memory and knowledge
permalink: /reference/memory-and-knowledge/
section: Reference
section_url: /reference/
description: Types, defaults, behavior, and applicable entry points.
parameter_group: memory-and-knowledge
---

Options in this group use the same names as Mini-A help. **Unset** means the entry point leaves the value unspecified; the description explains conditional behavior. Explicit CLI arguments override agent-file settings and mode defaults.

Start with the [related guide]({{ '/guides/wiki/' | relative_url }}) for a worked example.

{% include parameter-group.html group=page.parameter_group %}


## Configuration recipes

## 10b. Working Memory
{: #b-working-memory }

Enable a structured, scoped working memory subsystem that the agent maintains automatically across tool calls, runs, and sessions. Working memory prevents context window bloat while preserving key learnings, decisions, and evidence.

Option definitions: [`usememory`]({{ '/reference/memory-and-knowledge/#param-usememory' | relative_url }}), [`memoryuser`]({{ '/reference/memory-and-knowledge/#param-memoryuser' | relative_url }}), [`memoryusersession`]({{ '/reference/memory-and-knowledge/#param-memoryusersession' | relative_url }}), [`memoryscope`]({{ '/reference/memory-and-knowledge/#param-memoryscope' | relative_url }}), [`memorych`]({{ '/reference/memory-and-knowledge/#param-memorych' | relative_url }}), [`memorysessionch`]({{ '/reference/memory-and-knowledge/#param-memorysessionch' | relative_url }}), [`memorysessionid`]({{ '/reference/memory-and-knowledge/#param-memorysessionid' | relative_url }}), [`memorymaxpersection`]({{ '/reference/memory-and-knowledge/#param-memorymaxpersection' | relative_url }}), [`memorymaxentries`]({{ '/reference/memory-and-knowledge/#param-memorymaxentries' | relative_url }}), [`memorycompactevery`]({{ '/reference/memory-and-knowledge/#param-memorycompactevery' | relative_url }}), [`memorydedup`]({{ '/reference/memory-and-knowledge/#param-memorydedup' | relative_url }}), [`memoryartifactttldays`]({{ '/reference/memory-and-knowledge/#param-memoryartifactttldays' | relative_url }}), [`memoryindexttldays`]({{ '/reference/memory-and-knowledge/#param-memoryindexttldays' | relative_url }}), [`memorypromote`]({{ '/reference/memory-and-knowledge/#param-memorypromote' | relative_url }}), [`memorystaledays`]({{ '/reference/memory-and-knowledge/#param-memorystaledays' | relative_url }}), [`memoryinject`]({{ '/reference/memory-and-knowledge/#param-memoryinject' | relative_url }}), [`memoryrelevantcap`]({{ '/reference/memory-and-knowledge/#param-memoryrelevantcap' | relative_url }}), [`usememorywrite`]({{ '/reference/memory-and-knowledge/#param-usememorywrite' | relative_url }}), [`memorywritemax`]({{ '/reference/memory-and-knowledge/#param-memorywritemax' | relative_url }}), [`memorymd`]({{ '/reference/memory-and-knowledge/#param-memorymd' | relative_url }}), [`memorysessionheader`]({{ '/reference/memory-and-knowledge/#param-memorysessionheader' | relative_url }}), [`memoryreflect`]({{ '/reference/memory-and-knowledge/#param-memoryreflect' | relative_url }}), [`memoryreflectmode`]({{ '/reference/memory-and-knowledge/#param-memoryreflectmode' | relative_url }}), [`memoryreflectmodel`]({{ '/reference/memory-and-knowledge/#param-memoryreflectmodel' | relative_url }}).

### Memory Classification (Taxonomy)
{: #memory-classification-taxonomy }

Mini-A exposes one structured working-memory system. The common memory types are implemented by combining that system with different scopes and persistence settings:

| Memory type | What it means in Mini-A | Main parameters |
|-------------|--------------------------|-----------------|
| **Working memory** | The live structured store the agent reads and writes during a run | `usememory`, `memoryinject`, `memorymaxpersection`, `memorymaxentries`, `memorycompactevery`, `memorydedup` |
| **Episodic memory** | Session-scoped state for a specific conversation or run | `memorysessionid`, `memoryscope=session|both`, `memorysessionch` |
| **Semantic memory** | Durable knowledge the agent can reuse across runs | `memorych`, `memorymd=true` for Markdown records, `memoryscope=global|both`, `memorypromote`, `memorystaledays`, `usememorywrite` |
| **Procedural memory** | Instructions and workflow rules that tell Mini-A how to behave | `agent`, `mode`, skills, `AGENTS.md`, prompts (not a dedicated memory store) |

`memoryuser=true` is the convenience preset for both global and session working memory. `memoryusersession=true` is the session-only version.

### Memory Sections
{: #memory-sections }
Memory is categorized into 8 independent, typed sections that the agent manages automatically:
* **`facts`**: Confirmed facts and truths discovered or verified during the run.
* **`evidence`**: Direct observations, statistics, and tool outputs worth remembering.
* **`decisions`**: Architecture or workflow choices made along with their rationale.
* **`risks`**: Tool failures, sub-agent issues, validation warnings, or blockers.
* **`openQuestions`**: Pending questions, gaps in specifications, or follow-up items.
* **`hypotheses`**: Unconfirmed assumptions or candidate approaches being explored.
* **`artifacts`**: Excerpts of generated configs, code blocks, or structured outputs.
* **`summaries`**: Higher-level narrative overviews of completed milestones or phases.

### Convenience Presets
{: #convenience-presets }

To avoid configuring channels manually, use one of the two convenience presets:
1. **`memoryuser=true`**: Ideal for persistent local development. Automatically stores memory databases under `~/.openaf-mini-a/memory-global.json` and `~/.openaf-mini-a/memory-session.json`. At the end of a session, facts, decisions, and summaries are promoted to global memory, and any entry not verified in 30 days is swept.
2. **`memoryusersession=true`**: Ideal for isolated, session-scoped runs where you still want local persistent history on the disk (saved under `~/.openaf-mini-a/memory-session.json`), but no information should leak into the shared global namespace.

### Durable Memory and Context Injection
{: #durable-memory-and-context-injection }

`memory_write` records intentional, typed knowledge rather than ordinary runtime observations. Its required `kind` is one of `preference`, `environment`, `procedure`, `pitfall`, or `reference`; optional `key`, `tags`, and `ttlDays` keep entries stable, searchable, and expiring when appropriate. Writes begin in session scope. Model-authored records only promote to global storage after the same keyed record is independently confirmed in two runs, which prevents a single untrusted tool response from becoming a durable fact.

With memory enabled, `memoryinject=relevant` is the default: Mini-A injects up to `memoryrelevantcap` non-stale, goal-relevant durable records once at run start, while runtime bookkeeping stays out of the prompt. Use `summary` for counts plus on-demand `memory_search`, or `full` to embed all compact entries on every step.

For a reviewable global store, set `memorymd=true` on a global channel:

```bash
mini-a goal="remember validated project conventions" usememory=true \
  memorymd=true \
  memorych="(name: mini_a_global, type: file, options: (file: './agent-memory.json'))" \
  memorysessionch="(name: mini_a_session, type: file, options: (file: '/tmp/mini-a-session.json'))"
```

The channel contains path-keyed Markdown records, including a generated `MEMORY.md` index and one record per entry under section paths. Entry bodies can be hand-edited; malformed front matter is skipped with a warning. Normal compaction also removes evicted records, so raise the memory limits if this store is expected to retain more than the defaults.

### Configuration Examples
{: #configuration-examples }

```yaml
# Inside an agent file frontmatter (my-agent.agent.md)
mini-a:
  usememory: true
  memoryuser: true
  memoryinject: summary
```

```bash
# Running with separate session/global file channels and a custom session namespace
mini-a goal="audit security modules" \
  usememory=true \
  memorych="(name: sec_global, type: file, options: (file: '/var/data/global-sec.json'))" \
  memorysessionch="(name: sec_session, type: file, options: (file: '/var/data/session-sec.json'))" \
  memorysessionid="audit-q2-2026"
```



---

## 10c. Wiki Knowledge Base
{: #c-wiki-knowledge-base }

A persistent, shared Markdown wiki that agents read from and write to across sessions. Any agent pointing at the same `wikiroot` (or `wikibucket`) sees the same pages.

New to wikis? Follow [Features → Quickstart: hydrate, sleep and query a wiki]({{ '/guides/wiki/#quickstart-hydrate-sleep-and-query-a-wiki' | relative_url }}) to build and query one in three commands.

Option definitions: [`wikihydrate`]({{ '/reference/memory-and-knowledge/#param-wikihydrate' | relative_url }}), [`wikidream`]({{ '/reference/memory-and-knowledge/#param-wikidream' | relative_url }}), [`wikiquery`]({{ '/reference/memory-and-knowledge/#param-wikiquery' | relative_url }}), [`wikiman`]({{ '/reference/memory-and-knowledge/#param-wikiman' | relative_url }}), [`wikitarget`]({{ '/reference/memory-and-knowledge/#param-wikitarget' | relative_url }}), [`usewiki`]({{ '/reference/memory-and-knowledge/#param-usewiki' | relative_url }}), [`wikiaccess`]({{ '/reference/memory-and-knowledge/#param-wikiaccess' | relative_url }}), [`wikibackend`]({{ '/reference/memory-and-knowledge/#param-wikibackend' | relative_url }}), [`wikiroot`]({{ '/reference/memory-and-knowledge/#param-wikiroot' | relative_url }}), [`wikibucket`]({{ '/reference/memory-and-knowledge/#param-wikibucket' | relative_url }}), [`wikiprefix`]({{ '/reference/memory-and-knowledge/#param-wikiprefix' | relative_url }}), [`wikiurl`]({{ '/reference/memory-and-knowledge/#param-wikiurl' | relative_url }}), [`wikiaccesskey`]({{ '/reference/memory-and-knowledge/#param-wikiaccesskey' | relative_url }}), [`wikisecret`]({{ '/reference/memory-and-knowledge/#param-wikisecret' | relative_url }}), [`wikiregion`]({{ '/reference/memory-and-knowledge/#param-wikiregion' | relative_url }}), [`wikiuseversion1`]({{ '/reference/memory-and-knowledge/#param-wikiuseversion1' | relative_url }}), [`wikiignorecertcheck`]({{ '/reference/memory-and-knowledge/#param-wikiignorecertcheck' | relative_url }}), [`wikiindexdir`]({{ '/reference/memory-and-knowledge/#param-wikiindexdir' | relative_url }}), [`wikis3artifactprefix`]({{ '/reference/memory-and-knowledge/#param-wikis3artifactprefix' | relative_url }}), [`s3artifactbundle`]({{ '/reference/memory-and-knowledge/#param-s3artifactbundle' | relative_url }}), [`wikihttpindexurl`]({{ '/reference/memory-and-knowledge/#param-wikihttpindexurl' | relative_url }}), [`wikihttptimeout`]({{ '/reference/memory-and-knowledge/#param-wikihttptimeout' | relative_url }}), [`wikiartifactrefreshsecs`]({{ '/reference/memory-and-knowledge/#param-wikiartifactrefreshsecs' | relative_url }}), [`wikilexical`]({{ '/reference/memory-and-knowledge/#param-wikilexical' | relative_url }}), [`wikimetacache`]({{ '/reference/memory-and-knowledge/#param-wikimetacache' | relative_url }}), [`wikilintstaleddays`]({{ '/reference/memory-and-knowledge/#param-wikilintstaleddays' | relative_url }}), [`wikimounts`]({{ '/reference/memory-and-knowledge/#param-wikimounts' | relative_url }}), [`wikiretrievalv2`]({{ '/reference/memory-and-knowledge/#param-wikiretrievalv2' | relative_url }}), [`wikiretrievalconfig`]({{ '/reference/memory-and-knowledge/#param-wikiretrievalconfig' | relative_url }}), [`wikitelemetry`]({{ '/reference/memory-and-knowledge/#param-wikitelemetry' | relative_url }}).

When a new empty wiki is opened with `wikiaccess=rw`, Mini-A bootstraps three starter pages: `AGENTS.md` (ingestion workflow and rules), `index.md` (entrypoint/catalog), and `log.md` (append-only journal of every write, delete, and move). `AGENTS.md` and `log.md` are protected and cannot be deleted.

Start each wiki session with `wiki op="context"` for a compact overview (page count, sections, mounts, recent log entries), then use `search` before reading any page.

Wiki operations available to the agent: `context`, `list`, `tree`, `browse`, `read`, `search`, `retrieve`, `backlinks`, `lint`, `write`, `move`, `init`, `reindex`, `mounts`, `attach`, `detach`. `retrieve` returns a bounded, cited evidence packet; see [Features → Wiki retrieval v2]({{ '/guides/wiki/#wiki-retrieval-v2-and-bounded-retrieval' | relative_url }}).
Operations that require `wikiaccess=rw`: `write`, `move`, `init`, `reindex`.
Console commands: `/wiki context`, `/wiki list [prefix]`, `/wiki tree [prefix]`, `/wiki browse [prefix]`, `/wiki read <page.md>`, `/wiki search <query>`, `/wiki backlinks <page.md>`, `/wiki lint`, `/wiki reindex`, `/wiki mounts`, `/wiki attach <name> [backend=fs] [root=path]`, `/wiki detach <name>`.
Use `/stats wiki` to see per-operation counters for the current session.

Archive roots and mounts require `index.md` and pages at the archive entry root. They can be searched and browsed but are never writable; if `usewikigraph=true`, Mini-A can consume an existing embedded `.mini-a-wiki-graph/graph.json` for read-only graph hints without rebuilding it.

Static HTTP wikis are read-only. They fetch pages from `wikiurl`; listing, search, and graph hints use a published `mini-a-wiki-index.zip` containing Lucene state and, optionally, `.mini-a-wiki-graph/graph.json`. Set `wikiartifactrefreshsecs` for long-lived instances that must notice a newly published bundle. After changing `wikilexical`, run `/wiki reindex` on a writable publisher; read-only consumers retain ordinary Lucene retrieval and warn when their index contract does not match.

When nonempty `wikimounts` are configured without a nonblank `wikiroot`, the default filesystem primary becomes an in-memory read-only catalog. Set `wikiroot=.` explicitly to keep persistent primary storage in the current directory. The catalog has no primary serving index or graph and rejects maintenance/writes even with `wikiaccess=rw`.

### Wiki ingestion
{: #wiki-ingestion }

`mini-a-ingest.yaml` turns a documentation folder, local/remote git repository, or web page into wiki pages. Discovery, filtering, chunking, change detection, writing, and finalization are deterministic; distillation and image descriptions use the model.

```bash
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=/tmp/wiki
ojob mini-a-ingest.yaml ingestsource=https://github.com/OpenAF/mini-a wikiroot=/tmp/wiki ingestdryrun=true
```

The interactive equivalent (with `usewiki=true wikiaccess=rw`) is `/ingest <source> [section] [dryrun] [force]`. Sources larger than `ingestmaxfilekb` (default `512`) are skipped rather than truncated; large accepted sources are split at headings (`ingestchunkchars`, default `24000`). Pages include `source`, `source_ref`, `source_hash`, and `ingested` provenance front matter, and unchanged sources are skipped unless `ingestforce=true`.

**Repeated ingestion is a non-destructive upsert.** By default (`ingestprune=false`) a source that disappears is reported and its page is preserved. A versioned manifest (`.mini-a-wiki-state/manifest.json` under the index root) is the authority for what has been applied; the old ledger is read only for conservative migration, with a copy kept at `.mini-a-wiki-ingest/pre-migration.json`. A journal records prepared operations so an interrupted run can be re-run safely.

```bash
# Preview, reconcile, then (only for a confirmed-empty folder) authorize an empty prune
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=./wiki ingestmode=normalize ingestprune=true ingestdryrun=true
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=./wiki ingestmode=normalize ingestprune=true
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=./wiki ingestmode=normalize ingestprune=true ingestallowemptyprune=true
```

Option definitions: [`ingestsource`]({{ '/reference/memory-and-knowledge/#param-ingestsource' | relative_url }}), [`ingesttype`]({{ '/reference/memory-and-knowledge/#param-ingesttype' | relative_url }}), [`ingestsection`]({{ '/reference/memory-and-knowledge/#param-ingestsection' | relative_url }}), [`ingestsourceid`]({{ '/reference/memory-and-knowledge/#param-ingestsourceid' | relative_url }}), [`ingestmode`]({{ '/reference/memory-and-knowledge/#param-ingestmode' | relative_url }}), [`ingestlayout`]({{ '/reference/memory-and-knowledge/#param-ingestlayout' | relative_url }}), [`ingestinclude`]({{ '/reference/memory-and-knowledge/#param-ingestinclude' | relative_url }}), [`ingestexclude`]({{ '/reference/memory-and-knowledge/#param-ingestexclude' | relative_url }}), [`ingestchunkchars`]({{ '/reference/memory-and-knowledge/#param-ingestchunkchars' | relative_url }}), [`ingestmaxfilekb`]({{ '/reference/memory-and-knowledge/#param-ingestmaxfilekb' | relative_url }}), [`ingestconcurrency`]({{ '/reference/memory-and-knowledge/#param-ingestconcurrency' | relative_url }}), [`ingestdryrun`]({{ '/reference/memory-and-knowledge/#param-ingestdryrun' | relative_url }}), [`ingestindependent`]({{ '/reference/memory-and-knowledge/#param-ingestindependent' | relative_url }}), [`ingestforce`]({{ '/reference/memory-and-knowledge/#param-ingestforce' | relative_url }}), [`ingestprune`]({{ '/reference/memory-and-knowledge/#param-ingestprune' | relative_url }}), [`ingestallowemptyprune`]({{ '/reference/memory-and-knowledge/#param-ingestallowemptyprune' | relative_url }}), [`wikiaccess`]({{ '/reference/memory-and-knowledge/#param-wikiaccess' | relative_url }}), [`ingestledger`]({{ '/reference/memory-and-knowledge/#param-ingestledger' | relative_url }}).

Discovery errors, changed filters or size limits, local edits, failed writes, and budget deferrals block prune. Excluded, oversized, empty, or unreadable files that are still present are preserved. Pages that were edited by hand, and legacy pages whose ownership cannot be proven, produce **conflicts** and are never silently overwritten: review and restore the last managed version, or preserve the edited page separately and remove the managed destination with the wiki tools before retrying. Never delete the manifest to bypass ownership protection, and do not run other wiki writers while an ingest runs (ingestion writers on the same local wiki are serialized, but ordinary wiki tools do not take the ingestion lock, and remote backends offer no distributed coordination).

Results report `status` (`complete`, `noop`, `planned`, `partial`, `blocked`, `failed`), `ok`, `sync_complete`, missing sources, blocked prune, conflicts, deferrals, and recovery state. Wrappers exit nonzero when requested work is unsuccessful, and a dry run never claims applied synchronization.

### Ingestion model limits
{: #ingestion-model-limits }

These settings bound distillation estimates (prompt overhead plus estimated output). They don't cap vision extraction or other model activity in a session, and each budget is local to one ingestion run.

Option definitions: [`wikimaxprompttokens`]({{ '/reference/memory-and-knowledge/#param-wikimaxprompttokens' | relative_url }}), [`wikiingestmaxcalls`]({{ '/reference/memory-and-knowledge/#param-wikiingestmaxcalls' | relative_url }}), [`wikillmbudget`]({{ '/reference/memory-and-knowledge/#param-wikillmbudget' | relative_url }}), [`wikiingestbudget`]({{ '/reference/memory-and-knowledge/#param-wikiingestbudget' | relative_url }}), [`wikidreambudget`]({{ '/reference/evaluation-and-launchers/#param-wikidreambudget' | relative_url }}), [`dreamwikimaxaffected`]({{ '/reference/memory-and-knowledge/#param-dreamwikimaxaffected' | relative_url }}).

```bash
# Automatic recovery (default), a hard cap, or recovery disabled
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=./wiki ingestmode=distill
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=./wiki ingestmode=distill wikimaxprompttokens=12000
ojob mini-a-ingest.yaml ingestsource=./docs wikiroot=./wiki ingestmode=distill wikiingestmaxcalls=0
```

If recovery can't finish, ingestion defers the source and keeps its previous page. Successful transformations are checkpointed under `.mini-a-wiki-ingest/transforms/`, so an interrupted run can reuse them. Results expose `verification` and `progress` (`pages_committed`, `manifest_committed`, `local_serving_verified`, `bundle_exported`), and failures include a `diagnostic` with stage, code, retryability and next action. A `serving-verification-failed: invalid-backlink-postings` error carries the first mismatch in `verification.details`.

### Ingestion formats and recovery
{: #ingestion-formats-and-recovery }

For folder layout, rewritten links and interrupted wiki moves, see [source folders and topic organization]({{ "/advanced/wiki-maintenance/#source-folders-and-topic-organization" | relative_url }}). If a configured serving-bundle export fails after ingestion, the run reports failure and retains its journal. Resume or repeat ingestion to retry export without rewriting committed pages.

Folders and repositories accept Markdown, text, HTML, Office documents (DOCX/DOC, XLSX/XLS, PPTX/PPT), RTF, PDF, PNG and JPEG. Passive structured formats supported by the installed oafp, such as JSON, YAML, CSV and NDJSON, are normalized into fenced JSON pages. NDJSON/NDSLON preserve every record; executable and service-query inputs are excluded. Office, RTF and PDF extraction uses Tika; scanned PDFs need OCR, which is disabled. Images use `modelvisual` / `OAF_VISUAL_MODEL`, falling back to a vision-capable main model. Empty or truncated extraction fails the source without publishing a partial page. The CLI ingestion job defaults to 512 KiB per original file (`ingestmaxfilekb`). For Word, Excel and PowerPoint, `officeparts=auto` can write an index and searchable source parts. Set `always` to request parts for a small file or `off` for ordinary extraction. `maxstagebytes` bounds staged output (256 MiB by default). [Wiki Studio]({{ '/guides/wiki-studio/#import-a-large-office-document' | relative_url }}) has separate per-format upload limits.

Use `/ingest` or `/ingest recovery` to inspect pending journals, source/section information, affected pages and exact resume commands:

```text
/ingest recovery resume <id>
/ingest recovery discard <id>
/ingest "/path/New Docs" "New Section" independent
```

Resume replays saved work and finalizes indexes without repeating source distillation. Discard requires typing `discard <id>` and archives the journal; it does not undo applied pages or mark unfinished work synchronized. Independent ingestion preserves pending journals and refuses changes to their reserved pages. Read-only sessions can inspect recovery; resume/discard require write access and are blocked in dry-run. Do not delete journals manually. V2 finalization normally publishes incrementally; an incompatible parser or lexical contract triggers a rebuild from current Markdown, while other publication failures keep recovery pending.

### Wiki absorption
{: #wiki-absorption }

Absorption combines selected knowledge from multiple local filesystem wikis through a saved, reviewable plan. See [Wiki Absorption]({{ '/wiki-absorption' | relative_url }}) for specification examples, apply/resume, conflicts and ownership.

Option definitions: [`absorbop`]({{ '/reference/evaluation-and-launchers/#param-absorbop' | relative_url }}), [`absorbspec`]({{ '/reference/evaluation-and-launchers/#param-absorbspec' | relative_url }}), [`absorbplan`]({{ '/reference/evaluation-and-launchers/#param-absorbplan' | relative_url }}), [`absorboutput`]({{ '/reference/memory-and-knowledge/#param-absorboutput' | relative_url }}), [`wikiaccess`]({{ '/reference/memory-and-knowledge/#param-wikiaccess' | relative_url }}), [`absorbmaxpages`]({{ '/reference/memory-and-knowledge/#param-absorbmaxpages' | relative_url }}), [`absorbmaxtokens`]({{ '/reference/memory-and-knowledge/#param-absorbmaxtokens' | relative_url }}).

### Wiki retrieval v2
{: #wiki-retrieval-v2 }

After 32 incremental generations, the next update rebuilds the serving base automatically (`updateWork.automaticCompaction=true`), including ingestion finalization. That update pays the full rebuild cost. Failed publication staging and incomplete abandoned staging are cleaned up; complete older generations can still require offline compaction. Read-only readers never reclaim storage.

`wikiretrievalv2=true` (the default) switches search, `retrieve`, and `assembleContext` to the shared passage engine described under [Features → Wiki retrieval v2]({{ '/guides/wiki/#wiki-retrieval-v2-and-bounded-retrieval' | relative_url }}). Build its serving generation explicitly with `dreamwikimode=reindex`, `/wiki reindex`, the `mcp-wiki-ops` `reindex` tool, or `MiniAWikiManager.reindex()`. Readers use the same flag and never build on their own.

| `wikiretrievalconfig` key | Default | Bound |
|---------------------------|--------:|-------|
| `readPolicy` | `auto` | Read-only readers adopt published index analysis; `strict` requires configured analysis to match. Writable builds always use configured settings |
| `passageChars` | `1400` | 64–16000 UTF-16 units; soft structural target |
| `cacheBytes` | `8388608` | Shared payload cache; at most 268435456 bytes per manager |
| `maxArtifactBytes` / `maxArtifactFiles` | `268435456` / `100000` | Expanded generation caps (at most 2147483647 bytes / 1000000 files) |
| `maxMillis` | `15000` | Request deadline, at most 120000 ms |
| `linkImmutableFiles` | `true` | Reuse immutable index files through hard links; `false` forces copies |
| `sharedBlockStore` | `false` | Opt-in local immutable block store |
| `telemetryFlushQueries` / `telemetryRetentionDays` | `16` / `30` | Aggregate flush batch (at most 1000) and retention (at most 365 days) |
| `telemetrySampleQueries` | `false` | Opt in to at most 64 zero-result query samples of at most 256 characters each |
| `bundlePath` | - | Trusted local ZIP destination for streaming export after publication |

Read-only `readPolicy=auto` adopts each generation's language/analyzer, accent folding, shingles and character n-gram settings, including sizes. Synonyms, query expansion, relevance feedback and resource budgets remain reader-controlled. Mounts inherit the retrieval configuration unless they supply their own `wikiretrievalconfig` object. Integrity, parser/format and Lucene compatibility checks still apply; auto adoption does not repair an unsupported generation. `context().retrieval.analysis` reports the policy, generation, effective settings and differing fields. Strict mismatches return `incompatible-generation`.

Search without a `wiki` selector includes the primary and all mounts. V2 sources share one request budget and global ranking; mixed V1/V2 selections keep their source engines and merge results before the display limit. Trusted search accepts `maxQueries`, `maxCandidates`, `maxInspected`, `maxMillis`, and `maxBytes`. Check source coverage and warnings before treating an empty or partial result as absence. See [Features → Wiki retrieval]({{ '/guides/wiki/#wiki-retrieval-v2-and-bounded-retrieval' | relative_url }}).


#### Published analysis and source reads
{: #published-analysis-and-source-reads }

Read-only V2 readers default to `wikiretrievalconfig='(readPolicy: auto)'`: each mount adopts its published generation's index analysis settings. Synonyms, query expansion, relevance feedback and budgets stay reader-controlled. `readPolicy: strict` requires a match and reports `incompatible-generation` with differing fields. Writable builds still use configured settings and need explicit reindexing to change the contract.

`wiki op="context"` exposes `retrieval.analysis`; search/retrieve source diagnostics include policy, generation, source (`generation` or `configured`), effective settings and `differingFields`. Tight output budgets can report `analysisOmitted: "output-budget"`; use context for the full analysis. Native agent search supplies at most five compact candidates in a 4,000-character envelope, preserving partial-coverage warnings. Partial coverage cannot establish absence.

Control pages (`AGENTS.md`, `index.md`, `log.md`, including section-local copies) stay excluded from passage search. Explicit open/navigate/read/grep uses bounded source reads with section/range selection, mount routing and revision-checked continuations. Ordinary content pages still need valid V2 serving bindings; corrupt artifacts remain errors. `page-metadata-binding-failure` reports the page and differing outline/metadata/title/description field names without exposing values; use an explicit writable reindex.

### Wiki Knowledge Graph
{: #wiki-knowledge-graph }

An optional knowledge-graph layer built on top of the wiki's pages. When enabled, `wiki search` transparently appends related-page hints, and the graph can be queried directly via the `/graph` console command or `mcp-wiki-ops`'s `graph_build`/`graph_falkor` tools.

Option definitions: [`usewikigraph`]({{ '/reference/memory-and-knowledge/#param-usewikigraph' | relative_url }}), [`wikigraphsemantic`]({{ '/reference/memory-and-knowledge/#param-wikigraphsemantic' | relative_url }}), [`wikigraphcommunity`]({{ '/reference/memory-and-knowledge/#param-wikigraphcommunity' | relative_url }}), [`wikigraphsearchhints`]({{ '/reference/memory-and-knowledge/#param-wikigraphsearchhints' | relative_url }}), [`wikigraphmounts`]({{ '/reference/memory-and-knowledge/#param-wikigraphmounts' | relative_url }}), [`wikigraphhintcap`]({{ '/reference/memory-and-knowledge/#param-wikigraphhintcap' | relative_url }}), [`wikimountgraphttlms`]({{ '/reference/memory-and-knowledge/#param-wikimountgraphttlms' | relative_url }}), [`wikigraphcross`]({{ '/reference/memory-and-knowledge/#param-wikigraphcross' | relative_url }}), [`wikigraphcrossjoin`]({{ '/reference/memory-and-knowledge/#param-wikigraphcrossjoin' | relative_url }}), [`wikigraphcrosscap`]({{ '/reference/memory-and-knowledge/#param-wikigraphcrosscap' | relative_url }}), [`wikigraphcrossdepth`]({{ '/reference/memory-and-knowledge/#param-wikigraphcrossdepth' | relative_url }}), [`wikigraphcrossmaxdf`]({{ '/reference/memory-and-knowledge/#param-wikigraphcrossmaxdf' | relative_url }}), [`wikigraphcrossminkeylen`]({{ '/reference/memory-and-knowledge/#param-wikigraphcrossminkeylen' | relative_url }}), [`wikigraphautosave`]({{ '/reference/memory-and-knowledge/#param-wikigraphautosave' | relative_url }}), [`wikigraphsavedebouncems`]({{ '/reference/memory-and-knowledge/#param-wikigraphsavedebouncems' | relative_url }}), [`wikigraphfalkorhost`]({{ '/reference/memory-and-knowledge/#param-wikigraphfalkorhost' | relative_url }}), [`wikigraphfalkorport`]({{ '/reference/memory-and-knowledge/#param-wikigraphfalkorport' | relative_url }}), [`wikigraphfalkorgraph`]({{ '/reference/memory-and-knowledge/#param-wikigraphfalkorgraph' | relative_url }}), [`wikigraphfalkoruser`]({{ '/reference/memory-and-knowledge/#param-wikigraphfalkoruser' | relative_url }}), [`wikigraphfalkorpass`]({{ '/reference/memory-and-knowledge/#param-wikigraphfalkorpass' | relative_url }}).

The local graph cache (when FalkorDB is not configured) lives under `.mini-a-wiki-graph/` inside the wiki root and, like the protected pages, is excluded from search indexing and listings — along with `AGENTS.md`, `index.md`, and `log.md`.

Console command: `/graph [build|query|neighbors|path|communities|surprise|export|stats|cross]`. `/graph cross <path>` shows cross-wiki links for one page. Cross-wiki traversal is read-only and query-time only: no graphs are merged or written back. `/stats wiki` includes wiki graph operation counters when the graph is enabled.

### MCP deployment, storage, and search behavior
{: #mcp-deployment-storage-and-search-behavior }

Publish `mcp-wiki` to clients that only need discovery and retrieval: it is always read-only and exposes `context`, `search`, `read`, `open`, `navigate`, `grep`, `related`, `browse`, `list`, `tree`, and `backlinks`. When mounts are configured, call `context()` once to discover them, then pass the optional `wiki` selector to route a call: omitted or `"*"` searches the primary wiki plus every mount, `"primary"` selects the main wiki, a mount name selects that source, and `["a","b"]` selects a subset (unknown, duplicate, ambiguous, or conflicting selectors are rejected). Deploy `mcp-wiki-ops` separately for trusted maintenance: it provides `context`, `lint`, `edit`, `maintain`, `reindex`, `graph_build`, and `graph_falkor`; it defaults to writable mode, and `wikiopsreadwrite=false` disables mutations. For untrusted clients, use `mcp-wiki-safe`: it exposes only bounded `search` and single-use excerpt `read` operations using opaque references, and none of the mount topology. Behind several replicas, set `wikiid` (for example `wikiid=engineering`) on every replica of one wiki so a shared `wikirestrictrefch` channel namespaces their references and cooldowns; if omitted, Mini-A derives a deterministic `auto-...` ID from the backend identity.

For `s3` backends, the bucket and prefix contain the source Markdown pages. A local Lucene index may accelerate unscoped literal search, but it is not stored in S3 and is only built or refreshed by writable wiki operations such as `reindex`. A read-only server consumes an existing local index without taking its writer lock, otherwise it scans Markdown objects and creates nothing. Regex and path-scoped searches scan by design. `wikiindexdir` controls the non-filesystem local index/cache root; `wikis3artifactprefix` can hydrate a separately published Lucene/graph artifact tree into that directory at startup.

The `es` backend stores wiki pages in Elasticsearch/OpenSearch, but it is not a native OpenSearch query interface: wiki search still follows the local-Lucene-or-page-scan path. Use `mcp-es-search` for native cluster queries. `s3fs` copies S3 pages into `wikiroot` on writable startup and then uses the filesystem backend; it is not bidirectional S3 synchronization.

The optional graph enriches normal wiki search with related-page hints. It is maintained independently of Lucene and of the S3/OpenSearch page store: use local graph state where appropriate, or configure FalkorDB (`wikigraphfalkorhost`) for shared graph-backed state. The maintenance MCP's `graph_build` and `graph_falkor` operations are the appropriate remote management surface.



---

## 10c-1. Dreams (Sleep Pass)
{: #c-1-dreams-sleep-pass }

To dream a local wiki with backups and compaction handled for you, use `mini-a wikidream=true wikiroot=...` (see [Wiki lifecycle jobs]({{ '/advanced/wiki-maintenance/#wiki-lifecycle-jobs' | relative_url }})). It is separate from the memory-oriented `dream=true`.

For explicit topic organization, set `dreamwikimode=reorg dreamwikireorg=true dreamwikiapproval=auto dreamwikiorganize=topics`. This remains a separately authorized model-driven operation; ingestion does not launch it automatically.

An LLM-powered off-line consolidation pass over persistent memory and/or the wiki. Run after a session to merge duplicates, surface insights, and produce a lint-clean wiki.

Option definitions: [`dream`]({{ '/reference/memory-and-knowledge/#param-dream' | relative_url }}), [`dreammode`]({{ '/reference/memory-and-knowledge/#param-dreammode' | relative_url }}), [`dryrun`]({{ '/reference/memory-and-knowledge/#param-dryrun' | relative_url }}), [`dreamwikimode`]({{ '/reference/memory-and-knowledge/#param-dreamwikimode' | relative_url }}), [`dreammemorymode`]({{ '/reference/memory-and-knowledge/#param-dreammemorymode' | relative_url }}), [`dreamwikidryrun`]({{ '/reference/memory-and-knowledge/#param-dreamwikidryrun' | relative_url }}), [`dreamwikiapproval`]({{ '/reference/memory-and-knowledge/#param-dreamwikiapproval' | relative_url }}), [`dreamwikireorg`]({{ '/reference/memory-and-knowledge/#param-dreamwikireorg' | relative_url }}), [`dreamreport`]({{ '/reference/memory-and-knowledge/#param-dreamreport' | relative_url }}), [`maxauditrecords`]({{ '/reference/memory-and-knowledge/#param-maxauditrecords' | relative_url }}), [`dreammaxsteps`]({{ '/reference/memory-and-knowledge/#param-dreammaxsteps' | relative_url }}), [`dreamwikillm`]({{ '/reference/memory-and-knowledge/#param-dreamwikillm' | relative_url }}), [`dreamwikiinstructions`]({{ '/reference/memory-and-knowledge/#param-dreamwikiinstructions' | relative_url }}).

The `memorych`, `memorysessionch`, `memorysessionid`, `auditch`, `usewiki`, and `model` parameters are shared with the memory and wiki subsystems. See the [Advanced — Dreams]({{ '/advanced/' | relative_url }}#dreams-sleep-pass) page for full documentation and examples.

`auto` is on-demand local-directory maintenance with explicit `wikiaccess=rw` authorization, backups and journal reconciliation. Dry-run performs inspection only; see [automatic maintenance limits and recovery]({{ "/advanced/wiki-maintenance/#advanced-automatic-wiki-maintenance" | relative_url }}).

`repair`, `reindex`, `graph`, and `indexes` are isolated maintenance operations: deterministic lint repair, search-index rebuild, graph-only rebuild (requires `usewikigraph=true`), and unconditional `index.md` regeneration respectively. They avoid the broader apply/reorganization flow.

`dreamwikimode=plan` is always model-free: it never creates or calls a model, even when semantic extraction would default on for `apply`. Its proposal reports the request separately (`semanticRequested`, `semanticExecuted: false`, `semanticOmissionReason: "model-free-dry-run"`) and includes only a structural graph preview. For retrieval v2, `dreamwikimode=reindex` is the supported unattended way to build the serving generation.
