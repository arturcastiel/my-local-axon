# Implementation Log — Personal website v2

## SESSION START — 2026-11-16
project:        personal-website
phase:          1-preview
branch:         v2-preview

## Entries
- 2026-11-16 — Critique given (monotone sections, projects without visuals, pale fade-in, mobile photo before name, stats).
- 2026-11-16 — v2 built: Strata, WellRail, FaultSlide, ProjectFigure (6 SVG schematics), lib/scrollFx.js; hero coarse/fine
  mesh parallax and cursor refinement lens; new projects cpg2unstructured, CPG + Fault Fieldbook, certiroot (taken from the READMEs);
  stats now use verifiable counts (70+ OPM PRs, journal, publications, thesis awards). Verified desktop/mobile screenshots, no console errors.
- 2026-11-16 — Offline package written to C:\manipulation\website-v2 and verified over file:// with no errors. Local commit a910eb5.
- 2026-11-16 — Branch v2-variants: variant registry (?v=<id>) + preview-only dock ([ and ] keys, keeps the section).
  Five new parallax variants besides drilling: landscape (Surface → subsurface), zoom (Powers of ten), exploded (CSS 3D layer stack),
  panorama (Career cross-section, built only from the EXPERIENCE/EDUCATION data), flow (Streamlines, live particles in a well-pattern field).
  All six were verified on desktop and mobile with no console errors and no horizontal overflow. Offline package with chooser + thumbnails:
  C:\manipulation\website-variants (index.html → site.html?v=<id>). Local commit 1c945ee. Not pushed, not deployed.
- 2026-11-16 — Dock now switches in place (no reload; works in sandboxed previews), numbered picks 1–6, 'see effect ↓' jump. Verified in Windows Edge and Chromium. Commit 212b332.
- 2026-11-16 — Variant 7 'Flow model' (mix of 04 Exploded + 06 Streamlines): streamlines projected onto the CSS-3D grid floor (exact match to the browser's perspective, wells on grid cells, cursor = producer); Projects stack floods per layer in time-of-flight order along each channel, slowed at the fault. Verified desktop/mobile/reduced motion, in-place switching, 0 errors. Package updated (7 cards). Commit 28f5418. Not pushed, not deployed.
- 2026-11-16 — Feedback: the hero streamlines were repetitive and the hero LGR was not conforming (a second grid showed through); variant 3 was too busy; the variant 2 trap shape was not readable; wanted the fault in 3D; animations must not distract from the content. Changes:
  hero is now one conforming PEBI grid in all variants (PebiField: well rings plus cursor-grown refinement sites in a single Delaunay/Voronoi).
  Variant 8 'Composed': calm sections with no backdrop; pinned scenes between sections with the text in a solid bar (structural trap drawn after
  the Wikipedia anticline-trap references; 3D faulted block; powers of ten with the scale bar in the bar); the Projects flood stack is kept.
  Fixed duplicate React keys (interludes/Backdrop/Rail) that left stale DOM after switching. Verified desktop/mobile/reduced motion, skip buttons,
  switching across all 8 variants, file:// package (8 cards). Commit 7434400. Not pushed, not deployed.
- 2026-11-16 — Colour pass on variant 8 (user leans towards it). Audit: light sections barely alternate (paper vs alt 1.07), scene art washed out
  (top stratum vs paper 1.18, zoom lines at 3.5–25 % alpha), amber used for both the fault and the flood, canvases hard-coded and blind to CSS.
  Canvases, hero PEBI grid and flood stack now read CSS tokens and repaint live. Five palettes, scoped to variant 8 only: current (unchanged, pixel-
  checked), refined (same navy/teal/warm rock, firmer contrast and steps), core sample (lajolla/bilbao: cream, umber, rust; CO₂ in slate blue),
  seismic (vik: blue with red fluid), night (oslo: dark). WCAG checked (text ≥ 11:1, muted ≥ 5:1, accent ≥ 5:1). Switch with P / Shift+P or the dock
  swatches; ?p=<id>. Chooser lists direct palette links. Verified desktop/mobile, live switch = fresh load, other variants unchanged, file:// package.
  Commit 09ca564. Not pushed, not deployed.
- 2026-11-16 — User picked variant 8 + 'core' (brownish) palette as a candidate; asked for the AC logo to follow it, a 4th scene after
  Publications ("make something cool") and a line saying he is very good at finding uses for AI and automating things — as a new version.
  Variant 9 'Composed +' (composed-plus) = variant 8 + a pinned 3D embedded-fracture scene (Fractures3D.jsx: a gridded block; 4 fractures at any
  strike/dip, crossing, one curved, one shallow and unconnected; one segment per cell; pEDFM projection faces; fluid runs the network first, then
  soaks into the rock; narrow layout for phones) + hero 'AI · automation' callout (variant flag heroNote; variant 8 unchanged). Palettes now scoped
  by data-family='composed' so 8 and 9 share them. Logo: BrandMark draws the favicon geometry inline (brand.js) in --accent/--ink/--paper;
  default is pixel-identical (diff 0); favicon + theme-color follow the palette; ::selection uses the accent token. window.__PALETTE__ presets a
  palette. Standalone candidate (variant 8 + core, no dock): C:\manipulation\website-candidate-core\index.html, verified over file://. Variants
  package updated to 9 cards (previous one backed up in the session files). Commit ad21088, tag candidate-composed-core. Not pushed, not deployed.
- 2026-11-16 — Study (composed-plus, measured): scenes take 50 % of the desktop scroll (8.8k of 17.5k px, ~19 screens; mobile 26.5 screens,
  37 %); Projects is the longest section (2.6k px); preview bundle ships all 9 variants in one 297 kB JS chunk; hero portrait is a 90 kB SVG;
  core --fault as text is 4.47:1 (just under AA 4.5); og-image, favicon.svg/.ico files are still teal. Next candidates: shorter scenes
  (or fewer), featured top-3 projects, ship only the chosen variant, raster portrait, regenerate brand assets in the chosen palette.
- 2026-11-16 — Variant 9 rework (user: AI line too big; scene good but should be "more worth it"). Scene 4 rebuilt as a story on a pure
  module fractureNet.js (10 fractures, intersections, Dijkstra arrival times, matrix blocked by the seal, per-cell slice traces, pEDFM
  staircase, injector→producer route): outcrop traces on the solid block → 3D network (crossing, curved, dipping, buried) → one grid layer
  split per cell → sealing fracture projected onto cell faces → fluid races injector→producer to breakthrough while the isolated fracture
  and those behind the seal stay dry. Camera orbits/tilts with per-frame fit; mobile layout; step labels shortened to fit 390 px. Hero AI
  note is now one compact line (kicker + "I have a knack for putting AI to work and automating whatever repeats."). Checked current/core,
  1440/390, reduced motion, file:// package, 0 console errors; variant 8 unchanged. Package refreshed (backup in session files).
  Commit d30caa2. Not pushed, not deployed.
- 2026-11-16 — Standalone variant 9 (composed-plus + core, no dock): C:\manipulation\website-composed-plus\index.html, verified over file://.
- 2026-11-17 — Composed palettes: five light reds (brick, oxblood, terracotta, vermilion, crimson), Night dropped; core fluid
  #3d6f8f→#2d5fa6 (the old one blended to grey-teal over the beige stage). AI line: "Most teams are still guessing with AI. I find
  where it pays off, automate it, and teach people to use it." Hero numbers now a full-width 5-stat bar incl. 76 Scholar citations
  (manual; OpenAlex 74, h 5). Hidden until released: CPG + Fault Fieldbook, certiroot. Packages refreshed (variants, standalone).
  Commit 275966b. Icon options sheet (8 concepts) at C:\manipulation\website-icons\index.html, awaiting pick. Not pushed, not deployed.
- 2026-11-17 — Logo candidates: 15 icons in src/components/common/icons.js (Folded AC = A as anticline + C as recumbent fold,
  his pick direction after liking "Anticline A" but wanting AC; plus Faulted AC, AC tile/strata, Trap, Fault throw, LGR,
  nested LGR, EDFM, PEBI tile, frac stages). Preview switcher: ?i=<id>, I/Shift+I, dock row; favicon follows. Sheet with
  live links: C:\manipulation\website-icons\index.html (generator in session files/icons/sheet.mjs). Commit 81aacdf. Awaiting pick.
- 2026-11-17 — Trap AC logo candidates (he wants AC as a real rock formation with a trap): both letters drawn from the same
  folded beds (seal, reservoir, older rock); oil above one flat contact, water below; A's crossbar = the contact. Variants:
  trap-ac, trap-ac-dark, trap-ac-gas (gas cap + sandstone/shale textures), section-ac (letters cut from a sinusoidal
  cross-section, each letter its own anticline trap). Now 19 candidates; sheet + packages refreshed. Commit 7a6d7ac. Awaiting pick.
- 2026-11-17 — Direction chosen: crimson palette + Section AC logo (candidate 4). Hero mesh no longer red: new --mesh token
  (PEBI grid + portrait ring, defaults to --accent), crimson sets steel blue #46678f (alt: ultramarine #2c5fa8).
  New standalone candidate C:\manipulation\website-candidate-crimson\ (variant 9 + crimson + section-ac, mesh-options.png
  compares 6 mesh colours). Commit 7e4afa0, tag candidate-composed-crimson. Not pushed.
- 2026-11-17 — He prefers logo 3 (Trap AC, gas) on the site; candidate page website-candidate-crimson now presets __ICON__='trap-ac-gas'. Awaiting his approval.
- 2026-11-17 — OPM stat 70+ → 80+ merged PRs at his request (GitHub on 2026-11-17: 77 merged = common 67, simulators 6, grid 4; 30 open; 343 master commits; none in opm-tests under his account). DARSim moved to github.com/ADMIRE-Public/darsim (new version, ADMIRE group); tag now 'Former Main Developer', he is in its contributors list. Commit 68ed1e6. Candidate page keeps trap-ac-gas.
- 2026-11-17 — Logo decided: Trap AC with gas cap (trap-ac-gas) is DEFAULT_ICON; public/favicon.svg/.ico (16/32/48) + apple-touch-icon (180, full bleed) redrawn in crimson colours (generator: session files/favicon/{svg.mjs,raster.py}); theme-color #f7f7f5; BrandMark now swaps every rel=icon link (Edge kept the old .ico). Old logo stays as ?i=current. Commit 4d6d5d8.
- 2026-11-17 — DEPLOYED (owner approved). Previous live saved online as branch previous-site-2026-10-29 in
  arturcastiel.github.io (16a8bff) and src_website (ff44e20). Live defaults commit 146c92a (variant composed-plus,
  DEFAULT_PALETTE crimson; DEFAULT_ICON trap-ac-gas). main fast-forwarded to v2-variants and pushed (ff44e20..146c92a);
  npm run deploy → io master e492593, Pages built. Live check desktop + mobile: composed-plus/crimson, Trap AC logo and
  favicons, 80+ stat, DARSim → ADMIRE-Public, no preview dock, 0 errors, no 4xx.

- 2026-11-17: Link-preview card redrawn for the new design (crimson, Trap AC gas logo, steel-blue PEBI ring). Saved as public/og-image-2026-11.jpg (122 kB, new name so the WhatsApp/LinkedIn caches refetch); og:image and twitter:image updated. src 658c5dc; deployed as io 1aa1560. Generator: session files/og/{card.mjs,shot.py}.
- 2026-11-27 — Reconciliation (AXON): live assets (index-Cim6qzEi.js, index-BeEOttEM.css) = local dist built 2026-11-18 21:05 from main 043a080.
  The 7 commits 5fc5982..043a080 of 2026-11-18 (prerendered SEO metadata for the custom domain, portrait/mobile fixes, graphics
  fallbacks, still-graphics link, wellhead framing, geological handoff) were deployed but never logged here; local origin/main is
  still 658c5dc (not fetched), so they look unpushed to src_website.
- 2026-11-27 — Cloudflare Web Analytics: zone is DNS-only (apex A → GitHub Pages, www CNAME → arturcastiel.github.io), so automatic
  injection cannot run. Added the JS-snippet beacon (token 49e17695…d344, type=module; beacon falls back to querySelector, SPA
  tracking default-on) to index.html before </body>, plus SEO test "beacon exactly once". arturcastiel.com serves the HTML itself
  (www + github.io 301 to it), so the beacon reports under the configured site. Not built/committed/pushed/deployed — awaiting owner:
  npm run test:seo → commit → push main (incl. the 7 Nov-18 commits) → npm run deploy; then Cloudflare → Web Analytics → Manage site
  → setup = JS Snippet.
- 2026-11-27 — RELEASED Cloudflare Web Analytics beacon (owner approved; temporary AXON grants src_website → arturcastiel.github.io,
  cpg2python grant restored byte-exact after). Test gate first: test:seo 5/5; build diff vs live = beacon line only (JS/CSS hashes
  identical); headless desktop + mobile, live vs preview: same height/sections, 0 errors. src a9d1a3d pushed (658c5dc..a9d1a3d, incl.
  the 7 Nov-18 commits); deployed io 1fc6325..97e3e27 (rollback ref 1fc6325); live serves the beacon, page otherwise unchanged.
  ⚠ Not collecting yet: cloudflareinsights.com/cdn-cgi/rum answers the beacon's report with 404 (browser shows a CORS error; preflight
  is fine, normal UA too) — the Web Analytics site is still in Automatic setup. Owner action: Web Analytics › arturcastiel.com ›
  Manage site → JS Snippet installation; confirm the shown token = 49e17695…d344 (if different: update index.html + redeploy). Then
  re-probe: expect 204 + Access-Control-Allow-Origin.
- 2026-11-27 — Analytics LIVE: owner switched Web Analytics › arturcastiel.com to "Enable with JS Snippet installation"; the shown snippet
  is identical to the deployed one (token 49e17695…d344, verified in source + live page). Re-probe: RUM 404 at 13:23:44 (setting still
  propagating), then 204 + Access-Control-Allow-Origin for both reports at 13:24:22, 0 console errors. One test pageview recorded then.
