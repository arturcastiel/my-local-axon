# Decisions (ADRs) — 1-design

Source: `~/projects/opm-website/docs/PROPOSAL.md` (+ `docs/council/*.md`). Status: accepted = Artur confirmed or a hard user requirement; proposed = validated in 2-redesign.

## ADR-001 — Static-first site on a framework-independent content contract · ACCEPTED
- Context: the site must be modular and grow for 10+ years. The SSG is the least durable layer.
- Decision: content is Markdown + YAML front matter; data is generated JSON; everything is validated by JSON Schema in CI; generators are Python CLIs. The SSG only reads `content/`, `data/` and `publications/`. A swap rewrites `site/` only.
- Consequence: typed checks run in CI rather than in the framework; there is a small shortcode set with plain-Markdown fallbacks.

## ADR-002 — Site generator: Hugo · ACCEPTED (Artur, 2026-11-06)
- Matrix (AXON calculator, weights out of 100): Hugo 4.00 · Astro+Starlight 3.95 · Docusaurus 3.25 · MkDocs/Zensical 2.95 · Headless WP 2.95 · Modernised WP 2.50.
- Why: single pinned binary, OPM precedent (ResInsight docs), lowest maintenance with bus factor ≈ 1, content adapters, native versions.
- Mitigations: JSON Schema in CI, islands via Hugo `js.Build` (esbuild, no npm tree), in-house slim theme on shared tokens.
- Revisit trigger: a funded JS-capable web owner, or interactivity well beyond the Keyword Explorer.

## ADR-003 — Production hosting: OPM nginx, static only · ACCEPTED (Artur, 2026-11-06)
- Why: the only option with one-hop query-string 301s (`map $arg_p/$arg_page_id`), large media at exact `/wp-content/uploads/` paths, pipermail on the same host, and full header control.
- Deploy: pull-based (systemd timer, attestation verify, atomic symlink), so no production write credential lives in GitHub. PR previews go to Cloudflare Pages.
- Plan B: Cloudflare Workers + R2 generated from the same `redirects.yaml`.
- Open: two named host admins and the DNS controller.

## ADR-004 — Zero-loss legacy policy · ACCEPTED (core requirement)
- `redirects.yaml` is the single source; it generates the nginx map, edge rules and `/legacy.js`. Checks: unique keys, targets exist, no chains, every wp_id mapped exactly once.
- Frozen paths: `/wp-content/uploads/**`, `/pipermail/opm/**`, `/apidoc/**`.
- Posts are kept verbatim. Living docs are rewritten, with the original kept at `/archive/` behind a banner. Paginated tutorials are merged, with `#part-N` anchors.
- CI redirect suite (399 rows) plus a parity report; a nightly production probe.

## ADR-005 — Media outside git · PROPOSED
- Versioned EU object storage (canonical) plus a second institutional copy, synced with rclone. `media/manifest.json` (sha256, bytes, wp_attachment_id) lives in git. New files go to `/files/YYYY/`.

## ADR-006 — Snapshot external data via bot PRs; offline production builds · PROPOSED
- `data-refresh.yml` runs daily and on dispatch. It fetches with ETags and a read-only token, filters drafts, normalises tags, validates, and opens a bot PR. Builds use `--network none`.

## ADR-007 — Design direction "Cross-Section" · PROPOSED (validate in 2-redesign)
- Logo-derived tokens (`#460062`/`#CD9022`/`#47763A`); prose links always underlined; ochre used as fill only.
- Colour maps: viridis / Plume / PRGn / Okabe–Ito.
- Fonts: Source Serif 4 / Sans 3 / Code Pro.
- Signature elements: evidence band and Release Strata.
- Targets: WCAG 2.2 AA, JS ≤ 30 KB, LCP < 2 s.
- **Partly superseded (2-redesign):** the colours by ADR-R02 (sRGB #510064 / #E19101 / #1B7732); the Release Strata by the straight release grid (ADR-R14, R15). The evidence band, fonts and targets stand.

## ADR-008 — Redesign before build · ACCEPTED (Artur, 2026-11-06)
- The proposal remains a proposal. 2-redesign (IA validation, content strategy, design system, wireframes, hi-fi mock-ups, static prototype, usability tests) comes before any implementation.
- The launch scope is fixed at the end of 2-redesign.

## ADR-009 — Mailing list · PARTIAL
- Accepted: freeze the pipermail archive byte-for-byte; `listinfo` → 301 to `/community/mailing-list/`; exclude mbox files that expose addresses.
- Deferred (Artur): the successor (GitHub Discussions vs Mailman 3/Discourse).

## ADR-010 — Keyword Explorer: three-source status, post-launch · PROPOSED
- Sources: parser JSON (opm-common), simulator support lists (opm-simulators), and the manual. Status values: supported | partial | unsupported | parsed-only | OPM-specific.
- Pages exist for the latest release and `next` only; older releases appear as `since`/`changedIn` data plus diff pages.
- Lenient parser, because 4 of 1,252 master files are not strict JSON.

## ADR-011 — Project scope: design + specification, not backend implementation · ACCEPTED (Artur, 2026-11-06)
- Decision: this project delivers the **project** (proposal, IA, content strategy, design system, wireframes, hi-fi static prototype, and test plans) plus a complete **specification** for the backend/platform (hosting, redirects, CI, security, data pipeline, migration).
- Out of scope: implementing the backend (nginx config, deploy, CI workflows, data bots, migration converters) and building the Hugo site. Those are handed off to whoever implements, using PROPOSAL.md §7–§11 and design/handoff/.
- Consequence: phases 3–8 in the roadmap are an implementation hand-off plan, not work in this project. The static prototype is plain HTML/CSS with no build step.
