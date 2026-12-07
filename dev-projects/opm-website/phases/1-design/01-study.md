# Study — 1-design · OPM website v2
Updated: 2026-11-06 · Method: live fingerprint (curl), WordPress REST API snapshot, GitHub org scan, 4-seat expert council
Codebase: ~/projects/opm-website (greenfield) · Proposal: ~/projects/opm-website/docs/PROPOSAL.md

## Goal
Replace https://opm-project.org/ with an extendable, modular, long-lived site that never loses legacy
posts/URLs/files and makes OPM's importance obvious.

## Current site — facts (measured 2026-11-06)
| Area | Finding |
|---|---|
| Platform | WordPress 7.0.7 on nginx, theme Twenty Fourteen (2013), plugin gallery-images (Huge-IT), jQuery 3.7.1 + migrate, isotope, colorbox |
| URLs | Plain permalinks only: `/?p=ID`, `/?page_id=ID`, `/?page_id=ID&page=N` (5 paginated tutorials: 853, 780, 405, 294, 197), `/?feed=rss2` |
| Content | 87 posts (2015-10 → 2026-09), 34 pages (flat; only Tutorials has children), 1 category, 4 unused tags, 10 authors |
| Media | 278 items: 162 PDF, 92 PNG, 16 PPTX, 3 MP4, 3 JPEG, 1 zip, 1 rtf; ≥250 MB (only 72 report size) |
| Blocks | Gutenberg: paragraph 189, heading 37, list 27, code 11, preformatted 10, file 6, table 5, image 5, details 3; 7 iframes/videos |
| Links | 81 internal `?page_id=`, 13 `?p=`, 185 to mailing-list archive, 98 doi.org, 54 github.com |
| Mailing list | Mailman 2 (`/cgi-bin/mailman/listinfo/opm`, Python-2/EOL) + pipermail archive `/pipermail/opm/` on the SAME host (2015-11 → 2023-11) |
| Perf | HTTP/1.1, no cache headers, 16 scripts + 12 stylesheets on home |
| Security | No HSTS/CSP/X-Frame headers; `xmlrpc.php` open (200); REST API enumerates 10 user accounts |

## Ecosystem assets to leverage
- opm-simulators: 28 GitHub releases, 136 contributors, cadence YYYY.04 / YYYY.10 (2026.04 final, 2026.10 RC).
- opm-common: ~1,322 keyword JSON definitions → auto-generated Keyword Explorer.
- opm-reference-manual: ODT parts → PDF per release.
- opm-publications, opm-data, opm-tests, pyopmspe11 (Sphinx), ResInsight-UserDocumentation (Hugo + relearn).

## Artifacts
- `docs/legacy-inventory.csv` — 399 legacy items (87 posts, 34 pages, 278 attachments) with legacy URL, dates, slug, parent, pagination flag.
- Council reports: session files `council-*.md` (IA/UX, visual, backend, docs+challenger) — synthesized into PROPOSAL.md.

## Risks
- Query-string legacy URLs cannot be redirected by plain static hosts (GitHub Pages) → needs nginx map / edge rule / JS fallback.
- Mailman 2 + pipermail on same host → cutover must keep `/pipermail/` and `/cgi-bin/mailman/` reachable.
- Media volume (~0.5–1 GB) must stay out of git while keeping exact `/wp-content/uploads/` URLs.
