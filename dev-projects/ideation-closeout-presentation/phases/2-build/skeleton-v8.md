# FaultGeometry close-out — skeleton v8 (for deck v6)

Feedback on v5 (Sławek, endorsed by Artur, 2026-11-27): too technical and overloaded; no motivation; repeated
messages; early slides read as "not done"; "report" still in the deliverables; we identify faults, we do not move them;
"open library" unclear; Sławek's slides merged under one title; TRL numbers; the "slowed us down" slide confusing and
wrong.

## Rules for every slide

- **One message per slide, and it is the title.** No two slides carry the same message.
- **One visual.** At most three short lines of text on the slide (≤ 12 words each); everything else goes to the notes.
- **At most three clicks.** Step captions of a few words, or none.
- **Plain words.** No ES-MDA, MULTFLT, COORD, "open library", TRL. "Identify the fault", never "move the fault".
- **Done is done.** Every deliverable shown as delivered; what comes next lives only on the next-steps slide.
- Sławek's slides keep **his titles, his messages and his figures**, one slide each.
- Unchanged constraints: ≤ 15 main slides; no person names or slide numbers on slides; no manuscript; nothing loaded
  from the internet; every number from the study material; v1–v5 stay frozen.

## Running order (15)

| # | Title = the message | Visual | Presenter |
|---|---|---|---|
| 01 | **FaultGeometry: identifying faults from well data** | cover | |
| 02 | **Wells are often drilled close to faults, and the fault's position is uncertain.** | the six Dutch geothermal projects (Sławek's relevance slide); three lines: the position is uncertain · it decides how wells connect · our models keep it where the interpretation put it | Artur |
| 03 | **Can well data tell us where the fault is?** | one loop: candidate faults → simulate → compare with the well data → keep the faults that match | Artur |
| 04 | **We delivered what we promised.** | three tiles, all ✓: software that puts any fault into a simulation model (open source, free to use) · a workflow that identifies the fault from well data · a guide with worked examples. One line: tested on CO₂ storage and geothermal cases | Artur |
| 05 | **The software puts every candidate fault into the existing simulation grid.** | the synthetic grid zoom: the fixed grid's staircase, then the grid fitted to the fault (2 clicks) | Artur |
| 06 | **It also handles dipping and crossing faults.** | the crossing-faults 3D view, turning | Artur |
| 07 | **What we tested** — synthetic CO₂ storage and geothermal models with a known fault | Sławek's slide: prior realizations of both models; models · parameters · observations | Sławek |
| 08 | **Fault distance and multiplier identified best** | Sławek's slide: one fault and four wells; two faults and two wells | Sławek |
| 09 | **Geological uncertainty hides the fault** | Sławek's slide: truth · known geology · uncertain geology | Sławek |
| 10 | **Well test sensitivity to fault distance** | Sławek's slide: model · data match · buildup against distance | Sławek |
| 11 | **Effect of fault transmissibility** | Sławek's slide: multiplier updated vs fixed | Sławek |
| 12 | **Where it matters, and who can use it.** | three uses (geothermal doublets near faults · CO₂ containment · designing well tests) and the users (candidates); maturity in words, no TRL | Artur |
| 13 | **Looking back, and our advice for IC2027.** | what worked · what we would do differently · our constraints — **only what the team gives** | both |
| 14 | **Next: a real field, fractures, and designing the well test.** | three steps, plus the software release | Artur |
| 15 | **Well data can now identify the fault.** | closing | |

Backups stay below their slide for questions: the deliverables in detail (no "report"), the OPM Flow check, the
workflows of the guide, the staircase demo, the 3D dipping fault, graben / T-junction / relay, the twelve CO₂ cases,
every geothermal experiment.

## Removed from the main line

03 project tasks, 04 why a library, 05 how we built it, 06 the toolbox, 07 staircase demo, 08 3D fault (they repeated
"the library puts the fault in the grid" six times) → 05 and 06 above, the rest as backups. The TRL block, the TRL ladder
and the "slowed us down → change" slide → replaced by 12 and 13.

## Needed from the team before building

- 13: what worked, what you would do differently, the constraints to mention, the advice for IC2027.
- 04: the wording of deliverable 3 (the guide) — confirm.
