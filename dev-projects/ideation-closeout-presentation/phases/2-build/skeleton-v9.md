# FaultGeometry close-out — skeleton v9 (plan for deck v7)

Owner, 2026-11-27 evening: the five review slides (07–11 in v6) look poor next to ours. Keep **our design**, take
**Sławek's ideas**, organize better.

## What we keep from each side

| From our deck (v4–v6) | From Sławek's review and comments |
|---|---|
| the visual language: computed figures, animation, big numbers, clean cards | motivation: wells close to faults in Dutch projects |
| the synthetic-case zoom (staircase → grid follows) | "identify the fault", never "move" |
| the crossing-faults 3D view | his five findings — each becomes one of our slides, his finding as the title, in plain words |
| the bars "spread removed by the data" (v5) | one message per slide; few words; plain language |
| the truth / known / uncertain geology strip (v5) | deliverables shown as delivered; no report |
| the speaker notes carrying the detail | the slides must not need reading while we talk |

## Rules (unchanged from v8)

One message per slide = its title · one visual · ≤ 3 short lines · ≤ 3 clicks · no jargon on slides (ES-MDA, MULTFLT,
COORD, "library") · ≤ 15 main slides · every number from the study material.

## Running order — four acts, each slide a different message

| # | Title = the message | Visual (ours) | Carries |
|---|---|---|---|
| **Act 1 · Why** |
| 01 | FaultGeometry: identifying faults from well data | cover with our three-parameter panel: position · dip · throw = what the data should identify | |
| 02 | Wells are often drilled close to faults, and the fault's position is uncertain. | six Dutch projects (v6) | Sławek's motivation |
| 03 | Can well data tell us where the fault is? | our v5 input → software → grid → simulate chain, simplified to one loop: candidate faults → simulate → compare with well data → keep the ones that match | the idea in one picture |
| **Act 2 · What we built** |
| 04 | We delivered what we promised. | three ✓ cards (v6) | not "unfinished" |
| 05 | Every candidate fault needs its own grid, and our software builds it. | the synthetic zoom: 200 candidates → staircase → grid follows (v5/v6) | why the software |
| 06 | It handles dipping and crossing faults. | crossing faults, turning (v6) | show-off |
| **Act 3 · What the data find** (his findings, our design; one slide each) |
| 07 | We tested it on two models where we know the true fault. | v5: CO₂ and geothermal model cards + "updated / observed" strip | his "What we tested" |
| 08 | The data find where the fault is, and how much it seals. | v5 bars for one fault (distance, strike, multiplier green; throw, length, dip grey) + one histogram pair | his "distance and multiplier identified best" |
| 09 | Sealing and throw both hold back the flow: fix the sealing, and the throw is found. | v5 section pair (updated vs fixed) + big number 81 → 127 m (truth 136 m) | his "effect of fault transmissibility" |
| 10 | Uncertain geology hides the fault. | v5 strip: truth · geology known · geology uncertain; one red line: "a narrower ensemble is not proof" | his "geological uncertainty hides the fault" |
| 11 | A longer well test sees a fault further away. | **new**: his buildup-vs-distance data redrawn in our style (12 h / 48 h / 300 h, error band) | his "well test sensitivity" → leads to next steps |
| **Act 4 · So what** |
| 12 | Where it matters, and who can use it. | v6 cards: geothermal doublets · CO₂ near faults · designing well tests; users (candidates); where it stands today | |
| 13 | Looking back, and our advice for IC2027. | **the team's own words only** | |
| 14 | Next: a real field, fractures, and designing the well test. | v6 three steps + software band | |
| 15 | Well data can locate the fault, when the geology is known. | closing | |

Backups (↓): deliverables in detail · staircase demo · OPM Flow check · guide workflows · 3D dipping fault · graben /
T-junction / relay · every geothermal experiment · the twelve CO₂ cases · Sławek's original figures, for questions.

## Dropped

Sławek's five review slides as they were (their figures stay available as backups). Nothing new is invented: every
finding on 07–11 is his, kept to what he wrote (e.g. the multiplier is found for one partly open fault, not for two), drawn in our style.

## To decide

- **TRL**: Holger's e-mail asks for "the route to the next TRL"; Sławek asked to remove TRL numbers. Options on 12:
  maturity in words only · one line "today TRL 3–4 → a real field would bring 5" · TRL only in the notes, ready if asked.
- **Who presents Act 3** — and Sławek should see 07–11 before 1 December, since they now present his results in our design.
- **Slide 13** content (what worked · do differently · constraints · IC2027 advice).
