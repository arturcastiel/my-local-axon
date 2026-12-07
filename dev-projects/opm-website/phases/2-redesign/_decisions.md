# Decisions (ADRs) — 2-redesign

## ADR-R01 — Logo: faithful vector rebuild + variation family, no redesign
- **Context:** Artur: any logo redesign must stay close to the original, or come as variations shown beside the unchanged original.
- **Decision:** Rebuild the 2022 PNG as a measured vector (`design/brand/tools/build_logo.py`): per-edge fits, exact cubic Béziers, traced wordmark, validated by IoU (≥ 99.4 % per region, 99.74 % pixel agreement). Derive the variations: compact (header), stacked, mono, on-dark tile (recommended) / tints (alternative), favicon (gaps ×1.6), OG card. The "refined" equal-gap version is a labelled proposal only. Every brand sheet shows the original first.
- **Consequences:** No new brand identity is introduced. If an original master file (AI/EPS/SVG) turns up, it replaces the traced paths, and the same validation applies.

## ADR-R02 — Brand colours corrected to sRGB (#510064 / #E19101 / #1B7732)
- **Context:** The original PNGs carry an Adobe RGB (1998) ICC profile. Phase-1 docs used the raw values #460062 / #CD9022 / #47763A, which browsers do not display.
- **Decision:** Web tokens use the ICC-converted sRGB values: purple #510064 (13.69:1 on white), ochre #E19101 (2.54:1, fills only), green #1B7732 (5.63:1). Raw values are kept only for print.
- **Consequences:** Supersedes the brand colours in `docs/council/council-visual.md` §2. tokens.json must use the corrected values, and contrast pairs must be recomputed.

## ADR-R03 — Light hero built around the Sleipner render
> **Partly superseded:** the dark band now holds the release grid, not the Release Strata (ADR-R14); the hero image is framed and hidden at ≤ 760 px, so the h1 is the mobile LCP (ADR-R15, F11).

- **Context:** The strongest real OPM image (Sleipner CO₂ plume, SGAS 2010) is a render on a white background. Dark heroes are the norm on scientific-software sites, but they would need a re-rendered or cut-out image (the no-stock-imagery and no-invented-assets rules).
- **Decision:** The homepage hero is light. In dark mode the render sits on a white `figure__frame` panel instead of being inverted or filtered. The deep `.inverse` band (`#0D0B11` in dark) is used lower down for the Release Strata, where only generated SVG appears.
- **Consequences:** No image editing of scientific output. LCP is the hero WebP (960 w, `fetchpriority=high`) on desktop and the h1 on mobile. If OPM supplies a transparent or dark-background render later, the hero can switch without layout changes.

## ADR-R04 — Release Strata: equal band thickness, labels as text
> **Superseded** by ADR-R13 (release stack), then ADR-R14 (straight release grid). Still valid: no invented PR counts; labels are text, links live in the releases table. The "24" below counted 2026.10 (in preparation); the canonical count is **23 final releases** (ADR-R15).

- **Context:** The strata were meant to encode merged PRs per release, but `merged_prs` is only known for 2026.04 (copy-deck §2.5 VERIFY rule: no invented numbers). Labels as links on a 17 px pitch failed WCAG 2.2 target size (2.5.8) in axe.
- **Decision:** All 24 bands have equal thickness until `data_refresh` provides PR counts for every release. The colour is an OKLab ramp green → ochre → purple (oldest → newest), 2026.04 is outlined, and 2026.10 is hatched (in preparation). Labels are plain text: the links live in the releases table, one tab stop away.
- **Consequences:** The figure shows cadence (24 releases, twice a year since 2015) rather than volume. Switching to proportional thickness is a data change only (the `release-strata` partial reads `releases.json`).

## ADR-R05 — Evidence band: sourced numbers, no animation
- **Context:** Impact numbers persuade only if they are checkable. Count-up animations add motion and JS but no information.
- **Decision:** Every evidence number carries a definition, a source and an "as of" date in a `<details>` footnote, readable without JS. No count-ups, carousels or auto-advancing content anywhere.
- **Consequences:** `stats.json` needs definition, source and as_of per figure (testing §5). Reduced-motion support is trivial.

## ADR-R06 — Content-audit corrections adopted into the proposal
- **Context:** The content audit (`design/content/content-audit.md`) contradicted several phase-1 assumptions.
- **Decision and changes made:**
  - F1: the live RHEL yum repo `/package/**` is frozen (PROPOSAL §0, §9.1, nginx snippet, redirect suite).
  - F2: no slug is truncated; 6 wrong post slugs plus 24 over 40 characters are fixed once (PROPOSAL §4.3).
  - F3: supported platforms become one matrix on the release entry; RHEL 9 is a [VERIFY] for the release manager.
  - F4: wrong-release links in posts are fixed during migration, logged in the parity report.
  - F5: curly quotes in commands are fixed; an ASCII lint runs on code blocks (testing §5).
  - F6: 7 partner organisations, not 5.
  - F7: the Zenodo concept DOI stops at 2025.04; "deposit on Zenodo" goes on the release checklist.
  - Brand colours in PROPOSAL §0 and §12.2 now use the ADR-R02 sRGB values, and token tooling is Python, not Style Dictionary (no npm).
- **Consequences:** `design/system/tokens.json` is the authoritative token table, superseding `docs/council/council-visual.md` §2.

## ADR-R07 — One shared component layer; CSS budget measured compressed per page
- **Context:** The page-type agents wrote overlapping components (page head, pager, tables, TOC, version switch, stats). The merge put each one in `components.css` once. That file is loaded on every page, so the raw CSS per page rose to 57–69 KB, against PROPOSAL §12.6 "CSS ≤ 35 KB", which gave no unit.
- **Decision:**
  - A component used by two or more page types lives once in `components.css` and is shown in the pattern library. Page-group files hold only page-type rules.
  - The CSS budget is ≤ 35 KB **gzip per page**, the same unit as the JS budget. Measured: 11.6–13.3 KB gz unminified, about 10.6 KB gz minified. PROPOSAL §12.6 is amended.
- **Alternative held in reserve:** cut unused rules per page type (Hugo `build.buildStats` + PurgeCSS). Rejected for now because it adds Node to the build for a few KB of transfer.
- **Override:** Artur can choose a raw-size cap instead; that needs the PurgeCSS step.

## ADR-R08 — Header search is a link that JS upgrades to a dialog
- **Context:** The search trigger was a `<button>` opening a `<dialog>`, so search did nothing without JS.
- **Decision:** The trigger is `<a href="/search/" data-search-open>`. With JS, `site.js` stops the navigation and opens the dialog (also on `/`). Without JS it goes to `/search/`, a real page with a `GET` form and Pagefind UI.
- **Evidence:** Verified in Playwright with JS on (dialog opens, URL unchanged) and JS off (navigates to `/search/`).

## ADR-R09 — News is a top-level destination, visible on every page
> **Partly superseded:** News is first in the menu and directly after the hero (ADR-R14, R15 F1), not after the evidence band; the footer band is on every page except the homepage (ADR-R14).

- **Context:** On the old site, "Recent OPM news" and "Partners" sat in the sidebar of every page, so news was always one click away. The first prototype hid News under Community and showed only a release bar. Artur: news and announcements were a central point of the original and must stay easy to reach.
- **Decision:**
  - **News** is a top-level nav item (7 items; Community keeps Events, Discussions, Contribute, Commercial support).
  - A **news bar** under the header on every page shows the current announcement (a post with `announce: true` and `announce_until` ≥ today), otherwise the newest post. It replaces the release bar.
  - The **footer band** on every page lists the 3 newest posts.
  - The homepage puts **News and announcements** directly after the evidence band: pinned card, 4 latest, next event, RSS/Atom/mailing list.
  - The news list repeats the pinned announcement and adds a mailing-list button.
- **Consequences:** Header now needs about 930 px with the search label hidden; the menu collapses below 980 px and the label hides below 1200 px. News front matter gains `announce`, `announce_until`, `summary` (summary required when announced). Tree-test task T11 added.

## ADR-R10 — Partners shown by country, with contacts, everywhere
> **Partly superseded:** on the homepage, Partners is one tile grid with the place on each tile (ADR-R14), sixth in the order (ADR-R15 F1). Page types are now 24 (ADR-R15 F13).

- **Context:** Artur: it must be clear where the partners are, and TNO is a contact partner too. The old site had a partner sidebar and a separate contacts page (`?page_id=347`).
- **Decision:**
  - One data file (`data/partners.yaml`, prototype `data/partners.json`): 7 partners with kind, country, city, url, contacts, support.
  - Homepage section **Partners** right after News: tiles grouped by country (Norway 5, Netherlands 1, location to confirm 1), linking to cards.
  - New page **About › Partners and people** (page type 16): cards grouped by country, each with business and technical contacts, plus commercial support, becoming a partner, people and related projects.
  - Footer band lists all 7 partners as links.
  - TNO is listed as a contact partner; its contact name is a VERIFY item. Text wordmarks are used until partners send logo files and permission.
- **Consequences:** Page types 15 → 16. Tree-test task T12 added. Open: TNO contact names, BigData Accelerate location, logos, whether a map is wanted.

## ADR-R11 — Layout fixes found while adding news and partners
- **Decision:** `.stack` resolves `--stack-gap` on the stack itself (`--_stack-gap`), so gaps set on a stack now apply; 9 pages change spacing to what they asked for. 320 px reflow fixes (404 grid `minmax(0,1fr)`, `.verify` wraps, pattern-library bars capped). Footer band blocks are `div`s to keep landmark names unique.
- **Evidence:** axe 0 violations in 68 runs (17 pages × light/dark × 1280/390); no overflow at 320–1280 px (9 widths); nav on one row at every width ≥ 981 px.

## ADR-R12 — Partner map, logo slots, TNO as a regular partner
- **Context:** Artur: TNO is a partner like SINTEF or OPM-OP (no special contact block); a simple map is wanted; partner logos can be obtained with permission. BigData Accelerate's location is unknown.
- **Decision:** A static, tracking-free SVG map (`tools/build_map.py`: Natural Earth 1:50m, public domain, Lambert azimuthal equal-area, 21 countries in `data/map-europe.json`) generated into a `partner-map` partial: partner countries filled, pins with counts, SVG `aria-hidden`, facts in a visible caption. `partner-index` jump links to the country groups. Tiles and cards render a logo `<img>` when `logo` is set, text wordmark otherwise. TNO's contact VERIFY is dropped. Supersedes the open items in ADR-R10.
- **Consequences:** The build fails if a partner country is missing from the map file. Logos wait for files plus written permission; BigData Accelerate stays VERIFY.

## ADR-R13 — Release stack, no divider lines, section layers and labels
> **Superseded** by ADR-R14 (plain dividers, straight release grid, no curves or labels). Still valid: the strata divider stays removed; `tools/serve.py` is the preview server.

- **Context:** Artur liked the fault motif but found the band figure beside "Every release since 2015" and the three-colour broken divider lines weird ("I don't like these broken lines"), and asked for a better way to mark sections.
- **Decision:**
  - **Release strata** is now a stack of HTML blocks: one layer per year, newest on top, April left and October right, the whole stack sheared at the 29° fault angle so the April/October gap is one fault line. Current release filled with the brand colour, next release outlined. Below a 30rem figure each block leans on its own. Replaces the generated SVG and its OKLab ramp.
  - The fault-offset **strata divider** is removed everywhere (hero, four page heads, footer). Page heads use a hairline (`page-head--rule`). Tokens keep only `strata.fault-angle`.
  - **Section layers** (option C, chosen by Artur from A curved layers / B labels / C both): when the surface changes, the new section starts with one gentle curved edge (mask, `background: inherit`), like the curved layers on the right of the mark. Automatic for `.section--subtle`, `.section.inverse` and the section after them; `.layer` opts in the evidence band and footer. Same surface above the footer gets a hairline. Forced colours: a 1 px rule.
  - **Section labels** on the homepage: `p.eyebrow.eyebrow--layer[data-layer]` with a short solid bar, coloured by depth (1 purple, 2 ochre, 3 green). Homepage surfaces now alternate.
  - The preview server is `tools/serve.py` (no-cache), so reviewers never see stale CSS.
- **Evidence:** axe 0 violations in 68 runs; no overflow at 9 widths; all release labels fit at 320–1440 px. Mock options in `design/review/section-markers/`.

## ADR-R14 — Quality pass: plain dividers, release grid, smaller map, news first
> **Partly superseded** by ADR-R15: the homepage order (F1), five numbers → four (F3), the dashed next release and dashed "All partners" tile → solid outline and plain tile (F11).

- **Context:** Artur: "this is pretty bad, map of Europe is too big, no divider, lines, previous releases are not organized, we have decreased in quality, also news must be one of the main parts, on the menu and come before software". A web-designer critique (`design/review/quality-pass/`) named the causes: decoration competing with content (curves, label bars, three-colour accents), a sheared stack that read as disorder, an oversized map, and news buried below the fold.
- **Decision (supersedes the section layers, labels and sheared stack of ADR-R13):**
  - **Sections:** space plus one straight 1 px grey rule inside the container between same-surface sections (also after the hero); `.section--subtle` (evidence band, footer) gets straight hairlines; `.inverse` (releases) is the one dark band. No curves, eyebrow labels or brand-coloured lines; the nav underline is a solid 2 px brand line. `.panel--strata` and every three-colour stripe are removed.
  - **Release grid:** straight rows, one per year, newest on top, April/October column headers; current release solid, next dashed. `/releases/` shows Current and Next release cards instead of the dark band.
  - **Homepage order:** hero → News and announcements → numbers → Software → Partners → Where do you want to start? (visible heading) → Used for → Releases → Cite. News is first in the header menu. The homepage footer drops the news/partners band (`band="off"`).
  - **News section:** lead post with summary + 4 dated rows; RSS / Mailing list / All news in the section head; an upcoming-event row only when `event_date` ≥ today (no empty state).
  - **Partners:** one tile grid (name, kind, place) ordered by country plus a dashed "All partners →" tile; map cropped to Norway–Netherlands (`build_map.py` window 1–21°E, 50.4–64.2°N, 12 countries) and fixed at 14rem; hidden on the homepage below 760 px.
  - **SPE11 card:** the legacy screenshot (time step 0, no CO₂) is replaced with the OPM4 panel of the pyopmspe11 SPE11B 500-year comparison (MIT repo; `assets/img/external/pyopmspe11/SOURCE.md`; credit VERIFY).
  - Mobile: partner tiles 2-up, fifth evidence item spans the row; buttons may wrap below 400 px; page head with no rule drops the first section's top padding.
- **Evidence:** axe 0 violations in 72 runs (18 pages × light/dark × 1280/390), no console errors or failed requests, no overflow at 9 widths (320–1440). Homepage 1280 px: 5,189 px tall (was 6,145). Before/after shots in `design/review/quality-pass/`.

## ADR-R15 — Final-review round: coherence, evidence and completeness (F1–F13)
- **Context:** Artur asked whether this is the last proposal. The council's final review (2026-11-07) found stale text after 14 rounds, a weak hero proof, missing pages behind live links, no one-page summary and no single list of open items. Artur approved the fixes; the source of truth is `~/.copilot/session-state/b8bdf48f-1b7c-44a1-8322-0d4f52315303/files/final-review/DECISIONS.md`.
- **Decision:**
  - **F1 Homepage order:** hero → News and announcements → numbers → Used for → Software → Partners → doors → releases → Cite.
  - **F2 Proof line** in the hero replaces the platform and licence line: "Partners include Equinor, SINTEF, NORCE, TNO and OPM-OP · 122 publications · 23 releases since 2015".
  - **F3 Four numbers:** 23 releases, 136 contributors, 122 publications, 182 citations. The 1,210 keywords move to the OPM Flow page.
  - **F4 Review marks** (prototype only): `?review=off` hides the VERIFY chips and notes, remembered in the browser; a switch in the news bar; on by default; proposal screenshots taken with marks off.
  - **F5 Events** at `/events/` and `/events/YYYY/slug/`, under the Community nav item.
  - **F6 Breadcrumb** `Home › nav section › path`; the current page has `aria-current="page"`, the nav section `aria-current="true"`.
  - **F7 One `release-card`** from `releases.json` on the homepage, `/download/` and `/releases/`; dates labelled "Published" and "Announced"; one Applies-to badge style.
  - **F8 New prototype pages** for every live link that led nowhere (About, Software, Community, Contribute, Events, Publications, Search results, first simulation, 2026.10 announcement, a 2016 year archive, a 2016 legacy post and release, the archive index); a generated "Not prototyped" spec stub for any other link.
  - **F9** The preview server serves `404.html` and replays the sample redirects.
  - **F10** "Cite the software" links the Zenodo concept DOI `10.5281/zenodo.12637570` (VERIFY).
  - **F11** No dashed or segmented decorative lines; the hero image is framed and hidden at ≤ 760 px; page heads have at most one primary, one secondary and one text link.
  - **F12** Footer: a hidden h2 "Site map" with h3 columns; no VERIFY in headings; emoji hidden from screen readers.
  - **F13** Eight new page types (About hub, publications list, event, search results, contribute guide, year archive, legacy post, spec stub): **24** in total.
  - Docs: `docs/SUMMARY.md` (one page for the community and funders) and `docs/OPEN-ITEMS.md` (every open decision and VERIFY item, with owner, due milestone and the phase it blocks). One set of numbers everywhere: 23 releases, 136 contributors, 122 publications (73 + 49), 182 citations, 1,210 keywords, first release 2015.04.
- **Consequences:** Artur's standing decisions are unchanged (logo beside the original, News first, partners by country with TNO and a map, plain grey dividers, Cite last, design and specification only). Screenshots and the axe baseline must be redone with the F8 pages and marks off. User testing (R-15) is still not run, so the order and labels remain expert judgement until it is.
