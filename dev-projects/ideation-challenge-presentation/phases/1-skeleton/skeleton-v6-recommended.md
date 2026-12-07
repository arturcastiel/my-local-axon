# V6 — From the original promise to a tested model input

Candidate D, refined for the second HR ballot, 2026-11-19.
**Skeleton only; owner approval required before creating v6 source or HTML.**
Read with `skeleton-v6-alternatives.md` for the locked rubric and E1–E9 sources.

## Story in six sections

1. **The promise and the answer:** original proposal, executive summary, delivered map, simulator destination.
2. **Represent without moving:** trace, surface, zone.
3. **Change the geometry:** fit pillars, set dip, apply throw.
4. **Combine the controls:** local edits and fault networks.
5. **Prove the handoff:** written files, field-scale geometry, bounded OPM simulation, remaining limits.
6. **Return to the promise:** delivered/open audit, then Sławomir's reserved data-assimilation contribution.

Audience assumption: mixed project stakeholders and reservoir modellers.
Part 1 planning envelope: 25 minutes, **not a confirmed booking or a rehearsal result**.
The 22:45 planned content leaves 2:15 buffer. Part 2 has a separate, unassigned budget.

## Opening copy — not an agenda

### Slide 2: the original commitment

Headline: **We proposed fault geometry as a parameter of the model update.**

Original project question, paraphrased: can a fault be described and updated through
its geometry rather than only through a fixed set of grid faces?

Three commitments: **D1 fault parameterization; D2 data-assimilation workflow;
D3 report**. Retain the proposal's distinction between geometry and a separate
transmissibility control. This Part 1 demonstrates tools and model-input evidence,
not the answer to the DA performance question.

Visible source line: *Proposal paraphrase from the recorded pitch mapping
(`study/05-problems-index.md`); original proposal PPTX not relocated for this review.*
Do not use quotation marks or claim exact original emphasis.

### Slide 3: executive summary — exact three sentences

1. **We can represent a fault without moving the mesh, or change its pillars and corner depths.**
2. **The delivered libraries and fieldbook turn those controls into separate, inspectable model-input files.**
3. **A small OPM Flow benchmark verifies exported fault contacts; ECLIPSE execution remains untested.**

Three progressive visual cards, not the nine-workflow atlas. Notes clarify that
the benchmark also checks contact areas, transmissibilities and water balance.
The visible footer reads **Part 1 evidence; data assimilation follows in Part 2**.

### Slide 4: promise → artifact → evidence → status

| Promise / additional scope | Named artifact | Evidence | Displayed status |
|---|---|---|---|
| D1: fault parameterization | `cpg2unstructured`, `fault-projections`, `cpg-fault-fieldbook` | Six capability demos; library-computed case endpoints; nine documented workflows, 33 lessons | **Demonstrated Part 1 implementation**; not blanket acceptance of every original research objective |
| D2: DA workflow | Sławomir's Part 2 contribution | Owner-provided material only | **Reserved; status/results to be supplied by Sławomir** |
| D3: report | `ideation/paper-v2/main_v4.tex` | Manuscript source exists as version 4 | **Draft manuscript exists**; not publication, acceptance, or a separately validated result |
| Additional demonstrated scope | Throw/local-zone/network examples; Norne file workflow; bounded Flow benchmark | E2/E4/E8 | **Additional scope shown here**; not asserted as verbatim promises from the unavailable PPTX |

Use three promise rows and a restrained additional-scope strip in the projected
layout. Detailed artifact paths and release checks belong in notes, not a dense slide.

### Slide 5: show the destination before explaining the controls

**Fault description → geometry operation → written model inputs → deck copy → simulator.**

Three objects, with distinct meanings:

- **COORD:** pillar top/base coordinates.
- **ZCORN:** cell-corner depths.
- **FAULTS:** named logical face records; **not** coordinates or sealing strength.

Separate control lane: **MULTFLT** multiplies fault connection transmissibility;
it is not a geometry array and does not directly multiply production rate.

At the end, two non-equivalent badges:
**OPM Flow 2025.10: bounded run demonstrated** /
**ECLIPSE: format target; execution pending**.

The original master deck remains untouched. A human/model workflow replaces the
appropriate active includes in a **copy**, checks other keywords and executes it.
No promise that any arbitrary exported bundle is simulator-ready.

## Slide-by-slide route

Times are cumulative Part 1 cues. Divider time is deliberately short.
The final closing has a separate 0:45 allocation; Part 2 is not included.
Source keys E1–E9 are defined in the alternatives brief.

| # / stable storyboard ID | Assertion / section | Visual, source and animation contract | Planned cue |
|---|---|---|---|
| 1 `cover` | Project title; authors; Part 1 scope | Reuse cover; no new result claim. | 0:00–0:15 |
| 2 `proposal` | We proposed fault geometry as a parameter of the model update. | Exact opening copy above; E1 paraphrase visibly labelled. | 0:15–0:55 |
| 3 `executive-summary` | The tools represent, change and export fault geometry. | The three sentences above; no agenda; E2–E4. | 0:55–1:35 |
| 4 `promise-map` | Each commitment has an artifact and an honest status. | Compact delivery map above; E1/E2/E9; draft manuscript verified on disk. | 1:35–2:15 |
| 5 `simulator-contract` | The simulator reads geometry and named faces—not the animation. | New schematic, no fabricated data; object definitions, MULTFLT lane, deck-copy ownership and test badges. E3–E6. | 2:15–3:05 |
| 6 `grid3d` | Pillars, corner depths and named faces do different jobs. | Reuse `grid3d`; first scientific animation begins at 3:05; show keyword ledger. | 3:05–4:00 |
| 7 `div-fixed` | **1A: represent the fault; keep mesh geometry unchanged.** | Reuse fixed-mesh divider. | 4:00–4:10 |
| 8 `trace` | A trace selects fault faces without moving the mesh. | `w1`, E2; case label **teaching grid / trace projection**. | 4:10–5:10 |
| 9 `surface` | A dipping surface needs faces at every depth. | `w2`, E2; **same teaching grid / new surface input**. | 5:10–6:10 |
| 10 `zone` | A zone selects cells; it moves nothing. | Zone-only `w7`, E2; **selection only**. | 6:10–6:55 |
| 11 `div-moving` | **1B: let geometry follow the fault.** | Reuse moving-geometry divider; cell identities remain, contacts need not. | 6:55–7:05 |
| 12 `fit` | Fitting moves pillars while corner depths stay fixed. | `w3`, E2; **new target trace/plane**; COORD changes, ZCORN unchanged; fit is not generally exact. | 7:05–8:20 |
| 13 `dip` | Dip changes pillar coordinates, not corner depths. | `w6`, E2; **named-fault angle case**; keep refusal/quality-gate stages. | 8:20–9:35 |
| 14 `throw` | Throw moves corners along the existing pillars. | `w4`, E2; **vertical-fault throw case**; COORD unchanged relative to slide input, ZCORN changes; contacts may change. | 9:35–10:50 |
| 15 `div-combined` | **1C: combine the controls, not the explanation.** | Reuse composition divider. | 10:50–11:00 |
| 16 `local-dip` | Selection keeps a dip change local. | `zone-dip`, E2; **zone + angle case**, not a continuation of the earlier throw. Optional on short route. | 11:00–11:50 |
| 17 `dip-slide` | Fit or tilt before sliding a dipping fault. | `w5`, E2/E4; **two alternative routes**; show achieved geometry separately, not two identical realizations. A projected dipping staircase cannot generally slide directly. | 11:50–13:20 |
| 18 `graben` | The same controls lower the block between two faults. | `wcg`, E2; **new two-fault network**, complete fit → dip → slide once. | 13:20–14:30 |
| 19 `crossing` | Three faults create six blocks with the same operations. | `wcx`, E2; **new crossing network**, quick payoff, not another full tutorial. Optional on short route. | 14:30–15:10 |
| 20 `div-proof` | **1D: on-screen geometry is not yet a tested model input.** | Three evidence levels: file read-back, field geometry, simulator interpretation. | 15:10–15:20 |
| 21 `file-proof` | Reading the written files back tests the actual export. | `w8` file stages, E3; explicitly label **file-workflow case**, not the Flow benchmark. Compare the operation's expected arrays/faces to read-back. | 15:20–16:45 |
| 22 `field-proof` | Norne tests geometry and files on a real grid. | Reuse `w8` field frame as a held evidence view; **Norne: 44,927 active cells, 61 faults**. E8; visible **not a full-field flow validation**. No invented second computation. | 16:45–17:30 |
| 23 `flow-proof` | Flow recovers the predicted contacts in the small benchmark. | `nnc`, E4–E7; explicitly announce **different model: 6 × 2 × 4, 48 active cells**. Pair/area/T checks below; no Norne imagery. | 17:30–19:15 |
| 24 `deck-wiring` | Correct keyword placement is part of the simulator contract. | Annotated source-grounded schematic below; E3/E5, benchmark generator. OPM tested / ECLIPSE pending stays visible on every stage. | 19:15–20:15 |
| 25 `delivery-audit` | The toolkit is demonstrated; the remaining claims have gates. | Return to D1/D2/D3: now show evidence reached, not the initial artifact inventory. Include open writer/release/ECLIPSE items and owners below. | 20:15–21:30 |
| 26 `handoff` | Applying a geometry and inferring it from data are different tasks. | Reuse conceptual `handoff`; operator → simulator response → **Part 2**. Do not prescribe Sławomir's method or populate results. | 21:30–22:00 |
| 27 `part2` | Part 2 — data assimilation | Reuse divider, named Sławomir. | Separate budget |
| 28 `p2-1` | Reserved | Empty frame; no graph, method or asserted finding. | Separate budget |
| 29 `p2-2` | Reserved | Empty frame. | Separate budget |
| 30 `p2-3` | Reserved | Empty frame. | Separate budget |
| 31 `closing` | Make fault geometry a model input—and test the resulting model. | Part 1 takeaway; source links. No invented joint DA conclusion. Placement after Part 2 is provisional with both presenters. | 0:45, outside 22:00 |

**Count:** 31 main frames including the Part 2 divider and three reserved frames.
Part 1 has 26 pre-handoff frames plus one closing; six short transitions/title
frames do not count as one-minute scientific explanations. Timing remains untested.

## The proof sequence must show more than “the files exist”

### Slide 21: export contract

For the selected operation, show expected before/after COORD, ZCORN and
face-record invariants. Read **the written output**, not the in-memory object.
Check dimensions, cell ordering, ACTNUM, units and coordinate-frame applicability.
Show the named operation's actual output files, not a generic promise that every
operation writes every keyword. Four geometry gates and bit-exact round-trip
checks do not certify every simulator input.

### Slide 23: bounded simulator evidence

Stage 1: independent expected contact pairs from actual exported geometry.
Stage 2: simulator-reported pairs overlaid, reject missing/extra/duplicate pairs.
Stage 3: separate badges for **independent area check**, **independent two-point
transmissibility check**, **water-balance check**. Use documented values, no new run.

For the 15 m throw, all 10 expected cross-layer contacts are present. The full
ten-case comparison has a worst relative T discrepancy of 4.814e-7 against a
5e-6 gate; worst relative inventory residual is 3.829e-8 against 1e-6.
These are different metrics, not one “accuracy” score.

The geometry produces Flow's cross-layer connections; the inputs contain **no
explicit NNC or EDITNNC records**. The library does not calculate reservoir
transmissibility. Library pinch-bridging `nnc` is not the same object.

Keep the main proof to pairs plus the three check badges. Put route-A achieved
inclinations, T units/calculation, ten-case rates and control plots in the
appendix, not on the same dense slide. If controls are shown: MULTFLT=0.5 halves
connection T, not total rate; sealed/NONNC zero day-30 rate is not zero cumulative
production. This does not prove arbitrary grids, full-field Norne flow, MPFA
accuracy or commercial ECLIPSE execution.

### Slide 24: match the demonstrated deck, not guessed keyword placement

Source: `cpg-fault-fieldbook/tools/benchmark_workflow5_nnc.py::simulator_deck`.
The tested benchmark uses **FAULTDIM in RUNSPEC**, separate grid and FAULTS
includes in **GRID**, and **MULTFLT in GRID**. No ambiguous “GRID/EDIT wiring”
claim is needed. A version-specific ECLIPSE keyword audit remains part of its
pending execution check.

Main visual: the two section boxes and file arrows. Expanded notes/appendix:

```text
RUNSPEC
  ... dimensions, units and other required model keywords ...
FAULTDIM
  1 /
GRID
INCLUDE
  'GRID.GRDECL' /
INCLUDE
  'FAULTS.INC' /
  ... rock properties and other grid keywords ...
MULTFLT
  'F' 0.5 /
/
  ... remaining complete model sections ...
```

**Illustrative extract from the tested small model, not a runnable general deck.**
The teaching writer's FAULTDIM placement issue is not silently described as fixed:
the benchmark uses `write_grid_include`, separate `FAULTS.INC` and explicit RUNSPEC
FAULTDIM. Retain the original master; integration changes only a separate copy's
appropriate active references. Avoid duplicate geometry/fault definitions, stale
fault names, inconsistent dimensions and loss of unrelated existing deck keywords.

## Two deliberate pacing routes

| Route | Included content / planned allocation |
|---|---|
| Standard Part 1 | Full table: 22:00 before DA plus 0:45 closing, 2:15 buffer within provisional 25:00. |
| Short Part 1 | Opening/primer 1–6: 2:50; capabilities 8–10: 2:00; controls 12–14: 2:45; compositions 17–18: 2:00; proof 21–24: 3:35; audit 25: 0:40; handoff 26: 0:20; closing 31: 0:20. Total 14:30 + 0:30 buffer. Skip divider builds, local-dip and crossing, not scientific caveats. |

Neither route runs advanced sliders for exploration during the timed path; hold
their documented endpoint and reserve exploration for questions. If rehearsal
misses the budget, use the short route—never trim evidence qualifiers or DA space
to conceal an overrun. The first fault-specific demo is planned at 4:10 standard;
the first scientific animation is at 3:05. These cues are explicit rehearsal tests.

## Appendix preserves the animations, not main-path repetition

| Appendix ID | Retained v5 material | Use |
|---|---|---|
| A1 | `wct` T-junction | Branching network in questions. |
| A2 | `wcr` relay ramp | Offset-segment network in questions. |
| A3 | `w9` full 3D and refusals | Blind/dipping/horizontal limits; flat faults remain barriers, cannot be slid/tilted in this method. |
| A4 | `chooser` nine-workflow atlas | Detailed delivery recap/reference navigation, not opening summary. |
| A5 | Full `io` / file examples | Operation-specific files, keyword details, reproducibility. |
| A6 | Expanded `nnc` evidence | Versions/commits, model/control matrix, independent calculations, rates and balance. |

Keep v5's drawing logic and scientific endpoints. Moving/holding a stage must not
recompute results or imply that adjacent scenes share one physical model. Stable
case labels are required on the main figure, not just in speaker notes.

## Ownership and fail-closed implementation gates

Owners below are **proposed responsibilities**, not approval already obtained.
Unconfirmed or unassigned items remain explicitly pending.

| Item | Proposed owner / current state | Evidence / pass condition before a stronger claim |
|---|---|---|
| Exact original-proposal wording | Artur, source relocation pending | Relocate PPTX or owner-check the paraphrase; until then retain the visible E1 mapping/source limitation. |
| Part 1 scientific/source audit | Artur, pending v6 build | Every numerical claim links to E2–E8; benchmark checks not relabelled as a new run; Norne and small-grid evidence distinct. |
| Demo/animation preservation | Artur / deck implementation, pending | Fingerprint v5 before work; preserve endpoint data/exporter; map every reused scene; compare animations and main/appendix navigation. |
| Release status | Artur / library maintainer, confirmation pending | Check actual tagged releases vs main for dip/zones; don't equate unreleased availability with released delivery. |
| Teaching writer FAULTDIM issue | Library maintainer **unassigned** | No “fixed” status without a verified patch and a parser/run check; use and label the benchmark's documented separate-file route. |
| Export/deck-copy integration | Artur / model integrator, pending | Check operation-specific read-back invariants, active includes/definitions, names, dimensions, ordering, ACTNUM, MAPAXES and units. Do not auto-rewrite the master. |
| ECLIPSE validation | Licensed simulator owner **unassigned** | Reproducible commercial version/run outputs plus agreed pair/T/control/balance checks; until then **execution not tested**. Format checks alone cannot close this gate. |
| D2 / three empty Part 2 frames | Sławomir, reserved | Only owner-supplied method/results may replace placeholders. Do not infer completion from an old case count. |
| D3 manuscript status | Artur / Sławomir, draft source verified | Retain **version-4 draft** unless authors confirm a later status with evidence. |
| Audience/slot and handoff placement | Presenters/event owner, unconfirmed | Confirm audience and separate Part 1/Part 2 slots; route choice and closing placement stay provisional. |
| Readiness vs actual talk quality | Presenters, rehearsal pending | Run 25- and 15-minute routes with builds; verify first-demo cues, case recognition and summary comprehension. A rubric score cannot close this gate. |
| HTML implementation | Artur / deck implementation, not started | After owner skeleton approval only: all-stage checker, interactions, no external requests/overflow, visual inspection and source/claim check. Do not invent a current v6 validation report. |

The council recommends a structure. **It cannot approve implementation, close a
scientific validation gap, assign a person without consent, or approve its own
future visual output.**
