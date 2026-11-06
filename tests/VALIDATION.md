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
