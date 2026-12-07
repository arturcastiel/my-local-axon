# LUPRA · FaultGeometry — presenting story v1

Meeting: GDN knowledge-sharing LUPRA, 3 December 2026 · 30 min + questions · mixed audience (geologists, modellers, managers). Artur presents; Eduardo and Sławomir are in the room for questions on outlook and on data assimilation.

Deck: `LUPRA-FaultGeometry-v1.html` — 32 main slides; backups hang below their slide (↓). Keys: → / Space / Page Down next click, ← / Page Up back, ↓ into a backup, S speaker view (notes + timer), M motion on/off. The PDF is the fallback.

**The one sentence:** the data can identify where the fault is — if the rest of the model is right.

## Four acts

| Act | Slides | Question it answers | Time |
|---|---|---|---|
| 1 · Why, and the idea | 01–08 | Why should a fault move in a model, and what did we make? | 6.5 min |
| 2 · The libraries | 09–17 | What can the libraries do, and does the simulator receive it? | 7 min |
| 3 · The data, case by case | 18–29 | Which data find which part of the fault? | 14.25 min |
| 4 · Outlook | 30–32 | Where does it matter, and what comes next? | 2.25 min |

Act 3 is the new part. Every case slide is built the same way — **the model · what is updated · what is observed · the result** — so the audience learns to read one and can read them all.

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
| 18 | How we tested it | 4 | 100 members; the library gives each its own grid; ES-MDA updates them all. Two checks: spread removed, and the truth. | "CO₂ storage first." |
| 19 | CO₂ model | 4 | 99 × 99 cells; injector and discharge well, 8 years; 100 geologies; the fault as centre, angle, length, multiplier; pressure ± 4 bar and the plume ± 0.03. | "Which data find it?" |
| 20 | Cases 1–3 ★ | 4 | Geology known. Injector pressure (1, 2): narrower, still wide. The plume (3): on the true fault. | "What if the geology is not known?" |
| 21 | Cases 4–6 ★ | 4 | Geology updated too: the plume is matched by the geology, the fault settles at the wrong angle — narrow and wrong. | "The same, in the moved grid." |
| 22 | Cases 7, 8 | 3 | Every member its own moved grid; geology known → on the truth; geology updated → away. | "A pattern? Twelve cases." |
| 23 | Twelve cases | 4 | Centre closer only with the geology known; length always; narrower is not proof. | "The geothermal doublet." |
| 24 | Geothermal model and test | 4 | Two wells near a fault; 24 h production, 13 days shut-in; 12 pressure points ± 0.005 bar; nearer fault, stronger buildup. | "Experiment 1." |
| 25 | Exp 1 | 3 | A plane by two distances and a tilt: distances found (93, 79 %), tilt not (4 %). | "Give it a throw." |
| 26 | Exp 2a–2c | 3 | Dip and throw: distances found again; multiplier when updated; length, dip, throw not. | "More wells." |
| 27 | Exp 2d–2e | 4 | Four wells: distance, strike, multiplier found; multiplier fixed → throw found (81 → 126.5 m, truth 136). | "Two faults?" |
| 28 | Two faults | 3 | Each distance found (62, 66 %); multipliers next. | "Every case on one page." |
| 29 | What the data find | 4 | Where: found if the geology is known. Shape: hard for pressure. What else is updated competes. | "Where does this matter?" |
| 30 | Where it matters | 2 | CO₂, geothermal, gas, pressure on faults; candidate users, none agreed. | "What comes next." |
| 31 | Next steps | 4 | Multiple faults and fractures; which data for which characteristic; a real field, development workflows, seismicity; package the job, publish. | – |
| 32 | Closing | – | The data can identify where the fault is — if the rest of the model is right. Questions. | – |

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
| 20 | 16:00 | 17:15 |
| 21 | 17:15 | 18:30 |
| 22 | 18:30 | 19:30 |
| 23 | 19:30 | 21:00 |
| 24 | 21:00 | 22:15 |
| 25 | 22:15 | 23:15 |
| 26 | 23:15 | 24:30 |
| 27 | 24:30 | 25:45 |
| 28 | 25:45 | 26:30 |
| 29 | 26:30 | 27:45 |
| 30 | 27:45 | 28:15 |
| 31 | 28:15 | 29:30 |
| 32 | 29:30 | 30:00 |

Total ≈ 30:00 (the notes open with the same marks).

**If running late:** run 05 and 06 in one click each; skip 13 and 14 (say one sentence on the zone at 15); on 23 show the table and the reading only. Never cut 20, 21, 27 or 29 — they carry the answer.

## Confirm before the talk (★)

- 20 and 21: our reading of the study's figures for cases 1–6 (pressure only stays wide; the plume finds the fault; with geology updated the faults settle at the wrong angle; case 6 closer but steeper) — Sławomir to confirm.
- Every data-assimilation number is copied from the study decks (lupra.json, da.json name the source slide) — Sławomir to confirm the set.

## Questions to expect

| Question | Short answer | Where |
|---|---|---|
| Can I use the libraries? | The guide is public; for the libraries, ask us — a release is a TNO decision. | 09 |
| Does the simulator get what you intended? | Yes: OPM Flow builds exactly the connections we predict, in ten benchmark cases. | 17 ↓ |
| Why does pressure not find the dip? | The buildup responds to how far the fault is; the data removed only 4 % of the tilt’s spread in experiment 1. | 25 |
| Why does the geology hide the fault? | Both can explain the same plume; the update uses the geology, the fault stays wrong — with a narrow spread. | 21 |
| Is a narrow posterior good? | Not by itself: in the CO₂ cases every spread narrowed, also where the error grew. | 23 |
| What does the moved grid buy you? | A valid grid for every member; on the centre error, no consistent gain over the staircase (4 of 6 pairs). | 23 |
| How long must a well test be? | Longer shut-ins see faults further away; 13 days here, as recommended. | 24 ↓ |
| Real field next? | Yes — with the model error explicit, after packaging the job. | 31 |

## Backups (↓)

04 ↓ the word sheet · 05 ↓ faults as named cell faces · 08 ↓ every member its own grid · 10 ↓ the workflows at a glance, the inputs, the calls behind each slide · 11 ↓ stair-step, fit, the 3D staircase · 15 ↓ fit then slide, a 3D surface · 16 ↓ graben, T-junction, relay ramp · 17 ↓ benchmark detail, the field deck, the result files · 22 ↓ an example case run · 24 ↓ well-test reach and the data match · 29 ↓ every geothermal experiment.
