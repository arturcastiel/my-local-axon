# Decisions (ADRs) — 1-intake

## ADR-001 · Template-first; the example deck is a generic showcase (Artur, 2026-11-09)
- The deliverable is a reusable template for authoring NEW talks: a PPTX .potx with real layouts and placeholders, plus a Reveal.js starter.
- Opm-LGR-2025.pptx is brand reference only (TNO blue, corner marks, footer, kicker idea). The design is not 1-to-1 with it.
- The example decks (PPTX and Reveal) are a template showcase on a neutral textbook topic. They contain NO content from the LGR talk, and the speaker notes carry per-layout guidance.
- The partner-logo slot is optional and empty by default.

## ADR-002 · Example decks + agent skill (Artur, 2026-11-09)
- Besides the template, deliver usage examples: a layout showcase, a conference talk and a project update. All generic, built from one YAML schema into PPTX and Reveal.
- An agent skill ("how to make presentations with these two templates") will be written ONLY after the design is delivered and signed off. The early draft is parked in `work/parked/skill-draft/` and is not installed.

## ADR-003 · Typeface change (Artur, 2026-11-09)
- Artur rejected Bahnschrift/Barlow: "I just want it to look nice and professionally designed". He delegated the choice.
- The design studio (senior type and brand designers) chooses one OFL family for both PPTX and web, guided by the tno.nl voice (Object Sans/FS Me are commercial and not used).
- Fonts come only from tokens; the engineers rebuild after the token change. Specimen: `work/font-specimen/index.html`.

## ADR-004 · Identity: TNO-inspired, Artur's own flavour (Artur, 2026-11-09)
- The design need not equal TNO or tno.nl. It is inspired by TNO (blue family, wordmark) but it is Artur's personal, premium scientific style.
- Brand fit = TNO-rooted plus a distinctive identity of its own.
- A senior critique panel (6 seats; `design/critique/PROCESS.md`) reviews every visual stage in rounds until it passes.

## ADR-005 · Critique round 1 decisions (orchestrator, 2026-11-09)
Six senior critics all said REVISE or REDO (means 5.2–6.5). Full text: `design/critique/round-1/SYNTHESIS.md`.
- **Type:** IBM Plex Sans / Condensed / Mono. Plus Jakarta Sans was rejected because it lacks lowercase Greek and its PowerPoint digits are not equal-width. A display-face re-test runs in round 2.
- **Colour:** navy #002484 ground, royal #123EB7 structure, #3369FF signal on navy only, orange spark (one per bookend). Data colours come from a single source, `dataviz-palette.json`.
- **Identity:** "the grid is the brand". A local-grid-refinement motif on navy bookends; content slides almost silent; no corner marks, gradient bar or pills.

## ADR-006 · Creative reset: divergent concept routes (owner, 2026-11-09 12:32)
**Context.** Artur reviewed the v1 wireframes: "you can improve significantly… make something cool, modern, and creative, you were to be inspired not to copy mine."
**Decision.** Stop the incremental SYNTHESIS D1–D5 redesign; the design studio is paused with its context intact. Run a creative-direction phase with three divergent routes, each by a different senior designer, all on identical content and data (`design/concepts/BRIEF.md`, `CONTENT.md`, `shared/`):
- A · Editorial;
- B · Night Lab (dark-first);
- C · Adaptive Grid (generative quadtree modules).

The panel scores the routes; Artur picks; the winner becomes the system: tokens, layouts.json, PPTX and Reveal.
**Still binding from round 1.** Assertion–evidence; projection legibility minimums; OFL text face with Greek + tabular figures; CVD-safe data palette from a single source; PPTX-reproducible; offline.
**Superseded.** SYNTHESIS D2 (exact colour roles) and D3 (identity) become inputs, not decisions. D1 (Plex) is a reference value for the text-face check, not a mandate.

## ADR-007: Two themes (A Editorial, C Adaptive Grid), one layout contract, hard fit rule
- **Date:** 2026-11-09
- **Status:** Accepted (owner)
- **Context:** Panel round 1 on the creative routes scored A 7.48, C 7.34, B 7.00 (C first on 4 of 6 votes). Artur: "I like a lot A and I think C also has potential, can we have two versions, improve upon… make sure the text always fits the size of slide and never passes it."
- **Decision:**
  - Ship two themes.
  - **A "Editorial"** (refined: own flavour, heavier display, rebalanced folio, honest fields).
  - **C "Adaptive Grid"** (disciplined per PANEL.md C1–C10).
  - Both share ONE layout contract: 20 slugs plus placeholder roles from `design/layouts.json`, so a YAML deck builds in either theme. Tokens, geometry and furniture are per theme.
  - Hard fit rule: text never leaves its box or the slide. Each box has a capacity, and text steps down to floors (headline 24 pt, body 18 pt, caption 12 pt). Beyond the floor, the build fails loudly; there is no silent clipping.
  - Enforced by `design/concepts/tools/shoot.mjs` (exit 3 on overflow), and later by the builders' QA in both formats.
  - Route B "Night Lab" is parked as a possible future optional dark mode.
- **Consequences:**
  - Builders become theme-aware (2 .potx files, 2 Reveal themes).
  - Parity gate per theme.
  - Panel round 2 must pass both: no P0/P1, median ≥ 8.

## ADR-008: Shared family rules (R-LIME, R-TYPE) and layout contract v2.1
- **Date:** 2026-11-09
- **Status:** Accepted (orchestrator, from panel round 2 on Theme A)
- **Context:** Panel round 2 on Theme A v2 gave a median of 7.95; all six seats said SHIP-WITH-FIXES, with 6 design P1s open. The cross-cutting issues were:
  - lime unenforced and colour-only;
  - about 25 rendered type sizes and sizes jumping deck-wide;
  - layout geometry fitted to the demo content.
- **Decision:** both themes follow `design/concepts/PANEL-R2-A.md`:
  - **R-LIME:** 6 roles; bound to the title or a data id; ≤ 1 per slide and ≤ 30 % of the deck; one line; always with an ink non-colour cue.
  - **R-TYPE:** about 7 size tokens; nominal/compact/floor; deck-wide harmonisation of section and agenda sizes.
  - **Contract v2.1 (same 20 slugs):**
    - section title 2 lines, ≥ 47 characters;
    - table 8×5;
    - team up to 6 (logos → region-7);
    - 3 equations + closure;
    - aspect-free figure wells;
    - hero text-safe band ≥ 4.5:1;
    - hidden real titles; chart alt text.
  - The real-author stress pack S3–S9 joins the gate.
- **Consequences:**
  - layouts.json, the validator and both builders adopt v2.1 at codification;
  - the builder lints the lime rules;
  - round 3 is a quick verify.

## ADR-009: Three themes (A, C, D), one source → PPTX + Reveal, parity gate, agent notes
- **Date:** 2026-11-09
- **Status:** Accepted (owner)
- **Context:** Artur asked:
  - for a Route D "based on the layout wireframes of my original slides";
  - for "a PowerPoint and Reveal.js version of all models, matching and perfect, with agent description on how to use them".
  - On scope he chose A + C + D; B stays parked.
- **Decision:**
  - **Route D "Original":** his deck's per-slide wireframes are extracted with python-pptx. His skeleton is kept (header band + partner slot, section pill, text-left/figure-right, corner triangle with page number, centred bookends, pill agenda) and executed with senior craft, on the same contract v2.1 and fit rule.
  - **Single source of truth:** each concept page is marked up (data-layout / data-box / data-furniture / data-content). `tools/extract_theme.mjs` produces `themes/<id>/theme.json`, and BOTH builders consume only that file.
  - **Parity gate:**
    - geometry ±1 px;
    - SSIM of Reveal vs concept ≥ 0.97 and of PPTX (LibreOffice render) vs concept ≥ 0.92;
    - fit 0 overflow; fonts embedded/vendored; axe 0 serious;
    - a side-by-side report per theme.
  - **Agent usage notes:** `themes/<id>/AGENT.md` + one skill, after design sign-off.
- **Consequences:**
  - The design studio is unpaused to own the extractor, the schema and layouts.json v2.1.
  - The engineers build from theme.json.
  - The science studio refreshes the examples and drafts the AGENT template.

## ADR-010: Staged explanations as a kit for all three themes, and two agent skills
- **Date:** 2026-11-10
- **Status:** Accepted (owner request of 2026-11-10; contents not yet reviewed by the owner)
- **Context:** After V10 of the animated P–H flash deck, Artur asked to "improve upon the presentation templates A C D, and their Reveal JS template, also the skills to teach the agents how to use, and produce animations such as this one". A survey of the repository found: the three shipped Reveal bundles are frozen snapshots with no fragments and no staging; the animation engine existed only as code inside the P–H flash deck (theme C only); no AGENT.md existed; the parked skill draft described a superseded single-template system. This request is the owner go-ahead that ADR-002 and ADR-009 made the skill wait for.
- **Decision:**
  - **Kit, not copies.** The engine is extracted into `web/kit/` (Stagecraft): `stage.js` (stages as Reveal fragments; motion only on a single step forward on a slide already showing; print shows final stages), `scene.js` (marker layouts, fixed-view chart with announced change of view), `frame.js`/`frame.css` (furniture), `kit.css` (components). It names no colour or face; a theme sets `--sc-*` variables.
  - **Three themes.** `web/kit/themes/{editorial,grid,original}.css` carry each concept's own colours, faces and furniture. One authoring folder builds in any theme (`tools/build_staged_deck.py --theme …`).
  - **Additive.** The shipped POTX files, the `-web` bundles and every P–H flash version are not touched by this decision. The staged template ships beside them as `dist/TNO-Scientific-<Name>-staged/`. V10 keeps its own engine copy; it is the content example, not the code example.
  - **A stage is a pure drawing.** `render(slide, stage, progress)` draws a stage from nothing. `tools/check_staged_deck.mjs` enforces it for any deck by reaching every stage three ways and comparing markup, and enforces a 16 px text floor (12 px for subscripts), offline operation, captions, notes, controls, deep links and print. Deck-specific numbers are checked by a `checks.mjs` beside the sources.
  - **Two skills instead of the one planned in ADR-009**, because the tasks, triggers and reading are different: `skills/tno-presentation-templates/` (choose a theme, layouts, budgets, build, check, hand over) and `skills/tno-staged-explanations/` (story, stage plan, model first, kinds, checker, honesty), plus a root `AGENT.md`. The layout reference inside the first skill is generated from `design/layouts.json` (`tools/build_skill_references.py`, with `--check`). Per-theme `themes/<id>/AGENT.md` files from ADR-009 are replaced by `references/themes.md` in the skill, since `themes/<id>/` is generated output.
  - **Not installed anywhere.** The skills live in the repository. Linking them into a harness skills folder is left to the owner.
- **Consequences:**
  - New decks with animation start from `web/kit/starter/`; a need the kit does not meet is deck code or a kit change for all decks, never a private copy of the kit.
  - The kit must be rebuilt and re-checked in all three themes after any change.
  - Open: porting V10 onto the kit (not done; V10 is delivered and unchanged); a static one-slide-per-stage PowerPoint export (not built; needs an owner decision).

## ADR-011: Each PowerPoint template carries its own theme's colour palette; Grid gets its size ladders
- **Date:** 2026-11-10
- **Status:** Accepted under the owner request of 2026-11-10 ("improve upon the presentation templates A C D"); the accent choices below are AXON's and await the owner's eye
- **Context:** A read-only triage found that `tools/extract_theme.mjs` hard-coded one placeholder palette for every theme and wrote no data series, so all three `.potx` files had the same colour scheme with six identical navy accents (wrong ink for C and D, wrong paper for A). Layouts were unaffected (they use explicit colours), but PowerPoint's picker and every new chart, shape or table started from the wrong colours. The extractor also read size ladders only from `data-fit`, which the Grid concept does not use, so Grid had none (0 of 149 placeholders; empty table in its README).
- **Decision:**
  - The extractor reads each concept's own colours and series; no colour is introduced that the concept does not define. Schemes: A ink 15171C on paper F5F4F2, accents 123EB7 0B5A62 7B3FBF C8411F 454852 8C8B86; C ink 0A0E29 on FFFFFF, accents 123EB7 0E7C6B 7B3FBF BF3F12 3369FF A8C0FF; D ink 0E1322 on FFFFFF, accents 002060 C06A00 123EB7 C8102E 596277 C7CEDC (D follows the series order of its concept's palette.js; the sixth is a filler from the concept's rule colour).
  - The lime is not exposed as a theme colour, because its use is bound by R-LIME (ADR-008).
  - Grid ladders are read from the concept's own table (83 of 149 placeholders now have steps).
  - `tools/check_delivery.py` now asserts the colour scheme of the `.potx`, `-layouts.pptx` and example decks against the theme, that the accents are not all equal, and that ladders exist.
  - The Grid heading font in PowerPoint's font list (IBM Plex Sans SemiBold, from the content-slide title) is left as is: a design decision for the owner.
- **Evidence:** in every rebuilt package only `ppt/theme/theme1.xml` differs from the previous delivery; LibreOffice renders are byte-identical; the three `-web` bundles are byte-identical; 14 tests pass. Previous files: `work/palette-fix/snapshot/` in the codebase.
- **Consequences:** `convert_ph_flash.py` and `content/validate_deck.py` read ladders, so their next Grid run may size text differently than on 2026-11-09 (not re-run). Not opened in Microsoft PowerPoint.
