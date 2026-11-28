# Redesign validation — 2026-11-06

Source: public main `c4470ab78c81a1f3ff7bc7e3191251cdcad4fadd`. The local archive used for inspection/execution is `c33ae9ba2af40dd0058e6882228e561e7426cd5e`; the public comparison showed only `.package.yaml` changed between those revisions. All inventoried source fingerprints are therefore identical. The sibling working tree is on a feature branch and was not used for functionality.

## Automated checks

- Reference regeneration/check: 437 public parameters, 32 command families, 35 MCP descriptors, 13 modes, 8 utility jobs; explicit exclusions from main's fixture. Runtime names are checked too, not just the union of help text.
- Jekyll build and rendered validation: 56 pages, all local links/assets/fragments, duplicate IDs, balanced layout containers, image alt text, public-option destinations and search entries, MCP coverage, original page/anchor compatibility, private/maintenance files excluded.
- Root URL and `/docs-preview` build variants.
- Search regression: exact parameter first; one canonical destination; current guidance before release history; empty, missing-result and offline states; escaped content.
- JavaScript/Ruby syntax and workflow YAML parsing.

These are local checks. The added GitHub Actions validation has not run remotely.

## Browser checks

- Homepage and beginner path rendered; CTA and section links navigate correctly.
- Exact `useplanning` search opens its canonical reference record; no-results text appears for a nonexistent term.
- Reference filter returns one option for `useplanning`.
- Nine code blocks produce nine copy controls; clicking Copy reported Code copied. A select-text fallback handles unavailable clipboard APIs.
- Phone (390 CSS pixels) and tablet (768) tested in real iframes: document width equals viewport width after the layout fix. Mobile menu expands. A sandboxed frame with scripts disabled still has article contents navigation.
- Current Web Simple sample answer and Advanced Live activity were verified through their actual controls. Fresh product screenshot capture remains blocked; see `TODO.md`.

## Isolated main runtime

OpenAF ran the source archive, with temporary home/history/output paths. Inherited optional model slots and mode/library variables were removed for CLI checks. The local fixture supplied deterministic answers; these checks do not demonstrate model quality or external-provider compatibility.

- Basic one-shot goal completed.
- `knowledge=notes.md` plus `outfile` completed. `/docs-checks` reported `sample_notes_in_request: true`; the output file exists and contains the fixture answer. The earlier `goal="... @notes.md ..."` example was corrected because inline expansion runs in the interactive session path, not one-shot job dispatch.
- `wikihydrate=true ... dryrun=true mode=none ingestmode=raw`: discovered one sample Markdown source, planned one write, wrote no pages, called no model.

## Upstream baseline issue

The unchanged main source's `node tests/parameterCoverage.cjs` fails at `wikihydrate missing job help`. This is separate from the docs inventory check, which includes that console launcher flag and labels applicability from actual help. No sibling implementation or test was modified.

## Documentation sync — November 15, 2026

- Source: clean archive of locally recorded main `21bd5bb9d46f63e27597671c9f82a23b56c6456a`, compared with previous inventory `c4470ab78c81a1f3ff7bc7e3191251cdcad4fadd`. Remote Git verification was unavailable; this is a local-main snapshot, not confirmation of the latest hosted revision.
- Inventory: 463 public parameters, 33 command families, 35 MCP descriptors, 13 modes and 8 utility jobs. Extractor now follows internal `js/` modules for definitions, defaults, environment reads and fingerprints, and retains facade loading compatibility. Runtime-default links target the actual implementation.
- Root and `/docs-preview` builds and rendered validation passed: 57 HTML pages, 463 options, 1,248 search entries. Local links/assets/fragments, legacy anchors, categories and MCP coverage passed. Search regression and `git diff --check` passed.
- Ruby 3.3 with repository-local gems was used. Existing eventmachine/http_parser native extensions were rebuilt; dependency versions and lockfile were unchanged. Pinned PyYAML was installed into a temporary environment.
- Chrome inspection verified Studio Pages/reading preview and Add source form, then the generated guide's navigation and embedded screenshot layout. Original screenshots and provenance are tracked in `TODO.md`. Screenshot source `70431e3` predates `21bd5bb`, which does not change Studio UI modules/assets.
- No live model, artifact-worker deployment, remote worker/container deployment, complete import, mobile browser acceptance or hosted CI/Pages run was exercised. Temporary demo/preview servers were stopped after inspection.

## Documentation sync — November 28, 2026

- Compared the previous site pin `21bd5bb` with the sibling Mini-A main. A read-only remote check and a temporary clone verified public main `ce842e3517231939df8301713f918856051e1133`. Its tracked difference from sibling `a1568a5` was package metadata.
- Reference regeneration and its reproducibility check covered 482 public options, 33 command families, 35 MCP descriptors, 13 modes and 8 wiki utilities. The Office job options link to their ingestion YAML declarations.
- Production Jekyll builds and rendered validation passed at the root and at `/docs-preview`: 57 HTML pages, 482 options and 1,274 search entries. Search regression tests passed. Chrome loaded all 12 product images across the Studio, Web, output and interface guides at 390px and 1440px without horizontal overflow.
- Reindexed the public Team Handbook sample. Its loopback MCP server returned the navigation guide via `context`, found the scheduler runbook via `search` and returned its retry instructions via `read`. A read-only graph upgrade preview inspected four pages with zero model calls.
- Captured the actual Studio pages, upload and projected MCP result, and the Simple and Advanced web views listed in `TODO.md`. An isolated demo provider supplied the release checklist and diagram. Chrome downloaded PNGs of the same diagram at 792×234 and 1,584×468 using the 2× and 4× controls.
- The noninteractive report-preview command exited successfully and reported which capabilities this runtime supports. It reported tasks and server skills unavailable, so those workflows are documented from source. No external model or hosted Pages deployment was exercised.
