# FaultGeometry close-out — how to present deck v2

Meeting: Ideation Challenge 2026 close-out, 1 December 2026, on site, small committee.
Deck: `Ideation-Closeout-v2.html` — 17 main slides (backups sit below their slide, ↓). Press **S** for the speaker
view with the notes; **→** steps through each slide's stages; **M** toggles motion.

## The story in one line

> *A fault is only as uncertain as the model lets it be. We made the fault a parameter the data can move — it works
> and is verified; it is ready to be taken to real fields and real users.*

## The arc (five acts, ~18 min + questions)

| Act | Slides | Question it answers | Time |
|---|---|---|---|
| 1 · The question | 01–04 | What did we set out to do, and what do we have? | 4 min |
| 2 · The build | 05–09 | Why a library, how we built it, what it can do — everything moves | 6.5 min |
| 3 · The test | 10–11 | Can the data move the fault? (data-assimilation part) | 3 min |
| 4 · The verdict | 12 | Impact, users, TRL, how it went | 2 min |
| 5 · The way forward | 13–17 | What next, to which TRL, with whom; advice for IC2027 | 3.5 min |

Holger's asks and where they are answered:

| Ask in the e-mail | Slide |
|---|---|
| execution, way of working | 03 (what we have), 12 (what worked, what was critical) |
| realized impact | 03, 06 (verified against OPM Flow), 07–09 (what it can do) |
| potential impact, user groups | 12 |
| technical maturity (TRL) | 12 (now), 15 (route to TRL 5) |
| positive and critical reflections | 12 |
| next TRL level, follow-up | 13–15 |
| recommendations for IC2027 | 16 |

## Opening (optional, 15 s, before slide 01)

> "What if the fault is not where our model puts it? In most of our models we could not even ask that question —
> the fault is frozen into the grid."

## Slide by slide

**01 · Cover** (30 s) — "We set out to make the fault itself something the data can move: its position, its dip,
its throw. Here is where we got, how it went, and whether it is worth taking further."

**02 · What we proposed** (1.5 min, 5 clicks) — the key picture of the talk.
- INPUT: the parameters and the geometric object are the same fault seen two ways. Position, strike and length draw a
  line on the map; dip turns it into a plane; throw offsets one side. And back: a line or plane from interpretation is
  fitted to its parameters.
- OPERATOR: the libraries put that object into the existing grid. OUTPUT: plain grid and fault files.
- The loop: data assimilation compares with data and changes the parameters.
- D1–D3; D3, the report, became the guide.
- → "What do we have now?"

**03 · What we have done** (1 min) — D1 done; D2 done on synthetic cases; D3 is the guide: "the examples are there —
anyone can rerun them and do everything we show today". Experiments partly: no real field yet — say it.
→ "Why did it need doing?"

**04 · Project tasks** (1 min, 3 clicks) — the synthetic CO₂ model; click: 200 prior faults — that is the
uncertainty; in a fixed grid each would be a staircase. Click: four tasks — library, data assimilation, synthetic
cases, guide. → "Why a library?"

**05 · Why a library** (1 min, 3 clicks) — many members × several iterations × each its own fault ⇒ no hand work.
What fails; what the library must guarantee. (No numbers on purpose; they come with the data-assimilation part.)
→ "So we built two libraries."

**06 · How we developed it** (1.5 min, 3 clicks) — two libraries + the guide; built to be used; the proof: OPM Flow
builds exactly the connections we predict. Name the open items. → "What can they do? Everything moves."

**07 · The toolbox** (1 min, 5 clicks) — let the thumbnails run: represent, move, confine, deliver. Each card is a
worked example in the guide (and a link to the close-up). → "Two of them close up. First: why a fixed grid is not
enough."

**08 · Staircase, then deform** (1.5 min, 6 clicks) — *the demo moment; slow down.*
1. a fault line; 2. keep the grid → staircase; 3. move the line → it jumps, the chart swings ("this roughness is what
the data-assimilation update sees"); 4. deform: the pillars move onto the line; 5. the faces follow the fault
(1.47 → 1.06); 6. move the line again → the grid follows smoothly. → "And in 3D, with dip and throw."

**09 · A dipping fault in 3D** (1.5 min, 5 clicks) — the camera turns to look along the fault at each slide.
60° plane → deform → slide 15 m → or set the dip to exactly 60° → slide. Invite a drag of the 3D view if asked.
"These are the three parameters the data will move." → "Now: can the data move them?"

**10 · Data assimilation: CO₂ injection** (≈ 2 min) — *to be completed by the data-assimilation part (set-up, data,
result, figure).* Backup below: an example output (prior/posterior members).

**11 · Data assimilation: geothermal** (≈ 1 min) — *to be completed.*

**12 · Potential impact and reflections** (2 min, 3 clicks) — impact and users; TRL: libraries 4, data assimilation 3,
the idea 3 (the weakest part sets the level); then what worked and what was critical — say the critical points
plainly, the committee asked for them. → "So, is it worth taking further? Here is how."

**13 · Next in science** (1 min, 4 clicks) — damage zone; fracture networks; which data constrain the fault; design of
well tests. → "Then application."

**14 · Next in application** (1 min, 3 clicks) — real field; field development decisions; induced seismicity risk.
→ "And the software that carries it."

**15 · Next in software, route to TRL 5** (1 min, 3 clicks) — the software list; the ladder 3 → 4 → 5 (TRL 5 = field
decks run by an outside user + a field-like model with realistic data); partners (candidates); publications and the
LUPRA. → "And for next year's challenge…"

**16 · Recommendations for IC2027** (45 s, 2 clicks) — four changes (access at kick-off, a user at mid-term,
integration time, an interim demo), one keep (open source, tests, worked examples). → closing.

**17 · Closing** (15 s) — "The fault is now a parameter the data can move. Next: fractures, real fields, and users."
Then questions.

## If time is short (≈ 12 min)

Skip 05 (say its title line on 04), run 07 in two clicks, merge 13–14 into one sentence each, keep 08, 09 and 12 in
full — they carry the result and the verdict.

## Hand-over

The data-assimilation part (10–11) has its own presenter; agree the hand-over sentence at the end of 09
("these are the three parameters the data will move") and the return at 12.

## Backups for questions (↓ under each slide)

04 ↓ the challenge schematic · 06 ↓ the Flow benchmark (contacts, transmissibility) · 07 ↓ the workflows at a glance
and the chooser · 08 ↓ workflows 1 and 3 in full · 09 ↓ tilt (fold check), slide, zone, combined networks ·
10 ↓ an example output of the case runs.

## Open before 1 December

- Data-assimilation content for 10 and 11 (set-up, data, results, figures, ensemble numbers).
- Confirm the authors line on the cover (Eduardo Barros included).
- Effort and timeline, if the committee should see them (not on the slides yet).
