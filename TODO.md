# Screenshot Tracking

All screenshot placeholders in the documentation site. Replace `[SCREENSHOT-PLACEHOLDER: ID]` with actual images as they are captured.

## How to Replace

1. Capture the screenshot at the recommended dimensions
2. Save as `assets/images/screenshots/ID.png` (e.g., `assets/images/screenshots/s1-web-ui.png`)
3. Replace the `<div class="screenshot-placeholder">` block with:
   ```html
   <img src="{{ '/assets/images/screenshots/s1-web-ui.png' | relative_url }}" alt="Description" style="border-radius:8px; border:1px solid rgba(160,174,192,0.3);">
   ```

## Screenshot List

| ID | Page | What to Capture | Dimensions | Priority |
|----|------|-----------------|------------|----------|
| S1 | index | Web UI showing a multi-step task with streaming output | 800x500 | HIGH |
| S2 | index | Console interactive goal execution | 800x400 | HIGH |
| S3 | index | Terminal recording of 30-second quick start (GIF or asciicast) | 800x450 | HIGH |
| S4 | index | Architecture diagram (SVG preferred) | 800x400 | HIGH |
| S5 | getting-started | Model manager TUI screen | 700x400 | MEDIUM |
| S6 | getting-started | Console first-run step-by-step | 800x450 | HIGH |
| S7 | getting-started | Web UI first-run with streaming | 800x500 | MEDIUM |
| S8 | features | Token stats with dual-model cost breakdown | 700x350 | MEDIUM |
| S9 | features | MCP test console listing available tools | 700x400 | MEDIUM |
| S10 | features | Web UI with session management sidebar | 800x500 | LOW |
| S11 | features | Console with tab completion popup | 700x350 | LOW |
| S12 | examples | MCP proxy combining multiple servers | 700x400 | MEDIUM |
| S13 | examples | Before/after auto-generated documentation | 800x500 | LOW |
| S14 | advanced | Debug output showing model escalation from light to main | 700x400 | LOW |
| S15 | advanced | MCP proxy aggregation diagram | 700x350 | MEDIUM |
| S16 | use-cases | Log analysis terminal output | 700x400 | LOW |
| S17 | use-cases | Code review output | 700x400 | LOW |
| S18 | use-cases | Generated documentation output | 700x400 | LOW |
| S19 | use-cases | Data processing output | 700x400 | LOW |
| S20 | use-cases | Security audit results | 700x400 | LOW |
| S21 | use-cases | Interactive teaching session | 700x400 | LOW |
| S22 | use-cases | CI/CD pipeline output | 700x400 | LOW |
| S23 | use-cases | Delegation orchestration dashboard/report | 700x350 | LOW |
| S24 | use-cases | Metrics showing cost savings | 700x350 | LOW |

## Progress

- [x] S1 — Web UI multi-step task
- [x] S2 — Console interactive goal
- [x] S3 — Terminal quick start recording
- [x] S4 — Architecture diagram
- [x] S5 — Model manager TUI
- [x] S6 — Console first-run
- [x] S7 — Web UI first-run
- [x] S8 — Dual-model cost stats
- [x] S9 — MCP test console
- [x] S10 — Web UI sessions
- [x] S11 — Console tab completion
- [x] S12 — MCP proxy
- [x] S13 — Auto-generated docs
- [x] S14 — Debug model escalation
- [x] S15 — MCP proxy diagram
- [x] S16 — Log analysis
- [x] S17 — Code review
- [x] S18 — Generated docs
- [x] S19 — Data processing
- [x] S20 — Security audit
- [x] S21 — Interactive teaching
- [x] S22 — CI/CD pipeline
- [x] S23 — Delegation orchestration
- [x] S24 — Cost savings metrics

All screenshots captured. See individual `.cast`/`.svg`/`.png` files under `assets/images/screenshots/`.

## Advanced screenshot capture — October 6, 2026

- [x] S25 — Advanced overview with Live activity and a sample answer (`s25-advanced-overview.png`, 1920×873)
- [x] S26 — Advanced Statistics with demo counters (`s26-advanced-statistics.png`, 1920×873)
- [x] S27 — Advanced Settings with structured JSON/SLON editor (`s27-advanced-settings-editor.png`, 1920×873)

Captured from the real sibling interface in native Chrome with separate temporary history/settings and public sample data. The in-app browser supported interaction but returned blank captures; native Chrome resolved capture. Images exclude browser chrome/token and private startup paths, use the same light theme, and are embedded with demo captions in `advanced.md`. The editor contains unapplied sample data. Statistics include counters shared by the isolated demo server. No screenshots were fabricated.

## Advanced screenshot capture — October 14, 2026

- [x] S28 — Prompt workspace with an unsaved persona draft (`s28-advanced-prompt-workspace.jpg`, 1920×874)
- [x] S29 — Browser storage with a sample saved preset (`s29-advanced-browser-storage.jpg`, 1920×874)
- [x] S30 — Real question-tool input dialog with a pending choice (`s30-advanced-input-dialog.jpg`, 1920×874)

Captured from the real sibling Advanced console in Chrome at its existing viewport, with separate temporary configuration, history and preset storage. A deterministic loopback-only Ollama-compatible demo provider supplied the public sample answer and invoked the real `question` tool. The input dialog was captured with an unsubmitted choice, then Continue was verified to resume the same goal. The persona draft was discarded after capture; the sample preset was saved only to the isolated browser origin. Screenshots exclude browser chrome, access tokens and private paths. Original browser JPEG captures are preserved without image edits. These demonstrate UI behavior, not external-provider quality. Embedded with captions in `advanced.md`.

## Documentation redesign — November 6, 2026

- [x] Verify the redesigned homepage, onboarding, search and option navigation in the browser.
- [x] Check real embedded 390px and 768px viewports; fix horizontal overflow and verify the mobile menu.
- [x] Render on-page contents during the build so navigation also works without JavaScript.
- [x] Run isolated main-branch CLI examples, including a provider-side check that sample notes reached the request, and wiki hydration dry-run.
- [x] Preserve the Toolkit links and the public page/anchor URLs.
- [x] Remove the old S22 recording from the rewritten CI example because it used an unsupported helper.
- [x] Renew Simple chat and Advanced overview/settings/history screenshots (completed against November 28 main below).

The actual pinned-main Web interface was started with temporary history/settings and a deterministic loopback provider. Simple chat returned the public release checklist and Advanced opened successfully. In-app image capture returned blank frames, including full-page capture. Native capture was blocked because the Mac was locked; an unlock was requested. No blank or fabricated replacements were added. The October S25–S30 examples are retained with their original provenance. They now appear in `guides/web.md`; terminal demonstrations moved with their topic guides and no longer autoplay.

## November 15, 2026 — Wiki Studio captures

- Added `s28-wiki-studio-pages.png` and `s29-wiki-studio-import.png` to the new Wiki Studio guide.
- Real Google Chrome window captures from a clean archive of main `70431e30f09c98a7a79b6549f7f0750d33a8b194`, with original PNG bytes retained. Later docs inventory uses `21bd5bb9d46f63e27597671c9f82a23b56c6456a`; that commit does not change Studio UI files.
- Demo listener: loopback port 18890; state and public illustrative handbook under `/private/tmp/mini-a-docs-demo`. Model slots were unset; no personal wiki or conversation was used. Token entered through the sign-in form and excluded from captures.
- Pages capture verifies explorer/reading preview; Import capture shows the empty guided upload form. No import completion, model quality, graph rendering or remote deployment is claimed.
- Historical screenshots remain unchanged; these captures add the new standalone application.

## November 28, 2026 — Studio, Web and MCP tester

- Replaced the Studio Pages and Add source screenshots with captures of the public Team Handbook starter. Added the MCP field selection and Markdown preview from a real local math tool call with the input 42.
- Refreshed the Simple conversation sidebar, Advanced Live activity and structured Settings editor. Added the Advanced History pane with Browser storage selected and the SVG actions menu with both PNG resolutions. The older Statistics, Prompt workspace, Browser storage preset and question-tool examples still illustrate their respective controls.
- Re-recorded the interactive MCP tester connecting to the bundled time server, reporting negotiated capabilities and listing its tools. Feature availability in the recording reflects the local runtime.
- Capture source was public main `ce842e3517231939df8301713f918856051e1133`. Chrome used temporary profiles and loopback demo servers. The Web conversation used a deterministic local provider. Studio used no model. The Settings value was an unapplied draft. The browser captures exclude browser chrome and credentials.

## December 8, 2026 — Studio previews, Call flow and browser MCP Tester

- Replaced the Wiki Studio Pages and Import images. The Team Handbook shows the current search toolbar and its separate reader button. A staged Markdown ZIP shows two proposed pages and the default **Preserve source indexes** policy.
- Added the Office content picker showing one selected worksheet out of two, the Advanced Call flow diagram with its measurements table, and the MCP Tester's expanded **Sent arguments** and timezone conversion response.
- Captured in Chrome from a clean archive of `f821606a8fbc8853ab403b3f56bc198568fd3f3f`. Public main `e3383e96c881d56d182bd7ef1b781854a1c90db9` differs only in the package manifest. The loopback demo used isolated data, an OpenAI-compatible test fixture, and the bundled time MCP server. The Studio examples stopped at preview and selection. The guides link each capture to its original image for closer reading.
