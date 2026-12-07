# Implementation Log — Fault Z-Slide (ZCORN throw)

## SESSION START — 2026-10-26T10:58:18Z
project:        fault-z-slide
phase:          0-spike
workflow-step:  build
branch:         main

## Entries
- 2026-10-26 — Project scaffolded after 3-round interrogation. Decisions →
  phases/0-spike/_decisions.md. Skeleton P0–P8 → masterplan.md. User chose: start with spike.
- 2026-10-26 — 0-spike: user authorised running the spike. `spike/z-slide` created in
  fault-projections; `spikes/z_slide_spike.py` → SPIKE PASSED (A vertical, B tilted: Δx=10,
  Δz=15 ⇒ dip-slip 18.03 m). find_i_faces juxtaposition correct; build_topology (D1) wrong.
  New gap P0.3: read_grdecl chokes on inline FAULTS. Details: phases/0-spike/01-study.md.
- 2026-10-26 — 1-prereqs: D1 implemented on cpg2python `fix/d1-fault-aware-topology`
  (shared `_fault_stack_faces`, exposed pieces → boundary, padded cell_faces 6+E, triangles).
  Found + fixed D4 (face_geometry diagonal heuristic; pinchout/tilted volumes wrong on main).
  Recorded D5 (mesh3d.face_edges unsupported on faulted grids).
- 2026-10-26 — Joint test with user, all green: cpg2python 492 passed; fault-projections
  214 passed / 1 skipped; smoke: all faulted decks + spike A/B closed, exact volumes;
  unfaulted grids byte-identical to main; spike re-run → build_topology = fault-aware (12).
  Committed 1eef539 (one commit, user choice). Not pushed.
- 2026-10-26 — P0.3 implemented on cpg2python `fix/grdecl-multirecord-keywords` (stacked on
  D1). Also fixed data-less keywords swallowing the next keyword. 3 new tests (fail on old
  reader). Slid spike deck with inline FAULTS + GRID/EDIT reads and builds. cpg2python 495
  passed; fault-projections 214 passed / 1 skipped. Committed 2d41127 (user approved).
- 2026-10-26 — P0.2 on cpg-fault-fieldbook `fix/ci-token-and-example-numbering`: CI failure
  confirmed (anonymous clone of private fault-projections). Token step via step-scoped
  GIT_CONFIG_* rewrite — verified locally (isolated git: fails without, succeeds with);
  actionlint 1.7.12 clean. Examples renumbered 01–18 (guide order). docs --check OK; fieldbook
  34 passed. Commits 9cbf066, ac0ef09 (local). User asked for more autonomy → proceed to 2-core.
- 2026-10-26 — Feature demo figures (out/feature_demos 01–05, incl. interactive 3D HTML).
  User asked "do we have to reprocess the grid after sliding?" → yes: slide = ZCORN edit; the
  derived grid (nodes/faces/fault pairs/areas) is rebuilt with read → from_grdecl →
  build_topology. Timed on Norne (46×112×22, 113,344 active): read 1.3 s, from_grdecl 0.8 s,
  but **build_topology raises NonMatchingZError (D2)** at i=4-5, j=2 — unmodified Norne.
  Impact: P1–P4 (pure ZCORN) unaffected; P5 juxtaposition/NNC report + any re-processing of
  real or tip-tapered slides (throw varying along strike ⇒ layer crossings) need D2 first.
  Candidate P0.4 before 3-pipeline — flagged to user.
- 2026-10-26 — User check "slid blocks must stay on the fault, not move right". Verified on
  spike A/B (corner-by-corner): COORD bit-identical; every corner on its pillar (≤1.4e-14 m);
  west block 0 motion; east corners on fault pillars move ALONG the fault (B: Δx +10, Δz +15,
  18.03 m), interior east pillars move straight down (Δx=Δy=0); east fault face on the fault
  plane (x-gap 0); fault areas conserved per side, W↔E contact 14,422 → 7,211 m² (B);
  thicknesses exact. Side effect of ZCORN-only on a TILTED fault: fault-adjacent east column
  volume −8.6…−9.7 % (column narrows with depth); all other cells 0 %. Vertical fault: 0 %.
  → P4/P5 should report per-cell volume change; P7 invariant: change confined to the
  fault-adjacent columns. 3D figure 05 redrawn at true positions (exploded view was plot-only).
- 2026-10-26 — Example 06: two sequential faults (out/feature_demos/06_*; decks + checks.txt in
  06_two_sequential_faults/). 9×4×3, both fault pillar lines tilted, F1 (i=3) slid 7 m then F2
  (i=6) slid 12 m → blocks W 0 / M 7 / E 19 m. Hanging wall = flood fill cutting only the slid
  fault, so sliding F1 carries F2 along (F2 throw stays 0). 16/16 checks: COORD + FAULTS
  unchanged in all decks; throws exact; F1→F2 == F2→F1 bitwise == one-shot block map
  (slides commute; P2 can compose); thickness exact; re-processed contact pairs == interval
  overlap on both faults at both stages. Volume change confined to columns bounded by a moved
  tilted pillar: i3 −3.0…−3.3 %, i5 +3.8…+4.2 % (widens), i6 −3.0…−3.3 % → −8.1…−8.8 % after F2.
  Implication for P2: a slide's volume footprint includes the *far* side of the moved block
  when another tilted fault bounds it (i5 here), not only the slid fault's adjacent column.
- 2026-10-26 — Fieldbook lessons 19 (sequential faults) and 20 (partial fault) on branch
  docs/z-slide-examples @ 59c3c57 (local, stacked on ac0ef09). New wiki page learn/z-slide.md
  + figures, README/coverage/limits rows. Partial fault (6×6×3, FAULTS on line 3 rows 0–3, tip
  pillar (3,4)): flood fill does not close a block → rigid slide impossible; tapered throw as a
  per-pillar field (8,6,4,2,0) applied east of the line keeps every non-FAULTS face welded;
  re-processed contact areas == analytic (trapezoids/triangles). Taper 15 m crosses DZ=10
  inside a face → NonMatchingZError (D2) — asserted as the current limit. Lessons need D1, so
  fieldbook pin moved to cpg2python 2d41127 / 0.3.0 (lock, pyproject, CI) — CI fails until the
  cpg2python stacked branches are pushed. Fieldbook suite 36 passed at pinned revisions
  (fault-projections main 0837f07). Figures: out/feature_demos/07_partial_fault{.png,_3d.html}.
  P2 design input: slide API needs a "tapered" mode (per-pillar throw field), not only rigid.
- 2026-10-26 — Lesson 21 (oblique fault) written, not committed: 8×6×3 vertical pillars, trace
  (300,0)→(600,600) 26.6° off J → staircase FAULTS 9 faces (6 X, 3 Y). Same FAULTS on (A) regular
  grid L=900 m and (B) adapt_grid pinned/barrier grid L=710.6 m (trace 670.8; faces_invariant).
  7 m rigid slide of the SE block (21 columns): COORD+FAULTS unchanged, opened faces == FAULTS,
  contact area == L×overlap exactly (A 27 % more than B), volumes unchanged. Figure 08 +
  docs/assets/z-slide/oblique-fault.png; wiki section, README/coverage/limits updated.
  Finding: adapt_grid with rim-to-rim traces ≥ ~30° off J regenerates FAULTS with a rim face
  (3,0,'Y') → faces_invariant False (main and spike). State saved → phases/1-prereqs/handoff.md.
- 2026-10-26 — Lesson 21 committed (87a1a06 vertical, then 7ef6ba0 dipping; fieldbook suite 37
  passed at pins before the dip; docs + lesson 21 re-checked after). User asked for dip: the
  staircase pillars keep tops on the trace and lean 40 m east by z=80 → fault dips 65.9° SE.
  B = adapt_grid stage 1 on the leaning grid (keeps lean; faces_invariant). Stage-2 polygon
  rejected: boundary="pinned" keeps the rim pillars (fault ends) vertical. Results: area/m A
  970.8 vs B 775.1 m²/m (A +25 %); contacts == area/m × overlap exactly; corner on fault pillar
  slides 7.83 m (Δx +3.5, Δz +7) — slip follows pillar lean, not pure dip; 27 moving cells
  next to the fault change volume −4.0…−1.6 %, fixed block unchanged. Figure 08 redrawn with
  x-z section. P2 input: rigid slide on leaning pillars = oblique slip along the pillar lean.
- 2026-10-26 17:0x — User: dip not visible, whole hanging wall should go down. Fix (fieldbook
  3223b93): grid 3 x 40 m, every hanging-wall pillar leans 75 m east at the base (footwall
  vertical) → dip 60.8° SE, 25 m slide is a rigid translation (29.5 m along pillars, no volume
  change). A 1007.5 / B 807.9 m²/m. Figure 08 redrawn: solid before/after 3D + south-face
  section. Full fieldbook suite 37 passed at pins. P2 lesson: rigid slide needs moving-block
  pillars parallel to the fault.

## Lesson 22: throw control around a fault tip
- Fieldbook commit (docs/z-slide-examples): lesson 22 `22_z_slide_throw_control` with cases A–F (profile linear/cosine + taper, far field whole-side/decay, hanging-wall share). Rigid slide past the tip refused (opens 4 non-FAULTS faces).
- All cases: COORD/FAULTS unchanged, only FAULTS faces open, volumes kept, contacts = analytic.
- Validated at pins (fault-projections main 0837f07): doctor OK, docs 23 pages, 38 passed.
- Figure 09 (`09_throw_control*.png/html`) in fault-projections/out/feature_demos.
- Open for P2/P3: library defaults (far field auto rigid/decay? kernel vs Laplacian decay? default share/profile?).
- DECISION (user): library defaults for the slide call: far field = auto (rigid if FAULTS close a block, else decay); decay method = both, kernel default + Laplacian option; hanging-wall share = 1.0 (footwall fixed); profile = cosine.

## Gallery: lessons 23–29 (slides × meshing, regridding, adaptation)
- User asked for 30+ cases combining both libraries; chose all 7 themes as lessons 23–29 and a
  fieldbook helper prototyping the planned slide API: `fieldbook/zslide.py` (`slide_blocks`,
  `slide_field`, `Throw` with table/per-horizon throws, kernel or Laplacian decay, cosine
  profile, hanging share, snap; checks `unwelded_faces`, `analytic_contacts`, `process`).
- 38 cases: 23 structural styles (5), 24 fault networks (5), 25 fault data inputs (6), 26 throw
  definitions (6), 27 reservoir questions (6: Allan, SGR→MULTX/Y, connectivity, ensemble,
  well tops), 28 regridding (6), 29 export workflows (4). Each asserts COORD/FAULTS kept, only
  FAULTS faces open, contacts = analytic (or the predicted wedge on tilted pillars).
- Snap generalized: reads both walls at every chain pillar (throw already on the fault counts),
  tol 1e-9·max|zcorn|, pass cap → RuntimeError. 2×20 m == 1×40 m. P2 input: snap is not
  linear in the throw (restoration exact only while inactive).
- Figures 10–16 (`out/feature_demos/1x_*.png/_3d.html`), docs page `learn/gallery.md`, assets
  `docs/assets/gallery/`, README/coverage/limits updated.
- Upstream gaps (candidate library tasks): `faults_after` rim faces / missing ring-closing face
  / merged chains; rim path edge spur in `path_to_faults`; multi-trace `adapt_grid` needs equal
  vertex counts; facet/polygon targets taper at every facet tip; pinned rim pillars on fault;
  `vtk` `%.6g` precision, no .vtu/.pvd, `faults_from_deck` ignores INCLUDE, `adapt_deck` merges
  FAULTS groups; cpg2unstructured: inactive/pinch-out beside a slid fault → NonMatchingZError.

## 2026-10-27 — Everything on main, repos cleaned
- User asked to push everything to main, simplify docs, add the examples, and clean the repos.
- Fieldbook 56bdc24 (v0.2.0): README rewritten (quick start + one table of 29 examples);
  tools/figures/make_figures.py regenerates figures 06-16 from the lessons (extra .[figures]);
  snapshot figures 01-05 in docs/assets/z-slide/background with a "How it started" section.
  45 tests passed locally. Fast-forward of main (lessons 19-29, CI token step).
- cpg2python main 897040d (v0.3.0: D1/D4 + P0.3 + README), fault-projections main 5015aa2
  (v0.1.0, README). Both CI green.
- Clean-up: all branches except main deleted locally and on GitHub (no open PRs); unmerged
  branches kept as archive/* tags; spike/z-slide → tag archive/spike-z-slide.
- Open: fieldbook CI fails until the user sets FAULT_PROJECTIONS_TOKEN (read-only PAT).

## 2026-10-27 — Phase 2-core: zcorn_ops merged, slide API in PR
- User chose the core slide API plus all gaps (ADR-201…206 in phases/2-core/_decisions.md).
- cpg2python PR #47 merged: `zcorn_ops` (P1) + 6 previously unbound exports.
- fault-projections PR #2: `slide.py` (Throw, slide_grid, slide_deck, SlideResult report,
  fault_blocks). Matches the prototype on 8 cases; ring with outside hanging wall fixed.
- Two background agents: D2/inactive/pinch-out (cpg2python), gallery gaps (fault-projections).

## 2026-10-28 — Phase 2-core complete: releases v0.4.0 / v0.2.0 / v0.3.0
- fault-projections PR #3 merged (gaps 1–8). CI on newer scipy broke the ring test: Dijkstra
  tie-break on diagonal lattice steps. Fix: `stitch_path` resolves 2-edge ties I-step first
  (matches `targets._lattice_path`); `targets_from_polygon` drops weights ≤ 1e-9.
- cpg2python PR #48 merged (D2): Faces.loops, segment crossings, intersection nodes in k-faces;
  Norne 0 open cells, closure 1.2e-12. Releases: cpg2python v0.4.0 (PR #49, 7d98aeb),
  fault-projections v0.2.0 (PR #4, 353b049, new CHANGELOG, needs cpg2unstructured>=0.4.0).
- Fieldbook PR #1 → v0.3.0 (8f5a1ad): zslide.py over slide_grid; lessons 20/25/26/28 assert the
  D2 behaviour (15 m taper: 10 faces with intersection nodes; inactive cell → boundary faces);
  pins + inventory; docs/functions/fault-slide.md; limits rewritten (fixed vs still open).
  Steep-trace limit verified fixed (9/9 cases faces_invariant True). Merged with CI red only
  for the missing FAULT_PROJECTIONS_TOKEN secret; 45 tests + 29 lessons pass locally.
- Clean-up: worktrees removed, merged branches deleted (local + remote), /tmp files removed.

## 2026-10-28 — Phase 3-pipeline complete: fault-projections v0.3.0, fieldbook v0.4.0
- fault-projections PR #5: `adapt_deck(slide=, slide_options=)` + P7 validation tests (tilted
  pillars, slide_deck leaves FAULTS, Norne two-fault deck). Guide J.1 + rebuilt PDF. 274 tests.
- PR #6 release v0.3.0 (7222fc4), tag + GitHub release.
- Fieldbook PR #2 → v0.4.0 (4b09559): lesson 30 deck_slide_workflows (adapt+slide in one call;
  Norne slide_deck), lessons 23–29 without interior/close_ring (verified no-ops), pins 0.3.0.
  46 tests + 30 lessons pass locally; CI red only for the missing secret.
- Clean-up: branches deleted, all repos main-only, no open PRs, /tmp/norne removed.

## 2026-10-28 — Phase 4-limits complete: fault-projections v0.4.0, fieldbook v0.5.0
- fault-projections PR #7 (247507e, tag + release v0.4.0): `live_faces` + faces_invariant on
  live faces (L-shape fix); `adapt_grid/adapt_deck(top_trace=)` two-stage dipping faults in one
  call, `surface_top_trace`; `viz.plot_slide`, `write_slide_png`, `slide_deck(png=)`.
  283 passed / 1 skipped, CI green.
- Fieldbook PR #3 (8b04e9d, tag + release v0.5.0): lesson 30 C (65° polygon, top_trace="auto",
  15 m slide, volume −1.2 % vs wedge), B PNG optional, lesson 25 uses top_trace (identical
  output); docs + pins 0.4.0 + inventory. 46 tests (30 lessons) pass; CI red only for the secret.

## SESSION RESUME — 2026-11-04T10:16:45Z
project:         fault-z-slide
phase:           4-limits
workflow-step:   done (4-limits complete; next phase not chosen)
branch:          main  (git: main  ✓ — fault-projections 247507e v0.4.0 · cpg2python 7d98aeb v0.4.0 · fieldbook 8b04e9d v0.5.0; all clean, = origin)
shadow:          fresh:0 stale:0 branch-stale:0 (index empty)
reviewer:        no PR in review
prohibitions:    8 active (project seeds; 4-limits has no _dont-do.md)
open:            fieldbook secret FAULT_PROJECTIONS_TOKEN still unset — CI red (last run 2026-10-28)


## SESSION START — 2026-11-05T09:29:55Z
project:        fault-z-slide
phase:          5-dip
workflow-step:  build
branch:         feat/fault-dip

## 2026-11-05 — Phase 5-dip: fault dip angle + 4-limits open items (local, uncommitted)
- User: new top priority — set a fault's dip angle by tilting pillar COORD, adjacent pillars
  modified smoothly, no degenerate cells; fix the rest; full autonomy grant ("test prove").
- fault-projections feat/fault-dip: dip.py (Dip/dip_grid/dip_deck), Throw.layers + deck K
  range, realized_throw(horizon), Z-only error, surface_top_trace MST order, adapt
  polish="auto" + min_jacobian. 303 passed (2 local matplotlib-3D failures, also on main),
  ruff + mypy clean. ADR-501..506. Push/PR pending user OK.
- Local commit 467c2a5 (feat/fault-dip); review findings fixed (local pin, blind-fault report horizon); 304 passed.
- PR #8 merged (75f6dd2), CI green. Push needed the gh credential helper (stored git credential = thevilman).
- Docs (user: properly documented, several honest examples): fieldbook PR #4 merged (c3c2643,
  v0.6.0, lesson 31 cases A-J incl. Norne; learn + method pages, figures; 47 passed, strict
  build OK; CI red only for unset FAULT_PROJECTIONS_TOKEN). fault-projections PR #9 merged
  (977c95c, examples/dip_fault.py + smoke test; CI green). Lesson 31 re-run on main: all pass.

## 2026-11-05 — Phase 5-dip: stress cases + fault zones (shipped)
- User: 15+ stress cases mixing dip with other features; BEFORE/AFTER photos of all; -D/+D
  fault zones (select; optionally confine); default whole domain with a fixed grid outline.
- Bugs found and fixed in fp: plan-only dip gate (3-D hex gate added), slide had no shape gate
  (min_jacobian), Shepard spread strained rigid hanging wall, S-trace slide tear, T-junction
  pinch, sheared-grid roller rim, twisted-face zone distance (21.7 m on Norne), coincident-fault
  ties. fp PR #10 (b4a9f04) + #11 mypy fix (48dd1ec), CI green.
- Fieldbook PR #5 merged (ba7960d): lessons 32 and 33, 3 pages, 33 PNGs; CI workflow pin was
  stale (247507e) → 48dd1ec. Honest change: Norne BC 65° middle pivot now fails the stricter gate.
- Fieldbook PR #6 merged (8f84205): Workflows section — chooser + 8 task flowcharts (stair-step,
  full 3D, 2D/2.5D deformation, slide, slide + pillar shift, dip angle, zones, field deck), 7 computed
  before/after illustrations, at-a-glance; tools/figures/workflows.py; every page code block executed;
  README/home gallery; DipResult.slide doc row fixed (dip_grid fills it; res.grid = dip alone).
- Fieldbook PR #7 merged (a03c6ad): limit documented — a full-3D staircase (dipping fault) cannot be
  slid (slide_deck: SlideError, 3 parallel lines); slide it via workflow 5 A (adapt_grid top_trace=auto,
  45.1°/15 m) or B (dip_grid slide=, 45.0°/15 m). Vertical 3D faults slide (K range → layers); horizontal refused.
- Fieldbook PR #8 merged (1d9965f): CI green via read-only deploy key on fault-projections
  (secret FAULT_PROJECTIONS_DEPLOY_KEY) + .gitattributes (*.grdecl -text) for the Windows hash test.
- cpg2python PR #50 merged (09affc9): morph_pillars zeroed a pillar's base move when its top target
  was already met (route A on a plane whose top trace lies on a pillar line stayed 90°, ok=True).
  Regression test added; fault-projections 328 passed and fieldbook 49 passed with the fix.
- Fieldbook PR #9 merged (a5d20f0): workflow 9 (slide a 3D fault surface: vertical as projected,
  dipping via routes A/B, horizontal refused), ill-9/flow-9/why-pillars/concepts, index
  "What the workflows cannot do", full-3d 355/445 correction, pin cpg2unstructured 09affc9.

## SESSION RESUME — 2026-11-11T12:55:19Z
project:         fault-z-slide
phase:           5-dip
workflow-step:   done (5-dip shipped; v0.5.0 release not yet asked)
branch:          main  (git: main  ✓)
shadow:          fresh:0 stale:0 branch-stale:0
reviewer:        no PR in review
prohibitions:    9 active (0 promoted)

## 2026-11-11 — Workflow 5 NNC benchmark (Flow passed; ECLIPSE pending)
- Owner requested a small model checking faults, NNCs and simulator results for slide +
  pillar shift, then a detailed document. Added fieldbook tools/benchmark_workflow5_nnc.py,
  tests/test_workflow5_benchmark.py and docs/workflows/nnc-benchmark.md (linked from workflow
  5 and the wiki navigation). No library implementation changed; no commits or pushes.
- Ten 6x2x4-cell cases: baseline, routes A/B dip, throws 5/10/15 m, MULTFLT 0.5/0 and NONNC.
  Independent interval/pillar-area reference agrees with library topology; Flow 2025.10
  generates exactly the expected pairs (15 m: ten cross-layer NNCs), and independent
  half-transmissibility calculation agrees to max 4.814e-7 relative error. MULTFLT=0.5
  halves each T; MULTFLT=0 and NONNC remove flow connections; both settle to zero rate.
  Global water balance max 3.829e-8 relative; all cases reach 30 days. Eight tests, ruff,
  docs links and strict MkDocs 1.6.1 build pass.
- Separate findings: route A's requested 60-degree plane fits approximately (actual pillar
  normal-section inclinations 63.869..67.744); route B is exactly 60 degrees. Teaching
  write_deck/faults_text appends FAULTDIM in GRID, rejected by Flow; benchmark uses separate
  grid/fault includes and FAULTDIM in RUNSPEC. Neither finding was hidden or fixed upstream.
- Delivered checked ZIP C:\manipulation\workflow5-nnc-benchmark-2026-11-11.zip, extracted
  under C:\manipulation\workflow5-nnc-benchmark-2026-11-11\workflow5-nnc\.
  BENCHMARK.html/md, three figures, ten decks, Flow results, comparison CSVs, manifest,
  SHA256.json and reproduction script. Source evidence: fieldbook output/workflow5-nnc/.
- NEXT: owner runs ECLIPSE 100, ideally all ten, priority B_THROW15/A_THROW15/B_HALF/
  B_SEALED/B_NONNC, preserves inputs and returns EGRID/INIT/SMSPEC/UNSMRY/UNRST + PRT.
  Commercial ECLIPSE acceptance remains unverified. No claim for tips/branches/blind faults,
  inactive/pinch neighbours, field-scale warping or multiphase displacement.

## SESSION RESUME — 2026-11-16T07:47:38Z
project:         fault-z-slide
phase:           5-dip
workflow-step:   done (5-dip shipped; v0.5.0 release not yet asked)
branch:          main  (git: main  ✓ — fp 48dd1ec · cpg2python 09affc9 · fieldbook a5d20f0 + uncommitted NNC benchmark)
shadow:          fresh:0 stale:0 branch-stale:0
reviewer:        no PR in review
prohibitions:    9 active (0 promoted)
