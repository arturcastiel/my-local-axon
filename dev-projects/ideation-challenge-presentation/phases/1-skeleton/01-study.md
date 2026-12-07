# Study — 1-skeleton (context digest, 2026-11-16)

## 1. The challenge (source: /mnt/c/manipulation/ideation)
- TNO **Ideation Challenge 2026**, project **"Updating fault position in data assimilation"** (paper v4 acknowledgements; funded by TNO through the challenge).
- Research question (paper-v2/sections/p1-introduction.tex): *Can the position, strike, dip and throw of a fault be updated by ensemble data assimilation on a fixed corner-point grid?*
- People (paper v4): Artur Castiel Reis de Souza, **Sławomir Szklarz** ("Sławek", owns the ERT / ES-MDA workflow and the 23 cases), Eduardo Barros — all TNO Utrecht.
- Pitch deliverables (study/05-problems-index.md): **D1** grid-independent fault parameterization · **D2** DA workflow · **D3** report.
- Proposed experiments (diagrams/fig06): E1 forward-map continuity · E2 operator comparison in ES-MDA · E3 dip · E4 throw (+ taper, juxtaposition, vs MULTFLT) · E5 structure vs properties · E6 observation design · E7 localization · E8 application (CCS / geothermal). Mapped to 33 problem cards S/A/B/C/T.
- Starting point (fig04): 23 existing ERT cases, 100-member ES-MDA; staircase vs morph; truths 101/54/408.
- Software stack (fig05): cpg2unstructured → fault-projections → forward-model jobs → ERT/Everest + OPM Flow; fieldbook for lessons.
- Paper v4 title: "Moving faults inside fixed corner-point grids for ensemble data assimilation: dip, throw and the limits set by model error". Abstract: moved grid (pillars moved/tilted for position+dip, ZCORN for throw); every member same cells; one-layer TV 31–49 % lower with moved grid only without the on-fault point; three-sand model, 11 200 member grids of 28 ES-MDA runs all valid; data identify mainly whether throw > 10 m shale; posterior throw 14.4–15.1 m (default prior) vs 11.6–12.7 m (low prior); strike ≈10° off; model error, more than operator choice, limited what the data revealed. → **Part 2 material (Sławomir's), not Part 1.**
- Figures: diagrams/fig01–06 (png/svg/pdf); paper-v2/figures (v2_setup, v2_response, v2_posterior, v2_sensitivity, pilot_response, errors_12, posterior_traces, throw_contact, da3d_*, library_pipeline, library_steps, workflow, concept); study/figures/problem_map.png, truth_plumes.png; study/pilot/a1_*.png.
- No event date, audience, slot length or format requirement found.

## 2. The libraries (Part 1)
- **cpg2unstructured** 0.4.0 (repo cpg2python): GRDECL/EGRID I/O, corner-point topology/graph, `morph_pillars`, validity, conversion; NumPy + resfo (SciPy optional). Fix PR #50 unreleased.
- **fault-projections** 0.4.0 (0.5.0 unreleased): projection (`fault_faces_for`, `project_fault_surface`, `faults_text(_3d)`), adaptation (`adapt_grid/adapt_deck`), slide (`slide_grid/slide_deck`, `Throw`), dip (`dip_grid/dip_deck`, `Dip`), zones (`fault_zone/write_zone`). Open: FAULTDIM-in-GRID bug in write_deck/faults_text (card T1).
- **cpg-fault-fieldbook** (v0.6.0 untagged): learn/ 9 pages, functions/ reference, cases/ 3, workflows/ 9 + NNC benchmark (uncommitted), 33 example lessons, 7 test files.

## 3. The nine workflows (docs/workflows/*.md) — numbers for the animations
| # | Workflow | Writes | Calls (order) | Numbers |
|---|---|---|---|---|
| 1 | Stair-step | FAULTS | read_grdecl → build_topology → projected_topology → project_polylines → stitch_paths → path_to_faults → faults_text (shortcut fault_faces_for) | 15 faces; 750 m staircase for a 511 m trace (1.47×); 1.35× at every resolution (lesson 28) |
| 2 | Full 3D | FAULTS (X,Y,Z) | project_fault_surface / project_faceted_surface / project_quad_mesh_surface → faults_text_3d | 45° plane → 48 X + 16 Z; top trace only → 8 |
| 3 | 2D/2.5D deformation | COORD (+FAULTS regen.) | targets_from_polyline → adapt_grid(boundary="pinned", polish="barrier") → 4 gates (evaluate min_sj=0.3) | pillars ≤29 m; 15 faces; 0 m depth change; plane ≤72 m; 1.062×→1.024× |
| 4 | Slide | ZCORN | faults_from_deck / fault_faces_for → Throw(...) → slide_grid / slide_deck → ok, opened, unexpected | 20 m rigid drop, 8 faces, all expected; tip fade to 0 |
| 5 | Slide + pillar shift | COORD then ZCORN | A: adapt_grid(top_trace="auto", boundary="slide") → slide_grid; B: dip_grid(Dip(60), slide=Throw) | A: 8 faces, 0 unexpected, ≤2.05 % ΔV; B: 60.0°, dip ≤21.7 %, slide ≤11.1 % ΔV |
| 6 | Dip angle | COORD | Dip(...) → dip_grid → gate → realized_dip, volume_change | x=400 m → 60.0°; decay=150 → 60.0° local; ≤21.65 % ΔV; 15° refused / 30° passes; bisect 45° for 35° |
| 7 | Zones | nothing / local | fault_zone(D, hanging_side) → write_zone (FLTZONE) / zone= | D=100 m: 96+96 cells; dip unconfined 480/768 moved vs confined 192, 0 outside, 60° |
| 8 | Field deck | separate INCLUDEs | intake → faults_from_deck → adapt/slide/dip_deck or write_zone → gates, round-trip → human adds INCLUDE | master never rewritten; INCLUDE ≠ validated deck |
| 9 | Slide 3D surface | ZCORN (+COORD if dipping) | vertical: project → slide_deck; dipping: route A / route B; horizontal: refuse | 48 X, 10 m; blind K1–3: 24 faces 10/7.5/2.5/0 m; 45° → 48X+16Z refused; A 45.1°, B 45.0° (≤15 m off), slide 15 m; flat 64 Z refused |
| NNC | Benchmark (W5) | — | OPM Flow 2025.10 on returned geometry | expected pairs, 0 unexpected; route A real inclinations 63.869–67.744°; ECLIPSE not run |

Synthetic grid: 16 × 8 × 6 cells, 50 m × 50 m plan, 15 m layers, top 2000 m; sections along J = 4 (y = 150 m), true scale.
Figures: docs/assets/workflows/ chooser, concepts, at-a-glance, flow-1…9, ill-1…9, ill-2-slide-limit, why-pillars (PNG).

## 4. The v25 base (C:\manipulation\delivered\PH-Flash-v25.html)
- Reveal.js (2011–2026 line) 1280×720, margin .035, no transitions, hash + fragmentInURL, controls on edges, progress/slide numbers off.
- KaTeX 0.16.11 inline (typesets \( \) before deck code); fonts Geologica (headings) + Plex (body) inline base64.
- Palette: --ink #0a0e29 · --muted #3c4260 · --blue #123eb7 · --navy #002484 · --mist #e8edfa · --line #c5cde6 · --lime #d6f548 · --warm #bf3f12.
- Furniture: `data-topic` running head, `data-source` footer, `.bookend` navy title/closing, `.panel`, `.navy` card, `.content` box (left/right 56 px, top 208 px), `.cols`, `.three`, `.metric`, `.eyebrow`.
- Animation: `[data-animation]` slides; fragments = stages; one `sync()` on ready/fragmentshown/fragmenthidden/slidechanged re-renders the stage from scratch; SVG drawn by script; "Motion: on · M" toggle; reduced-motion; print mode.
- 27 slides (25 main + 2 appendix), down from 48 (v20). **No authoring source for v11–v25 anywhere on disk** — the new deck needs its own source and a packer.
