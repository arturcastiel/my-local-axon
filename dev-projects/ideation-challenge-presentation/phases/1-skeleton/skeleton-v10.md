# V10 slide skeleton — clean slides on the story spine

Companion: `story-v10.md` (story, threads, beat sheet). 2026-11-24.
**Skeleton only — owner approval required before any v10 source or HTML. v9 stays current and frozen.**

- **Envelope:** the same provisional 25-minute Part 1 slot as v6–v9. It is unconfirmed.
  Planned: **18:50** including the closing, which leaves **6:10** buffer. V9 planned about 23:00.
- **Size:** 28 main frames (24 Part 1 + the Part 2 divider + 3 reserved slots) and 8 appendix frames.
  V9 had 31 main + 6 appendix.
- **On-screen text:** v9 Part 1 slides average about **128 words** each (summed over all stages).
  The v10 target is **≤ 40 words visible at any moment** and **≤ 60 per slide**.
- **Science:** reuse the existing scenes, computed endpoints, cases and exporter unchanged. No new numbers.

## Cleaning rules (apply to every slide)

| v9 element | v10 | Where the content goes |
|---|---|---|
| Headline | One full-sentence assertion, ≤ 12 words | — |
| Body text | ≤ 1 short line per stage; one number per stage | Rest → speaker notes |
| "Next: …" line | **Removed** | Spoken transition (story beat sheet) → notes |
| "THE STEPS" code panel | **Removed**; at most one function tag (e.g. `dip_grid`) | Full calls → appendix **A8** + fieldbook |
| "WHAT CHANGES IN THE GRID FILE" ledger | Replaced by a 3-icon strip **pillars · depths · faces** (lit = changed) | Zone row → notes |
| Case tags with negations ("NOT THE PREVIOUS TEACHING GRID") | Short positive tag: *Teaching grid* · *Benchmark model* · *File-workflow case* | Negation → notes |
| Section eyebrows ("PART 1B · …", "READ / WRITE / CHECK") | Spine progress strip **Apply · Export · Simulate · Check** | — |
| On-slide caveats ("Workflow map, not a new simulator run", "This does not validate every reservoir model", proposal-paraphrase line, "pending is not passed") | Notes | **Kept visible:** the *schematic* tag on conceptual drawings, plus the limits line on slide 23 |
| Cover UI hints ("O: overview · M: motion · drag …") | Removed from the cover | Help overlay / notes |
| Stages | ≤ 4 per slide; ≤ 2–3 view changes (existing rule) | — |

## Slide-by-slide

"Source" is the v9 slide whose scene is reused. "On screen" lists *everything* visible; nothing else is printed.

### Act I · Why it is hard (0:00–5:20)

| # | Source | Headline (on slide) | On screen — only this | Stg | Moved off-slide | Cue |
|---|---|---|---|---|---|---|
| 1 | S1 `cover` | Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications | Authors · chips **POSITION · DIP · THROW** · tagline *From a fault hypothesis to a model we can test.* | 1 | UI hints; "THE GRID fixed or moving" chip | 0:00–0:15 |
| 2 | S2 `challenge` | What if the fault is not where our model puts it? | Two candidate fault positions *(schematic)* → *A different position: different flow paths and pressure.* | 2 | Challenge wording, CO₂/geothermal caveat → notes; "obstacle" box → slide 5 | 0:15–1:15 |
| 3 | S5 `grid3d` | A corner-point grid: cells hang on straight pillars. | Grid → one cell → 8 corners. Labels: *pillar (COORD)*, *corner depth (ZCORN)*. Tag: *Teaching grid · 16 × 8 × 6* | 3 | 153-pillar count, explanatory sentences | 1:15–2:05 |
| 4 | S6 `fault-input` | In the model, a fault is a set of named cell faces. | Faces highlighted (8 in plan × 6 layers) → one-line record `FAULTS 'F1' …` → chip *MULTFLT scales its connection transmissibility — a separate control* | 3 | "FAULTS alone does not seal", MULTFLT details → notes | 2:05–2:55 |
| 5 | S7 `nnc-intro` | Offset decides which layers touch across a fault. | Tag *Benchmark model*. Regular contact → 5 m throw: **6 cross-layer contacts** (blue) → *To move a fault, we must move it in the mesh — not on the map.* | 3 | Flow-generated vs explicit NNC/EDITNNC → notes | 2:55–3:45 |
| 6 | S3 `proposal` | Our answer: make fault geometry a model parameter. | Cards **Position** (where) · **Dip** (how steep) · **Throw** (how far offset) → two routes: *fixed grid: faces* / *moving grid: corners* → footer **D1** mesh parametrization · Part 1 · **D2** data assimilation · Part 2 · **D3** report · draft v4 | 3 | Research-question box, paraphrase caveat, geometry-vs-transmissibility → notes | 3:45–4:35 |
| 7 | S4 `summary` + S26 `handoff` | Four steps: apply, export, simulate, check. | Spine, one result per step: **Apply** position, dip, throw · **Export** new files, deck untouched · **Simulate** OPM Flow, small benchmark · **Check** contacts match | 4 | Library names → slide 23 notes; ECLIPSE → slide 23 | 4:35–5:20 |

### Act II · Apply: turn the parameters (5:20–14:00)

| # | Source | Headline | On screen — only this | Stg | Moved off-slide | Cue |
|---|---|---|---|---|---|---|
| 8 | S9 `part1` | Can we move the fault without moving the mesh? | *Option 1: keep every corner; change only the fault faces.* | 1 | Presenter eyebrow | 5:20–5:30 |
| 9 | S10 `w1` | A trace picks cell faces; the mesh stays put. | Trace → **15 faces** → **1.47×** longer than the trace → ±60 m shift: **1.27–1.47×** | 3 | Code panel, 511 m, ledger | 5:30–6:20 |
| 10 | S11 `w2` | A dipping fault needs faces at every depth. | 45° plane → top trace only misses the dip → 3D: **48 vertical + 16 flat faces** → *A staircase cannot slide.* | 3 | Code, grid extents | 6:20–7:05 |
| 11 | S12 `div-moves` | What if the staircase is not enough? | *Option 2: let the mesh follow the fault — same cells, corners move.* | 1 | — | 7:05–7:15 |
| 12 | S13 `w3` | Position: fit the pillars to the fault. | **101 pillars** move ≤ **28.7 m**; depths stay → **1.06×** vs **1.47×** → ±30 m shift: stays **0.96–1.06×** | 3 | Surface-fit stage → notes (or A8); code | 7:15–8:15 |
| 13 | S14 `w6` | Dip: tilt the pillars to a prescribed angle. | **60°**; fade-out within 150 m → fold check: **15° refused, 30° passes** · small tag *Fit = target coordinates · Tilt = angle* | 3 | Volume change % → notes; code | 8:15–9:15 |
| 14 | S15 `w4` | Throw: offset the layers across the fault. | **20 m** down → **8 intended faces open, 0 unexpected** → finite fault: tapers **20 → 0 m** at the tip | 3 | Code, ledger | 9:15–10:15 |
| 15 | S16 `w7` + S18 `zone-dip` | A zone keeps the change local. | Zone: **192 cells** within 100 m — selecting moves nothing → dip without zone: **480 / 768** cells move → with zone: **192, 0 outside** | 3 | "Zone is not a fault" → subtitle; standalone zone slide dropped | 10:15–11:05 |
| 16 | S17 `div-combine` | Do the parameters work together? | *Real faults combine all three — and form networks.* | 1 | Appendix pointer | 11:05–11:15 |
| 17 | S19 `w5` | To offset a dipping fault, set its dip first. | 60° target → route A *fit* / route B *tilt* → both slide **15 m**, **8 faces** open; both run in the simulator | 3 | Volume %, code | 11:15–12:25 |
| 18 | S20 `wcg` | Graben: two faults, the middle block drops. | Fit (**89 pillars**, ≤ 24 m) → dip **65°** → throw **20 m**: **18 faces** open, none elsewhere | 3 | Code | 12:25–13:25 |
| 19 | S21 `wcx` | Three crossing faults: six blocks, same three steps. | Dips **70 / 60 / 70°**, throws **15 / 10 / 8 m** → **six blocks**, **36 faces** open, none elsewhere | 2 | Four-depth pillar detail → notes | 13:25–14:00 |

### Act III · Export, simulate, check (14:00–17:50)

| # | Source | Headline | On screen — only this | Stg | Moved off-slide | Cue |
|---|---|---|---|---|---|---|
| 20 | S22 `div-field` | Did the model receive the fault we intended? | *Pictures are not proof: write, read back, simulate.* | 1 | — | 14:00–14:10 |
| 21 | S23 `w8` | Export writes new files; the original deck is only read. | Tag *File-workflow case*. F1 read (8 faces) → **7 files** written → read back: **dip 60.0°**, original unchanged | 3 | Per-keyword list → A5; code | 14:10–15:10 |
| 22 | S24 `nnc` | The simulator finds exactly the contacts we predicted. | Tag *Benchmark model · 6 × 2 × 4*. 5 m → 6 cross-layer contacts → 15 m: **10 / 10 pairs match** → T error **4.81e-07** (gate 5e-6) · water balance passes | 3 | Residual values, "does not validate every model" → notes + slide 23 | 15:10–16:40 |
| 23 | S25 `delivered` + S26 | Apply, export, simulate, check: demonstrated. | Spine with four ticks → **D1** demonstrated · **D2** Part 2 · **D3** draft v4 → limits line: *Small benchmark, OPM Flow only — ECLIPSE untested. Dip/zone not yet released.* | 2 | Owners, tags, writer patch, method boundaries → notes | 16:40–17:50 |

### Act IV · Handoff and close

| # | Source | Headline | On screen | Stg | Moved off-slide | Cue |
|---|---|---|---|---|---|---|
| 24 | S27 `part2` | Part 2 · Data assimilation | *The fault is now a set of parameters. Which values fit the data?* · Sławomir Szklarz | 1 | — | 17:50–18:10 |
| 25–27 | S28–30 | Reserved for Part 2 | **Unchanged and empty** | — | — | Separate budget |
| 28 | S31 `closing` | What if the fault is not where our model puts it? | *Now we can move it — and test it.* · authors · fieldbook link | 1 | "Appendix: …" line | 18:10–18:50 |

## Appendix (all retained; two added)

| ID | Source | Content |
|---|---|---|
| A1 | S32 `wct` | T-junction |
| A2 | S33 `wcr` | Relay ramp |
| A3 | S34 `w9` | 3D slide limits and refusals |
| A4 | S35 `chooser` | Nine documented workflows (also the "what we delivered" detail) |
| A5 | S36 `io` | File interface |
| A6 | S37 `nnc-detail` | Benchmark detail and rate table |
| **A7** | S8 `simulator-inputs` | **Moved from main:** what else the simulator needs (rock, fluids, initial state, wells) |
| **A8** | *new*, built from the removed code panels | **The calls behind each slide:** one table of slide → function calls → fieldbook lesson |

## v9 → v10 change map (nothing scientific is lost)

| v9 | v10 |
|---|---|
| S1–S7 | Slides 1, 2, 3, 4, 5, 6 — reordered: problem (2–5) before proposal (6) |
| S4 summary | Merged with the S26 workflow into slide 7 (the spine) |
| S8 simulator inputs | → **Appendix A7** |
| S16 zone alone | Merged into slide 15 |
| S25 audit + S26 workflow | Slide 7 (plan) + slide 23 (plan completed) |
| All "THE STEPS" panels | → **Appendix A8** |
| All "Next:" lines and on-slide caveats | → speaker notes |

## Open decisions (to ask one at a time after approval)

1. **Simulator-inputs slide:** move to the appendix (proposed), or keep it in the main deck as you asked in v8?
2. **Proposal paraphrase caveat:** can it leave the slide, i.e. has the paraphrase been checked against the original PPTX?
3. **"Slip" or "throw":** the cover says SLIP δ; the deck says throw. Proposed: **throw** everywhere.
4. **File-change ledger:** replace it with the 3-icon strip (proposed), or keep the full COORD/ZCORN/FAULTS/FLTZONE ledger?
5. **Code on slides:** none, or one function tag (proposed)?
6. **Closing placement:** after Part 2 (as in v9), or immediately after slide 24?
