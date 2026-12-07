# FaultGeometry close-out — how to present deck v8

Meeting: Ideation Challenge 2026 close-out, 1 December 2026, on site, small committee.
Deck: `Ideation-Closeout-v8.html` — 16 slides (backups sit below their slide, ↓). **S** opens the speaker view with
the notes; **→** steps through each slide's stages; **M** toggles motion.

## The story in one line

> *The data can identify where the fault is: we built the software that lets them, it is verified and handles complex
> faults, and the data-assimilation cases show what the data find. Next: richer geology, better data, real fields — the
> route to TRL 5.*

## The arc: five questions, one per act (~18 min + questions)

| Act | Slides | The question | Time |
|---|---|---|---|
| 1 · The idea | 01–04 | Why it matters, what we set out to do, what we delivered | 4 min |
| 2 · The tool | 05–10 | Why a library, how we built it, and what it can do | 8 min |
| 3 · The test | 11–12 | Can the data identify the fault? What do they find? | 3 min |
| 4 · Looking back | 13–14 | Is it promising, and what would we do differently? | 3 min |
| 5 · Looking forward | 15–16 | What next, toward TRL 5? | 1.5 min |

Holger's asks and where they are answered:

| Ask in the e-mail | Slide |
|---|---|
| execution, way of working | 03 (all delivered), 13 (what worked, what was critical), 14 |
| realized impact | 03, 06 (verified against OPM Flow), 07–10 (what it can do), 11–12 (what the data find) |
| potential impact, user groups | 13 |
| technical maturity (TRL) | 13 |
| positive and critical reflections | 13, 14 |
| recommendations for IC2027 | 14 |
| perspective to the next TRL, follow-up | 15 |

## Opening (optional, 15 s)

> "What if the fault is not where our model puts it? In most of our models we cannot even ask — the fault is frozen
> into the grid."

## Slide by slide

| # | Slide | Clicks | Say | Hand-over to the next |
|---|---|---|---|---|
| 01 | Cover | – | We set out to let the data identify where the fault is: position, dip, throw. | "Why does it matter?" |
| 02 | Why: wells close to faults | – | Six Dutch geothermal projects, all with wells close to faults. The fault’s position comes from interpretation and is uncertain; it decides how the wells connect; in our models it stays where it was drawn. | "So here is what we proposed." |
| 03 | Proposed and done | 5 | Input = parameters ⇄ geometric object (line → plane → offset); operator = the libraries; output = grid and fault files; the loop = data assimilation. Last click — the deliverables we promised, all delivered: deliverable 1 (fault parameterization); deliverable 2 (data-assimilation workflow), on synthetic cases; deliverable 3, a guide with worked examples; the planned experiments on synthetic cases — a real field is next. | "Why did it need doing? Look at our synthetic case." |
| 04 | Project tasks | 5 | *The point: data assimilation must try many fault positions, and each must enter the grid.* The synthetic CO₂ model — "a sealing fault, somewhere here?" → 200 candidates from the prior → zoom on one: the fixed grid makes a staircase, up to 9 m off the line → the library moves the pillars onto it (4.3 → 0.3 m, computed on this grid) → four tasks. | "But one candidate is the easy part." |
| 05 | Why a library | 4 | Four members of the same prior, same window, same grid: each its own fault, its own grid → at every iteration again, no one in the loop → what fails → four guarantees. | "So we built two." |
| 06 | How we built it | 3 | Two libraries + the guide; built to be used; OPM Flow builds exactly our connections. Name the open items. | "What can they do?" |
| 07 | The toolbox | 5 | Let it run: represent, move, confine, deliver; every card is a worked example in the guide. | "Two close up." |
| 08 | Staircase, then deform | 6 | *Slow down — the demo.* Fixed grid → staircase jumps (chart swings); deform → the grid follows; 1.47 → 1.06. | "And in 3D." |
| 09 | A dipping fault in 3D | 5 | Deform, slide 15 m; or set the dip to exactly 60°, slide. The same cells. | "One fault is the easy case." |
| 10 | Crossing faults | 5 | *The show-off.* One polyline + two lines → fit, tilt, slide → six blocks; let it turn. A computed small-grid case. | "These are the parameters the data will move." |
| 11 | What we tested | 2 | Two synthetic models with a known truth: CO₂ storage (99 × 99 cells, 8 years of injection) and a geothermal doublet (100 × 100 × 7 cells, a 24 h test, then 13 days shut in); 100 members each. Updated: the fault (position, strike, length, dip, throw, multiplier), sometimes porosity and permeability. Observed: injector pressure, the CO₂ plume, well-test pressure 12–300 h after shut-in (± 0.005 bar). ES-MDA in ERT. | "So what do the data find?" |
| 12 | What the data find | 5 | *The answer of the talk.* Bars = share of the prior spread the data removed. One fault, four wells: distance 75 %, strike 64 %, multiplier 49 %; throw 8 %, length 3 %, dip 1 %. Two faults: each distance found (62, 66 %). Multiplier and throw compete: fix the multiplier and the throw is found (8 → 51 %; 81.2 → 126.5 m against 136.0 m). CO₂, plume observed: geology known → the posterior finds the fault; geology uncertain → it moves away (centre error grew in 6 of 6). A narrower ensemble is not evidence the fault was found. | "So, is it promising?" |
| 13 | Impact and reflections | 3 | Impact and users; TRL 4 libraries / 3 data assimilation / 3 overall; what worked, what was critical — plainly. | "What we would change." |
| 14 | Looking back · advice for IC2027 | – | *The team’s own words — to be filled.* (IC2027 = the next Ideation Challenge; the committee asks for recommendations.) | "And for this project, what next?" |
| 15 | Next steps | 4 | Geology (is the fault alone?) → data (which data find it?) → decisions (what does it change?), carried by the software from TRL 3 to 5; publications and the LUPRA. | – |
| 16 | Closing | – | "The data can identify where the fault is. Next: fractures, real fields, and users." | Questions. |

## If time is short (≈ 12 min)

On 12, run stages 1, 4 and 5 (one fault, CO₂ known, CO₂ uncertain). Say 05 in one sentence on the last click of 04 and skip it; run 07 in two clicks; keep 08, 09, 10 and 13 in full — they carry the result
and the verdict.

## Hand-over to the data-assimilation part

Out on 10: "these are the parameters the data should identify". Back on 13: "so, is it promising?".

## Backups for questions (↓)

03 ↓ the deliverables in detail (what we promised · what we delivered) · 04 ↓ the challenge schematic · 06 ↓ the Flow benchmark · 07 ↓ the workflows at a
glance and the chooser · 08 ↓ workflows 1 and 3 in full · 09 ↓ tilt (fold check), slide, zone · 10 ↓ graben,
T-junction, relay ramp · 11 ↓ an example output of the case runs · 12 ↓ how far a well test reaches, the twelve CO₂ cases, every geothermal experiment · 15 ↓ the route to TRL 5 in detail.

## Open before 1 December

- Slide 14: the team’s own words (what worked · what we would do differently · advice for IC2027).
- Data-assimilation numbers on 11, 12 and their backups: drawn from the study's review material and notes — confirm with their author (co-owner of the data-assimilation part).
- Confirm the authors line on the cover (Eduardo Barros included).
- Effort and timeline, if the committee should see them.
