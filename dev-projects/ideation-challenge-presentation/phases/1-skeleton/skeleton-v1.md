# Skeleton v1 — Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications

TNO Ideation Challenge 2026 · results talk · Part 1 Artur Castiel Reis de Souza (libraries + workflows) ·
Part 2 Sławomir Szklarz (data assimilation, reserved) · status: **for approval** · 2026-11-16

Each slide below has: `id` · running head · **headline (the one sentence the slide leaves behind)** · content ·
stages (animated slides only; stage 0 is always the picture with nothing named or lit).
★ = animated/staged · ◆ = interactive (click/slider) · ▢ = static · ⧈ = reserved for Sławomir.

---

## 00 · Opening

| # | id | headline | content |
|---|---|---|---|
| 1 ▢ | `opening` (bookend, navy) | **Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications** | TNO Ideation Challenge 2026 · Artur Castiel Reis de Souza · Sławomir Szklarz · TNO Utrecht · date |
| 2 ◆ | `outline` | **The talk in five parts.** | five panels, clickable: 01 The challenge · 02 What we deliver · 03 Part 1 — the libraries, workflow by workflow · 04 Part 2 — data assimilation (navy, Sławomir) · 05 What comes next |

## 01 · The challenge — what we asked and proposed

| # | id | headline | content / stages |
|---|---|---|---|
| 3 ★ | `question` | **A corner-point grid decides where a fault can lie.** | plan view of a grid. 1 a true fault trace is drawn · 2 the grid's answer: a staircase on cell edges · 3 three ensemble members shift the trace → each staircase jumps edge-to-edge (the forward map is not smooth) · 4 the question lands: *can position, strike, dip and throw be updated by ES-MDA on a fixed grid?* |
| 4 ▢ | `geo-energy` | **Where the fault lies decides where CO₂, pressure and heat go.** | three application cards: CO₂ storage (spill / leakage past a fault, juxtaposition) · geothermal doublet near a fault · pressure on the fault (induced-seismicity proxy). Labelled *motivation* (cards C1–C3), not results |
| 5 ★ | `proposed-loop` | **We proposed to make fault geometry a parameter of the ensemble update.** | redrawn fig01 loop built one box per stage: parameters m → fault geometry → **grid operator** → OPM Flow → p, S_g responses → ES-MDA update → back to m. Last stage: pitch deliverables **D1** fault parameterization · **D2** DA workflow · **D3** report |
| 6 ★ | `proposed-plan` | **The plan: eight experiments, from a smooth forward map to applications.** | fig06 E1–E8 as eight cards; last stage stamps each with a status chip (done / partial / open) — **chips to be confirmed with Sławomir** |

## 02 · What we deliver

| # | id | headline | content / stages |
|---|---|---|---|
| 7 ★ | `delivered-map` | **Every promise maps to something that runs today.** | left: D1, D2, D3. Arrows land one per stage: D1 → three libraries + nine workflows (Part 1) · D2 → ES-MDA with the fault operator inside the forward model, 28 runs (Part 2) · D3 → manuscript *Moving faults inside fixed corner-point grids…* (v4) |
| 8 ★ | `operators` | **We proposed two fault operators and sketched a third; we deliver nine workflows.** | fig02 left (staircase · moved grid · proposed 3-D dip + throw). Stages grow each into the workflows: staircase → 1, 2 · moved grid → 3 · 3-D dip + throw → 4, 5, 6, 9 · new → 7 zones, 8 field deck |

## 03 · Part 1 — the libraries, workflow by workflow (Artur)

**Furniture on every workflow slide:** left = the drawing (plan or section of the same synthetic grid);
right panel = the call chain in the fieldbook flowchart shapes (call / gate / decision / result / refused), one
call lit per stage; bottom strip = the **keyword ledger** `COORD · ZCORN · FAULTS · FLTZONE` (– / changes / written /
regenerated / kept); top-right = **mini-chooser** with this workflow lit (click → hub); footer = fieldbook page + lessons.

| # | id | headline | content / stages |
|---|---|---|---|
| 9 ▢ | `part1` (divider) | **Part 1 — Moving faults inside a fixed grid.** | the three library names |
| 10 ★ | `stack` | **Three libraries: read the grid, move the fault, teach the workflow.** | stack builds bottom-up: cpg2unstructured 0.4.0 (I/O, topology, `morph_pillars`, validity) → fault-projections 0.4.0 (project, adapt, slide, dip, zones, export) → cpg-fault-fieldbook (33 lessons, 9 workflows, function reference, limits). Last stage: dashed edge "→ forward-model jobs → ERT + OPM Flow (Part 2)" |
| 11 ★ | `cpg-words` | **A corner-point grid is pillars, corner depths and named faces.** | words before workflows. 1 pillars appear (COORD, 153 pillars) · 2 corners sit on pillars at depths (ZCORN, 8 per cell) · 3 cells close: 16 × 8 × 6 = 768 · 4 one face is named as a fault (FAULTS) · 5 the keyword ledger appears — the strip every later slide uses |
| 12 ★ | `two-moves` | **Only two things can move: a pillar, and a corner along its pillar.** | section view. 1 a pillar tilts (COORD) · 2 corners slide down their pillars (ZCORN) · 3 consequence: a fault across pillars cannot be slid, a horizontal one cannot be slid or dipped (why-pillars) |
| 13 ◆★ | `chooser` (hub) | **Two questions choose the workflow: should the grid change, and what should move?** | the fieldbook chooser redrawn as clickable SVG. 1 "no change" → 1, 2, 7 · 2 "pillars move" → 3, 6 · 3 "corners move" → 4 · 4 "both" → 5, 9 · 5 "on disk" → 8. Every box jumps to its section |
| 14 ▢ | `at-a-glance` | **One synthetic grid runs through every workflow.** | fieldbook `at-a-glance.png` unmodified: 16 × 8 × 6 cells, 50 m × 15 m, section J = 4, true scale |
| 15 ★ | `wf1-stair-step` | **Stair-step: the grid stays; the fault is written on cell edges.** | plan. 1 map trace · 2 trace walks onto the edge graph (`project_polylines`, `stitch_paths`) · 3 faces become FAULTS, X and Y faces in two marker shapes: 15 · 4 length lands: 750 m staircase for a 511 m trace; 1.35× at every resolution (lesson 28) · ledger: FAULTS written |
| 16 ★ | `wf2-full-3d` | **Full 3D: a dipping surface becomes a staircase of X and Z faces.** | section + small iso. 1 a 45° plane enters · 2 X faces crossed: 48 · 3 Z faces: 16 · 4 compare: top trace only → 8 · 5 limit chip: this staircase cannot be slid → workflow 9 |
| 17 ★ | `wf3-deformation` | **Deformation: the pillars move onto the fault, the depths stay.** | *same picture as slide 15, with pillars instead of faces.* 1 targets on the nearest pillar line · 2 pillars move onto the trace (≤ 29 m) · 3 four gates light: validity, quality floor, corridor, chain/rim · 4 FAULTS regenerated along the trace; 1.062× → 1.024× vs 1.35× · 5 *announced view change* → section: 2.5D, pillars tilt into a dipping plane (≤ 72 m) · tag: "the moved-grid operator used in Part 2" |
| 18 ★◆ | `wf4-slide` | **Slide: the corners move down their pillars; the throw opens faces.** | section. 1 `Throw(20 m, hanging east)` · 2 east block drops 20 m · 3 check: 8 faces opened, all expected, 0 unexpected · 4 *view change* → plan throw map: an internal tip fades 20 m → 0 · option ◆ throw slider 0–30 m |
| 19 ★ | `wf5-slide-pillars` | **Slide + pillar shift: tilt the pillars first, then slide along them.** | section, dashed 60° target. 1 decision: fit (A) or angle (B) · 2 A: pillars onto the plane · 3 A: slide → 8 faces, 0 unexpected, ΔV ≤ 2.05 % · 4 B: `dip_grid(Dip(60), slide=Throw)` → 60.0°; ΔV ≤ 21.7 % (dip) and ≤ 11.1 % (slide) |
| 20 ★ | `wf5-nnc` | **OPM Flow sees the contacts the library intended.** | 48 active cells. 1 expected neighbour pairs drawn · 2 OPM Flow 2025.10 pairs overlaid: all match, 0 unexpected · 3 route A's real pillar inclinations 63.9–67.7° (nominal 60°) · 4 not covered: tips, branches, inactive neighbours, pinch-outs; ECLIPSE not yet run |
| 21 ★◆ | `wf6-dip` | **Dip: one angle in, every pillar along the fault tilts.** | section, vertical fault at x = 400 m. 1 `Dip(60°, pivot top)` · 2 pillars tilt, fixed outline → 60.0° · 3 `decay = 150 m` → tilt stays local, still 60.0° · 4 cell-volume change shaded, max 21.65 % · 5 refusals: 15° by a parallel side refused, 30° passes; bisect lands 45° for 35° · option ◆ angle slider |
| 22 ★ | `wf7-zones` | **Zones: select the cells near a fault, or keep an edit inside them.** | plan + section. 1 band ± 100 m grows from the fault · 2 96 + 96 cells selected · 3 written as `FLTZONE` · 4 unconfined 60° dip moves 480 of 768 cells · 5 confined: 192 move, 0 outside, still 60° · 6 too narrow → `ZoneError` |
| 23 ★ | `wf8-field-deck` | **Field deck: every edit is a separate INCLUDE; the master deck is never rewritten.** | schematic (labelled). 1 read-only intake follows INCLUDEs · 2 choose the edit (cards 3–7, 9) · 3 `_grid.grdecl`, `_faults.grdecl`, report, `FLTZONE` written · 4 gates + bit-exact round trip · 5 human step: add the INCLUDE to a copy, run the simulator |
| 24 ★ | `wf9-slide-3d` | **A 3D surface can be slid if it runs along pillars, or after the pillars are moved onto it.** | three surfaces side by side. 1 vertical: 48 X faces, slide 10 m · 2 blind K1–3: 24 faces, 10 → 7.5 → 2.5 → 0 m · 3 dipping 45°: 48 X + 16 Z, direct slide **refused** · 4 route A: pillars fitted 45.1°, slide 15 m · 5 route B: 45.0°, up to half a cell (15 m) off the plane · 6 horizontal: 64 Z faces, refused → kept as a flow barrier |
| 25 ★ | `limits` | **What the workflows cannot do — measured, and the way around.** | rows land in groups: length & marking · sliding & dipping · zones & decks. Two rows with no way around in bold (dipping staircase slid directly; horizontal fault) |
| 26 ★ | `part1-scorecard` | **Part 1, proposed vs delivered.** | two columns. Proposed: staircase + moved grid; dip/throw "on paper". Delivered: 9 workflows, 33 lessons, tests, NNC check, releases 0.4.0. Open (honest): fault-projections 0.5.0 release, FAULTDIM fix (T1), packaged forward job (T2), ECLIPSE run |
| 27 ★ | `handover` | **Part 2 puts these grids inside the ensemble update.** | the slide-5 loop again; the "grid operator" box fills with workflow icons 1 and 3 (staircase vs moved grid), then 4–6 (dip, throw) → hand-over to Sławomir |

## 04 · Part 2 — Data assimilation (Sławomir Szklarz) ⧈ RESERVED

Same frame and running head; dashed "reserved" box; **no content written by us**. Suggested titles only (he deletes or keeps):

| # | id | suggestion (delete freely) | available material |
|---|---|---|---|
| 28 ⧈ | `part2` (divider, navy) | Part 2 — Data assimilation | — |
| 29 ⧈ | `da-setup` | ES-MDA set-up and the case matrix | fig01, fig04 |
| 30 ⧈ | `da-forward` | Is the forward map smooth? staircase vs moved grid | pilot_response, a1_* |
| 31 ⧈ | `da-one-layer` | One-layer results | errors_12, posterior_traces |
| 32 ⧈ | `da-layered` | Dip and throw in the three-sand model | v2_setup, throw_contact, v2_response |
| 33 ⧈ | `da-posterior` | Posteriors and model error | v2_posterior, v2_sensitivity |
| 34 ⧈ | `da-takeaway` | What the data can tell about a fault | — |

Hand-over kit for Sławomir (phase 6): one HTML section template + "drop a PNG/SVG and one sentence" path.

## 05 · What comes next

| # | id | headline | content |
|---|---|---|---|
| 35 ▢ | `next-steps` | **Next: release, couple, apply.** | Part 1: releases, packaged forward job, ECLIPSE check · Part 2: (Sławomir) · applications: CCS spill/leakage, geothermal doublet, Drogon/Norne |
| 36 ▢ | `closing` (bookend) | joint takeaway — **written with Sławomir** | — |
| 37 ▢ | `references` | References | repos, fieldbook, paper v4 |

## Appendix

`appendix` divider · A1 `limits-full` (all 13 limits) · A2 `api` (call chain per workflow) · A3 `lessons` (33 lessons ↔ workflows) ·
A4 `reproduce` (versions, commits, how each picture was computed) · A5 `nnc-detail`.

**Count:** 37 main (incl. 7 reserved) + 6 appendix · **19 staged**, 4 interactive.

---

## How it is built (for approval)

| Topic | Proposal |
|---|---|
| Look | v25 exactly: Reveal 1280×720, TNO palette, Geologica + Plex, KaTeX, running head / footer, navy bookends, panels |
| Motion | v25 pattern: stages = fragments; each stage drawn from scratch by `sync()`; motion toggle M; reduced motion; print one page per stage |
| Pictures | computed by the real libraries on the fieldbook synthetic grid, exported once to `models.js` (exporter run by you); motion between computed endpoints is illustration, said in notes |
| Source | new authoring folder `tno-presentations/content/ideation-challenge-v1/` + a packer that inlines everything into one HTML like v25 (v25 itself has no source on disk) |
| Delivery | `C:\manipulation\delivered\Ideation-Challenge-v1.html`, then v2, v3… (earlier versions untouched) |

## Open decisions (asked one at a time after approval)
1. Eduardo Barros on the title slide? (he is a co-author of paper v4)
2. Event, date and time budget for Part 1 (decides whether all 19 staged slides stay or some merge).
3. Sliders on slides 18 and 21 — yes / no.
4. Status chips on slide 6 — confirm with Sławomir.
5. Repo links public or internal on slide 37.
