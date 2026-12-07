# Implementation Log — OPM Website (opm-project.org v2)

## SESSION START — 2026-11-06T19:30:24Z
project:        opm-website
phase:          1-design
workflow-step:  build
branch:         main

## Entries
- 2026-11-06 — Study + legacy inventory (399) written. Council of 4 seats convened (IA/UX, visual, backend/platform, docs+challenger).
- 2026-11-06 — Stack matrix (calculator): Hugo 4.00, Astro 3.95, Docusaurus 3.25, MkDocs 2.95, Headless WP 2.95, WP 2.50. Initial run had a defect: variable `e` was shadowed by Euler's constant; recomputed with s1..s9.
- 2026-11-06 — PROPOSAL.md written; council reports copied to docs/council/. Artur decided: Hugo, OPM nginx, redesign before build, mailing successor later. ADR-001..010 recorded.

## SESSION — phase 2-redesign
- 2026-11-06 — ADR-011: design and specification only, no backend implementation. Phase 2-redesign opened.
- 2026-11-06 — Logo family rebuilt from the original (IoU ≥ 99.4%); the original is always shown beside the variations. Brand colours corrected to sRGB (ADR-R01, R02).
- 2026-11-06 — Content strategy written: messaging, voice and tone, homepage narrative, copy deck, and a content audit with findings F1–F7 (ADR-R06).
- 2026-11-06 — Design system done: DTCG tokens through a Python generator with a contrast gate; base and components CSS; partial system; homepage prototype shown to Artur at http://localhost:8765/prototype/.
- 2026-11-06 — Homepage axe found 22 target-size failures (strata labels as links); fixed by making the labels plain text, now 0 (ADR-R04). Fonts reduced from 153 KB to 119 KB by limiting the wght axis to 400–700.
- 2026-11-06 — Agents pages-b and pages-c built 14 more page types (0 axe violations each). Fixes on review: copy-button names and live region, install one-liner, BibTeX key, inline-code wrapping, home.css split out.
- 2026-11-06 — Agent css-merge put duplicated components into components.css once each. Checked with pixel diffs on 16 pages × 3 viewports, all changes intended. axe 0 in 64 runs. Total CSS 81.6 KB → 80.5 KB (ADR-R07: CSS budget measured as gzip per page).
- 2026-11-06 — Header search made to work without JS: a link to /search/ that JS upgrades to the dialog (ADR-R08). Final run: 64 axe runs at 0, no overflow, no console errors or 4xx. Contact sheet at design/review/contact-sheet-desktop.png.
- 2026-11-06 — Docs written: design README, IA, tree test, wireframes, testing plan with measured baseline, Hugo handoff. PROPOSAL corrected in §0, §4.3, §7.1, §8.4, §9.1, §9.2, §12.2, §12.6.
- 2026-11-07 — Artur: news and announcements must be easy to reach, partners clearly placed, TNO too. News made top-level with a site-wide news bar and footer news; homepage News and announcements + Partners by country right after the evidence band; new About › Partners and people page with contacts (ADR-R09, R10).
- 2026-11-07 — Fixes found in verification: duplicate landmark, header overflow with 7 items (breakpoints 980/1200), 320 px reflow, `.stack` gap bug (ADR-R11). axe 0 in 68 runs; screenshots and contact sheet re-shot; copy deck, IA, tree test (T11, T12), handoff, testing and PROPOSAL §4.2 updated.
- 2026-11-07 — Partners: TNO made a regular partner; static SVG partner map (Natural Earth, no tracking) and country jump links; logo slots ready for files with permission (ADR-R12).
- 2026-11-07 — Artur disliked the band figure and the broken three-colour divider. Release strata rebuilt as a sheared stack (one layer per year, April | October split by the fault); divider removed sitewide; no-cache preview server. Section markers mocked as A curved layers / B labels / C both; Artur chose C, now built with a pattern-library specimen (ADR-R13). axe 0 in 68 runs; all pages re-shot.
- 2026-11-07 — Quality pass after Artur's "we have decreased in quality": plain grey dividers, straight release grid, `/releases/` cards, smaller map, News first in menu and homepage, partner tile grid, SPE11 result figure (ADR-R14, R-22). axe 0 in 72 runs; all pages re-shot.
- 2026-11-07 — Final review (council re-convened, verdict yes-with-fixes). Artur approved F1–F13 (ADR-R15, R-23): homepage order with Used for after the numbers, hero proof line, four numbers, review-marks switch, `/events/`, breadcrumb and `aria-current`, shared release card, F8 pages and spec stubs, no dashed lines, footer headings. Docs aligned to one set of numbers; `docs/SUMMARY.md` and `docs/OPEN-ITEMS.md` written.
- 2026-11-07 — PROPOSAL aligned with F1–F13 (docs seat): §0 points to SUMMARY and OPEN-ITEMS, canonical numbers, News-first sitemap, F6 breadcrumbs, release-card and grid wording, hero lead and proof line (F2), D6–D10 in §16, new §14.1 user testing not yet run, §14.2 effort 13–20 person-weeks (estimate — builder to confirm), §14.3 launch plan, §14.4 success measures. 2026.04 "Published" = final tag date 2026-05-18. Copy deck §14 added for pages whose copy lives in the prototype (OI-28).
- OPEN — Tracked with owners and due milestones in `docs/OPEN-ITEMS.md`: usability rounds (R-15, OI-23) need participants; VERIFY owners (R-16); partner logo files (Artur collecting); launch scope (OI-01); logo variant use (OI-06); F8 page copy into the copy deck (OI-25, OI-28); builder and funding (OI-19).
