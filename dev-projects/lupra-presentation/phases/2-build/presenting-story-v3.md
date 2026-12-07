# LUPRA · FaultGeometry — presenting story v3

Meeting: GDN knowledge-sharing LUPRA, 3 December 2026 · 30 min + questions · mixed audience (geologists, modellers, managers). Artur presents; Eduardo and Sławomir are in the room for questions on outlook and on data assimilation.

Deck: `LUPRA-FaultGeometry-v3.html` — 28 main slides; backups hang below their slide (↓). Keys: → / Space / Page Down next click, ← / Page Up back, ↓ into a backup, S speaker view (notes + timer), M motion on/off. The PDF is the fallback.

**The one sentence:** the data can identify where the fault is — if the rest of the model is right.

## Four acts

| Act | Slides | Question it answers | Time |
|---|---|---|---|
| 1 · Why, and the idea | 01–08 | Why should a fault move in a model, and what did we make? | 6.5 min |
| 2 · The libraries | 09–17 | What can the libraries do, and does the simulator receive it? | 7 min |
| 3 · The data: four questions | 18–25 | Which data find which part of the fault? | 8.25 min |
| 4 · Outlook | 26–28 | Where does it matter, and what comes next? | 2.25 min |

Act 3: one set-up slide per model (18, 22) shows what each case updates and what it watches; then one take-away per slide, one visual each; 25 gives the four answers. Every set-up and experiment in detail sits below as a backup (↓).

## Slide by slide

| # | Slide | Clicks | Say | Hand-over |
|---|---|---|---|---|
| 01 | Cover | – | FaultGeometry: faults movable inside fixed grids, so data assimilation can update them. The claim, and how far it holds. | "Why it matters." |
| 02 | Wells close to faults | – | Six Dutch geothermal projects; the fault position is uncertain, yet fixed in our models. | "What if the fault is not where our model puts it?" |
| 03 | The question | 2 | Interpretation puts it here; the data may point elsewhere. Schematic. | "A few words first." |
| 04 | Fault words | 4 | Trace, dip, throw, tip; strike on the map. | "How does a model hold a fault?" |
| 05 | Corner-point grid | 4 | Straight pillars, corner depths; the same cells can bend into complex structures. | "When a fault offsets the layers…" |
| 06 | Connections | 4 | Throw creates new connections; a misplaced fault misplaces the flow. | "Here is what we did." |
| 07 | The idea | 6 | The loop first (prior → simulate → compare → posterior); then input → libraries → grid files; what exists today. | "Why a library: our synthetic case." |
| 08 | Why a library | 5 | Many candidates; a fixed grid makes each a staircase; the library moves the pillars. Three tasks. | "The libraries first." |
| 09 | The libraries | 2 | cpg2unstructured, fault-projections, the guide; versioned, tested, documented. | "Nine workflows." |
| 10 | Toolbox | 5 | Represent, move, confine, deliver. | "Why a fixed grid is not enough." |
| 11 | Staircase vs fitted grid | 6 | The staircase jumps; the fitted grid follows smoothly. | "Tilting sets its dip." |
| 12 | Tilt | 4 | Exactly the angle asked, no folded cell. | "Sliding sets the throw." |
| 13 | Slide | 4 | The throw only on the intended faces; tapering at a tip. | "Where may a move act?" |
| 14 | Zone | 3 | A zone confines the move — why our grid sides stay vertical. | "Together, in 3D." |
| 15 | A dipping fault in 3D | 5 | Deform, set the dip, slide — the same cells. | "Three faults at once." |
| 16 | Crossing faults | 5 | Six blocks, the same tools. | "Does the simulator receive it?" |
| 17 | Verified with OPM Flow | 4 | Flow builds exactly the connections the libraries predict; ten benchmark cases. | "Can the data find the fault?" |
| 18 | CO₂ model and its cases | 3 | The model; the dots: what each case updates and what it watches. Q1 (cases 1–3): the geology known, we change what we watch. Q2 (4–8, twelve): the geology updated too. | "Question 1." |
| 19 | Q1 · Watch the plume ★ | 4 | Injector pressure (1, 2): narrower, still wide. The plume (3): on the true fault. | "Question 2." |
| 20 | Q2 · Uncertain geology hides the fault ★ | 4 | 7 vs 8, same truth: known → on the fault; updated → away. Why: the geology takes the data. Truths 54, 408: wrong angle, narrow spread. | "A pattern?" |
| 21 | Q2 · Twelve cases, as bars | 3 | Centre: closer in 4 of 6 with the geology known, further in 6 of 6 without. Length: closer in all 12. Every spread narrowed. | "The geothermal model." |
| 22 | Geothermal model and its experiments | 3 | One well test, watched in every experiment. Q3: Exp 1, 2a–2c, two faults. Q4: 2d vs 2e. | "Question 3." |
| 23 | Q3 · Distance, not shape | 3 | One dot per experiment: distance always found; dip, length, throw near zero; sealing and strike in between. | "Why not the throw?" |
| 24 | Q4 · Sealing and throw compete | 2 | Both updated: throw 8 %. Sealing fixed: throw found, 81 → 126.5 m (truth 136). | "The four answers." |
| 25 | The four answers | 4 | Watch the plume · uncertain geology hides the fault · a well test finds the distance, not the shape · what else is updated competes. | "Where does this matter?" |
| 26 | Where it matters | 2 | CO₂, geothermal, gas, pressure on faults; candidate users, none agreed. | "What comes next." |
| 27 | Next steps | 4 | Multiple faults and fractures; which data for which characteristic; a real field, development workflows, seismicity; package the job, publish. | – |
| 28 | Closing | – | The data can identify where the fault is — if the rest of the model is right. Questions. | – |

## Pacing

| # | starts at | ends at |
|---|---|---|
| 01 | 00:00 | 00:30 |
| 02 | 00:30 | 01:00 |
| 03 | 01:00 | 01:30 |
| 04 | 01:30 | 02:30 |
| 05 | 02:30 | 03:15 |
| 06 | 03:15 | 04:00 |
| 07 | 04:00 | 05:30 |
| 08 | 05:30 | 06:30 |
| 09 | 06:30 | 07:00 |
| 10 | 07:00 | 08:00 |
| 11 | 08:00 | 09:00 |
| 12 | 09:00 | 09:45 |
| 13 | 09:45 | 10:30 |
| 14 | 10:30 | 11:00 |
| 15 | 11:00 | 11:45 |
| 16 | 11:45 | 12:30 |
| 17 | 12:30 | 13:30 |
| 18 | 13:30 | 14:45 |
| 19 | 14:45 | 16:00 |
| 20 | 16:00 | 17:00 |
| 21 | 17:00 | 18:00 |
| 22 | 18:00 | 19:00 |
| 23 | 19:00 | 20:00 |
| 24 | 20:00 | 20:45 |
| 25 | 20:45 | 21:45 |
| 26 | 21:45 | 22:15 |
| 27 | 22:15 | 23:30 |
| 28 | 23:30 | 24:00 |

Total ≈ 24:00 (the notes open with the same marks).

**If running late:** run 05 and 06 in one click each; skip 13 and 14 (say one sentence on the zone at 15); on 21 show the centre bars only. Never cut a take-away slide (19, 20, 23, 24) or 25 — they carry the answer.

## Confirm before the talk (★)

- 19 and 20: our reading of the study's figures for cases 1–6 (pressure only stays wide; the plume finds the fault; with geology updated the faults settle at the wrong angle; case 6 closer but steeper) — Sławomir to confirm.
- Every data-assimilation number is copied from the study decks (lupra.json, da.json name the source slide) — Sławomir to confirm the set.

## Questions to expect

| Question | Short answer | Where |
|---|---|---|
| Can I use the libraries? | The guide is public; for the libraries, ask us — a release is a TNO decision. | 09 |
| Does the simulator get what you intended? | Yes: OPM Flow builds exactly the connections we predict, in ten benchmark cases. | 17 ↓ |
| Why does pressure not find the dip? | The buildup responds to how far the fault is; the data removed only 4 % of the tilt’s spread in experiment 1. | 23 ↓ |
| Why does the geology hide the fault? | Both can explain the same plume; the update uses the geology, the fault stays wrong — with a narrow spread. | 20 |
| Is a narrow posterior good? | Not by itself: in the CO₂ cases every spread narrowed, also where the error grew. | 21 |
| What does the moved grid buy you? | A valid grid for every member; on the centre error, no consistent gain over the staircase (4 of 6 pairs). | 21 |
| How long must a well test be? | Longer shut-ins see faults further away; 13 days here, as recommended. | 22 ↓ |
| Real field next? | Yes — with the model error explicit, after packaging the job. | 27 |

## Backups (↓)

04 ↓ the word sheet · 05 ↓ faults as named cell faces · 08 ↓ every member its own grid · 10 ↓ the workflows at a glance, the inputs, the calls behind each slide · 11 ↓ stair-step, fit, the 3D staircase · 15 ↓ fit then slide, a 3D surface · 16 ↓ graben, T-junction, relay ramp · 17 ↓ benchmark detail, the field deck, the result files · 18 ↓ the CO₂ set-up · 20 ↓ cases 4–6 in detail, every member its own moved grid · 21 ↓ the twelve cases in numbers · 22 ↓ the geothermal set-up, how far a well test reaches · 23 ↓ every two-well experiment in numbers, experiments 1, 2a–2c, two faults, 2d–2e in detail · 25 ↓ every case on one page, every geothermal experiment.
