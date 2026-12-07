# FaultGeometry close-out — how to present deck v18

Meeting: Ideation Challenge 2026 close-out, 1 December 2026, on site, small committee.
Deck: `Ideation-Closeout-v18.html` — 15 slides (backups sit below their slide, ↓). **S** opens the speaker view in a second window: the notes, the next slide, a talk timer and whether you are ahead or behind (the notes' 'starts at' marks); the arrow keys in that window drive the deck. Put it on the laptop screen, the deck on the projector; if the browser asks, allow pop-ups for the file. **→**, **Space**, **Page Down** (a clicker) step through each slide's stages and then to the next main slide — never into the backups; **↓** opens the backups under a slide, and Page Down from a backup returns to the main line; **M** toggles motion.

**On site**: the deck is one offline file and fits any projector (checked at 1920×1080, 1366×768, 1280×800, 1024×768).
If the browser fails, `Ideation-Closeout-v18.pdf` has every slide at its final step, backups included.

## The story in one line

> *The data can identify where the fault is: we built the software that lets them, it is verified and handles complex
> faults, and the data-assimilation cases show what the data find. Next: richer geology, better data, real fields — the
> route to TRL 5.*

## The arc: five questions, one per act (~16 min + questions)

| Act | Slides | The question | Time |
|---|---|---|---|
| 1 · The idea | 01–04 | Why it matters, what we set out to do, what we delivered | 4.5 min |
| 2 · The tool | 05–09 | How we built it, and what it can do | 5.25 min |
| 3 · The test | 10–11 | Can the data identify the fault? What do they find? | 3.25 min |
| 4 · Looking back | 12–13 | Is it promising, and what would we do differently? | 1.25 min |
| 5 · Looking forward | 14–15 | What next, toward TRL 5? | 1.75 min |

Holger's asks and where they are answered:

| Ask in the e-mail | Slide |
|---|---|
| execution, way of working | 03 (all delivered), 12 (what worked, what was critical), 13 |
| realized impact | 03, 05 (verified against OPM Flow), 06–09 (what it can do), 10–11 (what the data find) |
| potential impact, user groups | 12 |
| technical maturity (TRL) | 12 |
| positive and critical reflections | 12, 13 |
| recommendations for IC2027 | 13 |
| perspective to the next TRL, follow-up | 14 |

## Opening (optional, 15 s)

> "What if the fault is not where our model puts it? In most of our models we cannot even ask — the fault is frozen
> into the grid."

## Slide by slide

| # | Slide | Clicks | Say | Hand-over to the next |
|---|---|---|---|---|
| 01 | Cover | – | We set out to let the data identify where the fault is: position, dip, throw. | "Why does it matter?" |
| 02 | Why: wells close to faults | – | Six Dutch geothermal projects, all with wells close to faults. The fault’s position comes from interpretation and is uncertain; it decides how the wells connect; in our models it stays where it was drawn. | "So here is what we proposed." |
| 03 | Proposed and done | 5 | Input = parameters ⇄ geometric object (line → plane → offset); operator = the libraries; output = grid and fault files; the loop = data assimilation. Last click — the deliverables we promised, all delivered: deliverable 1 (fault parameterization); deliverable 2 (data-assimilation workflow), on synthetic cases; deliverable 3, a guide with worked examples; the planned experiments on synthetic cases — a real field is next. | "Why did it need doing? Look at our synthetic case." |
| 04 | Project tasks | 5 | *The point: data assimilation must try many fault positions, and each must enter the grid.* The synthetic CO₂ model — "a sealing fault, somewhere here?" → 200 candidates from the prior → zoom on one: the fixed grid makes a staircase, up to 9 m off the line → the library moves the pillars onto it (4.3 → 0.3 m, computed on this grid) → four tasks. | "So we built two libraries." |
| 05 | How we built it | 3 | Two libraries + the guide; built to be used; OPM Flow builds exactly our connections. Name the open items. | "What can they do?" |
| 06 | The toolbox | 5 | Let it run: represent, move, confine, deliver; every card is a worked example in the guide. | "Two close up." |
| 07 | Staircase, then deform | 6 | *Slow down — the demo.* Fixed grid → staircase jumps (chart swings); deform → the grid follows; 1.47 → 1.06. | "And in 3D." |
| 08 | A dipping fault in 3D | 5 | Deform, slide 15 m; or set the dip to exactly 60°, slide. The same cells. | "One fault is the easy case." |
| 09 | Crossing faults | 5 | *The show-off.* One polyline + two lines → fit, tilt, slide → six blocks; let it turn. A computed small-grid case. | "These are the parameters the data will move." |
| 10 | What we tested | 2 | Two synthetic models with a known truth: CO₂ storage (99 × 99 cells, 8 years of injection) and a geothermal doublet (100 × 100 × 7 cells, a 24 h test, then 13 days shut in); 100 members each. Updated: the fault (position, strike, length, dip, throw, multiplier), sometimes porosity and permeability. Observed: injector pressure, the CO₂ plume, well-test pressure 12–300 h after shut-in (± 0.005 bar). ES-MDA in ERT. | "So what do the data find?" |
| 11 | What the data find | 5 | *The answer of the talk.* Bars = share of the prior spread the data removed. One fault, four wells: distance 75 %, strike 64 %, multiplier 49 %; throw 8 %, length 3 %, dip 1 %. Two faults: each distance found (62, 66 %). Multiplier and throw compete: fix the multiplier and the throw is found (8 → 51 %; 81.2 → 126.5 m against 136.0 m). CO₂, plume observed: geology known → the posterior finds the fault; geology uncertain → it moves away (centre error grew in 6 of 6). A narrower ensemble is not evidence the fault was found. | "So, is it promising?" |
| 12 | Impact and reflections | 3 | Impact and users; TRL 4 libraries / 3 data assimilation / 3 overall; what worked, what was critical — plainly. | "What we would change." |
| 13 | Looking back · advice for IC2027 | – | *The team’s own words — to be filled.* (IC2027 = the next Ideation Challenge; the committee asks for recommendations.) | "And for this project, what next?" |
| 14 | Next steps | 4 | Geology (is the fault alone?) → data (which data find it?) → decisions (what does it change?), carried by the software from TRL 3 to 5; publications and the LUPRA. | – |
| 15 | Closing | – | "The data can identify where the fault is. Next: fractures, real fields, and users." | Questions. |

## Pacing

| # | starts at | ends at |
|---|---|---|
| 01 | 00:00 | 00:45 |
| 02 | 00:45 | 01:15 |
| 03 | 01:15 | 02:45 |
| 04 | 02:45 | 04:30 |
| 05 | 04:30 | 05:15 |
| 06 | 05:15 | 06:15 |
| 07 | 06:15 | 07:30 |
| 08 | 07:30 | 08:30 |
| 09 | 08:30 | 09:45 |
| 10 | 09:45 | 11:00 |
| 11 | 11:00 | 13:00 |
| 12 | 13:00 | 14:00 |
| 13 | 14:00 | 14:15 |
| 14 | 14:15 | 15:45 |
| 15 | 15:45 | 16:00 |

Total ≈ 16:00 (the notes open with the same marks).

## If time is short (≈ 12 min)

On 11, run stages 1, 4 and 5 (one fault, CO₂ known, CO₂ uncertain). run 06 in two clicks; keep 07, 08, 09 and 12 in full — they carry the result
and the verdict.

## Hand-over to the data-assimilation part

Out on 09: "these are the parameters the data should identify". Back on 12: "so, is it promising?".

## Questions to expect, and where the answer is

| Question | Answer | Where |
|---|---|---|
| Did you deliver what you promised? | Yes, all three, plus the experiments on synthetic cases. | 03 ↓ |
| Is the software verified? | OPM Flow builds exactly the fault connections we compute. | 05 ↓ |
| Which data find the fault? | Pressure finds where it is and how much it seals; not its shape. | 11 ↓ |
| What if the geology is wrong? | The fault is missed, and the answer still looks confident. | 11 ↓ |
| How long must a well test be? | Longer shut-ins see faults further away. | 11 ↓ |
| What does TRL 5 take? | A real field, a packaged job, a first outside user. | 14 ↓ |
| Who would use it? | Candidates only: modellers, data-assimilation teams, GDN projects. | 12 |

## Backups for questions (↓)

03 ↓ the deliverables in detail (what we promised · what we delivered) · 04 ↓ why a library (four prior members, every iteration), the challenge schematic · 05 ↓ the Flow benchmark · 06 ↓ the workflows at a
glance and the chooser · 07 ↓ workflows 1 and 3 in full · 08 ↓ tilt (fold check), slide, zone · 09 ↓ graben,
T-junction, relay ramp · 10 ↓ an example output of the case runs · 11 ↓ how far a well test reaches, the twelve CO₂ cases, every geothermal experiment · 14 ↓ the route to TRL 5 in detail.

## Open before 1 December

- Slide 13: the team’s own words (what worked · what we would do differently · advice for IC2027).
- Data-assimilation numbers on 11, 12 and their backups: drawn from the study's review material and notes — confirm with their author (co-owner of the data-assimilation part).
- Confirm the authors line on the cover (Eduardo Barros included).
- Effort and timeline, if the committee should see them.
