# LUPRA · FaultGeometry — skeleton v1

GDN community LUPRA, 3 December 2026 · 30 min + Q&A · mixed audience (geologists, modellers, managers) · presented by Artur, with Eduardo and Sławek in the room.

Base: close-out v20 (the reviewed messages, Eduardo's and Sławek's comments in) + the Ideation-Challenge v16 animations and structure (fault words, the grid, the workflows, the dividers). Dropped: the IC-committee slides (TRL scale, reflection, advice for IC2027, TRL ladder). New: the data-assimilation part, case by case.

Source of each slide: **v20** = close-out slide as is · **v16** = ideation slide (animated) · **NEW** = to build from the study material. Times are speaking time; the total is 30:00.

## Act 1 · Why, and the idea (6:30)

| # | Slide | Source | Message (title) | Shows / animates | Time |
|---|---|---|---|---|---|
| 1 | Cover | v20 | FaultGeometry: moving faults inside fixed simulation grids, so data assimilation can update them | the four parameters (position, strike, dip, throw); "The data can identify where the fault is." | 0:20 |
| 2 | Motivation | v20 | Wells are often drilled close to faults, and where the fault is, is uncertain. | six Dutch geothermal models | 0:45 |
| 3 | The challenge | v16 | What if the fault is not where our model puts it? | the fault moves; the model keeps it where it was drawn | 0:40 |
| 4 | Fault words | v16 | Fault words: dip is an angle, throw is a vertical offset. | the hanging wall drops; strike, dip, throw named | 0:40 |
| 5 | The grid | v16 | A corner-point grid: every corner is a depth on a straight pillar. | pillars and corners | 0:35 |
| 6 | Fault in the model | v16 | The model stores a fault as named cell faces, not as a line. | the line becomes faces | 0:35 |
| 7 | Connections | v16 | Throw creates new connections across a fault. | cells meet other layers | 0:35 |
| 8 | The idea | v20 | We made the fault an input the data can change: fault geometry parameters in → a new simulation grid out. | the loop (prior → simulate → compare → posterior), then input → libraries → grid files. The "deliverables" step becomes "what you can use: two libraries, a guide, a data-assimilation workflow". | 1:20 |
| 9 | Why a library | v20 | Data assimilation must try many candidate faults, and put each one into the grid. | candidate faults on the CO₂ model; every member, every iteration, a new grid | 0:50 |

## Act 2 · The library: represent, move, confine, deliver (9:00)

| # | Slide | Source | Message | Shows / animates | Time |
|---|---|---|---|---|---|
| 10 | Two libraries and a guide | v20 | Two libraries do the work, and a guide shows how to use them. | cpg2unstructured → fault-projections · the fieldbook (public) | 0:35 |
| 11 | Inputs | v16 | A fault comes in as a line, a polyline or a plane. | the three inputs and the workflows each opens | 0:35 |
| 12 | Toolbox | v20 | Nine workflows: represent, move, confine — then deliver. | the map of the nine | 0:50 |
| 13 | Represent or move | v20 | A fixed grid makes the fault jump; a grid that follows lets it slide. | staircase vs fitted pillars (w1, w3 as backups) | 0:50 |
| 14 | 3D staircase | v16 | A dipping fault becomes a 3D staircase that cannot slide. | why moving the grid is needed | 0:35 |
| 15 | Tilt | v20 | Tilting sets the dip you ask for — without folding a cell. | true-scale section, 60° and 30° | 0:50 |
| 16 | Slide | v20 | Sliding sets the throw — only along the intended fault. | the hanging wall drops | 0:40 |
| 17 | Zone | v20 | A zone is its own tool: it decides where a move may act. | the zone confines the tilt (why the grid sides stay vertical) | 0:35 |
| 18 | In 3D | v20 | A dipping fault in 3D: deform the grid, set the dip, then slide. | the combined chain | 0:50 |
| 19 | Fault networks | v20 | Crossing faults: three faults, six blocks — the same tools. | graben, T-junction, relay ramp as backups | 0:50 |
| 20 | Deliver | v16 | We hand back new grid and fault files for the model and the simulator. | the deck is only read | 0:35 |
| 21 | Verified | v20/v16 | We compute the fault connections — and OPM Flow builds exactly those. | the benchmark: same cell pairs, transmissibility, water balance | 0:55 |

## Act 3 · Data assimilation: what the data find, case by case (12:00)

Each case slide says the same four things, in the same place: **the model · what is updated · what is observed · the result**. Numbers from Sławek's decks; the cases 1–6 reading (★) is mine from the figures — Sławek to confirm.

| # | Slide | Source | Message | Content | Time |
|---|---|---|---|---|---|
| 22 | How we assimilate | NEW | The library runs inside the forward model: every member gets its own fault and its own grid. | animated chain: parameters → library → grid → OPM Flow → simulated data ↔ observed → update · ES-MDA in ERT, 100 members, 4 iterations · two measures: spread removed (how much the data narrow a parameter) and error against the truth | 1:00 |
| 23 | CO₂ model | NEW | A CO₂ storage model with a sealing fault near the injector. | 99 × 99 cells of 14 m (1.4 km) · INJ1 injects 200 000 m³/d (THP 200 bar), DIS1 discharges (BHP 75 bar), 8 years · 100 realizations of porosity and permeability · the fault: centre, angle, length (+ multiplier) · observed: injector pressure (± 4 bar), the plume (gas saturation, ± 0.03) | 1:00 |
| 24 | CO₂ cases 1–3: which data? | NEW | Injector pressure alone leaves the fault where the prior put it; observing the plume moves it onto the true fault. ★ | 1 geometry, injector pressure · 2 + the multiplier · 3 + the plume observed · the comparison figure, prior / posterior / truth | 1:00 |
| 25 | CO₂ cases 4–6: uncertain geology | NEW | With porosity and permeability updated too, the plume is matched but the fault is not found. ★ | 4a geology updated · 4b + localization · 4c + auto-scaling · 5 and 6 another truth, with and without the multiplier | 0:55 |
| 26 | Twelve CO₂ cases | v20 backup → main | The fault centre is found only where the geology is known. | design: 3 truths (outside the prior) × geology known / uncertain × staircase / moved grid · the error chart against the prior (29.6 m centre, 16.5° angle, 61.2 m length) · length falls in every case · the spread narrows in every case: narrower is not proof | 1:15 |
| 27 | Known vs uncertain | v20 | Updating the geology competes with the fault geometry: the fault is easier to identify when the geology is better known. | case 7 vs 8: prior → posterior known → posterior uncertain | 0:50 |
| 28 | Geothermal model and well test | NEW + v20 backup | A geothermal doublet near a fault, tested by a two-week well test. | GEOTHBOX 100 × 100 × 7, 6.3 × 6.5 km, 185 m, 150 / 15 mD, porosity 0.17, 202 bar · two wells 982 m apart, each in a 9 × 9 local refinement · 1500 m³/d for 24 h, then 13 days shut in · dp at 12 times, 12–300 h, ± 0.005 bar (the gauge, not the signal, sets the limit) · nearer fault → stronger late buildup | 1:00 |
| 29 | Exp 1 | NEW | Two wells find the two distances to the fault, not its tilt. | the fault as a plane by D1, D2 and tilt · spread removed D1 93 %, D2 79 %, tilt 4 % · misfit 3.42 → 0.06 and 1.05 → 0.08 · prior / posterior faults | 0:50 |
| 30 | Exp 2a–2c | NEW | With a throw, the distances are still found; length, dip and throw are not. | 2a sealing: D1 79 %, D2 88 %; length 13, dip 5, throw 2 % · 2b partly open, multiplier updated: D1 84, D2 96, multiplier 48 %; throw 4 % · 2c distances at each well's depth: the dip is still not found | 1:00 |
| 31 | Exp 2d–2e | v20 | Four wells: distance, strike and multiplier are found; with the multiplier known, the throw is found too. | 2d: distance 75, multiplier 49, strike 64 %; dip, length, throw < 10 % (map view) · 2e: throw 8 → 51 %, 81.2 → 126.5 m against 136.0 m (section at a well) | 1:05 |
| 32 | Two faults | v20 | Two faults, two wells: each distance is found; the multipliers come next. | map view · distances 62 / 66 %, multipliers 24 / 32 %, strike 8 / 28 %, dip 1 / 4 % | 0:45 |
| 33 | What the data find | v20 (title) | Distance and multiplier are found most easily; updating the geology or the multiplier as well competes with the fault geometry. | one summary grid: per case, found / partly / not found | 0:40 |

## Act 4 · What it is good for, and what next (2:30)

| # | Slide | Source | Message | Content | Time |
|---|---|---|---|---|---|
| 34 | Where it matters | v20 (impact, no TRL) | Where an uncertain fault matters, and who could use this. | CO₂ containment, geothermal doublets, gas forecasts, pressure on faults · modellers (OPM Flow decks), data-assimilation teams (ERT), GDN projects · get started: the fieldbook | 0:45 |
| 35 | Next steps | v20 | Next: from synthetic cases to real fields. | the three columns in full sentences; software and publications; no TRL band | 1:05 |
| 36 | Closing | v20 | The data can identify where the fault is. | three authors · the fieldbook link · questions | 0:20 |

**Backups** (↓, not in the 30 min): fault word sheet · stair-step and fit (w1, w3) · slide a 3D surface (w9) · graben, T-junction, relay ramp · the calls behind each slide · the workflows at a glance · result files · benchmark detail · an example case run · every geothermal experiment (table) · how far a well test reaches · the CO₂ cases 1–6 figures.

**Dropped from v20:** TRL scale and maturity, reflection and IC advice, the TRL ladder, the "deliverables done" step.

## To decide

1. **36 slides in 30 min** — many are 35-second animations. To cut to ~30: move 6, 11, 14, 20 to backups (−2:20).
2. **CO₂ cases 1–6** (slides 24–25) are new to the deck; my reading of the figures needs Sławek's OK — or keep only the twelve-case set (26–27).
3. **Next steps without TRL** — the band becomes "synthetic → packaged and benchmarked → a real field", no numbers.
4. **Slide 8's last step** — "what you can use" instead of "deliverables done".
