# PR list — 2-redesign

Design phase (ADR-011): deliverables are documents and a static prototype, not production code. There is no git repo yet, so each "PR" is a deliverable. All paths are relative to `~/projects/opm-website/`.

| # | Deliverable | Path | Status |
|---|---|---|---|
| R-01 | Logo rebuild + variation family + brand sheet | `design/brand/` | done (Artur saw it) |
| R-02 | sRGB colour correction | ADR-R02; `design/system/tokens.json` | done |
| R-03 | Content strategy: messaging, voice and tone, homepage narrative, copy deck | `design/content/*.md` | done |
| R-04 | Content audit (CSV + findings F1–F7) | `design/content/content-audit.{md,csv}` | done |
| R-05 | Design tokens → CSS with contrast gate | `design/system/`, `prototype/assets/css/tokens.css` | done |
| R-06 | base.css + components.css | `design/prototype/assets/css/` | done; page-group duplicates merged into `components.css` (ADR-R07) |
| R-07 | Partial system + release-strata generator | `design/prototype/tools/build_partials.py` | done |
| R-08 | Homepage prototype | `design/prototype/index.html` | done |
| R-09 | 14 further page types (product, download, docs hub and article, research, cite, showcase, releases, release, keyword, news list and post, archive, 404, pattern library) | `design/prototype/**/index.html` | done |
| R-10 | IA: navigation, page types ↔ Hugo layouts (16, now 24 after R-23), tree test | `design/ia/` | done |
| R-11 | Wireframe annotations | `design/wireframes/README.md` | done |
| R-12 | Test plans + measured baseline (axe 0, budgets) | `design/testing/README.md` | done |
| R-13 | Hugo handoff | `design/handoff/README.md` | done |
| R-14 | PROPOSAL corrections (colours, slugs, `/package/`, feeds, keyword status) | `docs/PROPOSAL.md` | done |
| R-15 | Usability rounds: tree test, 5-second test, moderated tasks | people | open (needs participants) |
| R-16 | VERIFY chips resolved by named owners | `docs/OPEN-ITEMS.md` (register) + prototype | open; every item listed with a suggested owner and due milestone, owners not yet confirmed |
| R-17 | News prominence: top-level News, site-wide news bar, footer news, homepage News and announcements, pinned post on news list | `prototype/data/news.json`, `tools/build_partials.py`, `components.css`, `index.html`, `news/` | done (ADR-R09) |
| R-18 | Partners by country: homepage section, About › Partners and people page with contacts (TNO included), footer partners | `prototype/data/partners.json`, `about/partners/`, partials, `components.css` | done (ADR-R10); TNO contact + BigData location VERIFY |
| R-19 | `.stack` gap fix, header breakpoints 980/1200, 320 px reflow fixes; re-verified (axe 0/68) and re-shot | `base.css`, `components.css`, `content.css`, `design/review/` | done (ADR-R11) |
| R-20 | Partner map (static SVG), country jump links, logo slots, TNO as a regular partner | `tools/build_map.py`, `data/map-europe.json`, partials `partner-map`/`partner-index`, `components.css`, `about/partners/` | done (ADR-R12); logos being collected, BigData location VERIFY |
| R-21 | Release stack replaces the band figure; strata divider removed; section layers + labels (option C) | `build_partials.py`, `base.css`, `components.css`, `content.css`, `index.html`, `design/index.html`, `tools/serve.py`, docs | superseded by R-22 (ADR-R14 replaced the release stack, section layers and labels) |
| R-22 | Quality pass: plain dividers, release grid, `/releases/` cards, smaller map, news first (menu + homepage), partner tile grid + All-partners tile, SPE11 figure, mobile fixes; docs updated; re-verified (axe 0/72) and re-shot | `base.css`, `components.css`, `build_partials.py`, `build_map.py`, `prep_images.py`, `index.html`, `releases/`, `design/`, `brand/`, docs | done (ADR-R14); SPE11 figure credit VERIFY |
| R-23 | Final-review round (F1–F13): homepage order, hero proof line, four numbers, review-marks switch, `/events/`, breadcrumb and `aria-current`, shared `release-card`, F8 pages and spec stubs, 404 and redirects in the preview server, Zenodo concept DOI, no dashed lines, footer headings; docs aligned (copy deck, homepage narrative, messaging, IA with 24 page types, wireframes, testing, design README); new `docs/SUMMARY.md` and `docs/OPEN-ITEMS.md`; PROPOSAL updates | prototype (main agent, pages-b, pages-c), `design/` docs, `docs/` | in progress (ADR-R15) |
