# Self-improvement loop — close-out deck (owner, 2026-11-30)

Run: v9 → v18 (ten versions), non-stop, each built on the previous one, each evaluated. Stop only after v18 is
delivered and evaluated. A watch (recurring schedule) re-starts the loop if it stalls.

## The owner's goals

- A deck the owner presents alone on 1 December 2026, ~15 minutes + discussion, to the IC2026 committee.
- Answer Holger's asks: execution and way of working · realized impact · is a follow-up promising · potential impact ·
  user groups · technical maturity and the route to the next TRL · positive and critical reflections · IC2027 advice.
- **The owner's design** (v4/v5 line: computed figures, animation, the input → operator → output picture, the demo,
  the crossing-faults show-off, the data-assimilation bars). v6/v7 ("one message, few words", the co-presenter's
  review slides) were rejected as horrible. Improve within v8; never restructure toward v6/v7.

## Constraints (hard)

1. ≤ 15 main slides (owner, v3).
2. Every deliverable shown as delivered; deliverable 3 = "A guide with worked examples"; no "report" on any slide.
3. Cover and closing line: "The data can identify where the fault is."
4. Slide "Looking back / IC2027" holds only the team's words: empty frames until given. Never invent reflections,
   causes or lessons.
5. TRL stays (Holger asks).
6. No person named on slides except the authors line; no slide-number references; never mention the manuscript; no
   Norne; nothing loaded from the internet; every number from the study material, the libraries or the benchmark.
7. Never speak for Sławomir: data-assimilation numbers stay marked for his confirmation in the notes.
8. Never name partners, funders or users as committed — candidates only.
9. Never overwrite a delivered version; v1–v8 frozen (sha checked every round).
10. Not taken from the co-presenter's comments (owner's choice): "open libraries" wording, fewer words / one message
    per slide, his slides as his own. Do not re-introduce them.

## Each round

1. **Evaluate** the current version: `check_closeout.py` (gate: 0 errors, 0 overflow, 0 external requests, structure
   clean) + `evaluate.py` (metrics below) + a visual review of every main slide's final stage.
2. **Pick** the highest-value findings that respect every constraint — small, reversible, within the owner's design.
3. **Build** v(n+1) in a new source folder copied from v(n); deliver `Ideation-Closeout-v(n+1).html` and
   `presenting-story-v(n+1).md`; never touch earlier files.
4. **Re-evaluate**, log the round (04-log.md + loop-ledger.md), checkpoint.

## Metrics (evaluate.py)

| Metric | Target |
|---|---|
| main slides | ≤ 15 |
| talk time from the notes (sum of "≈ …" on main slides) | 15 min ± 1 |
| main slides without notes | 0 |
| titles over two lines · footers over one line | 0 · 0 |
| visible text under 13 px on main slides | ↓ |
| images without alt text | 0 |
| guard words on slides (report, manuscript, person names, Norne) | 0 |
| words on main slides (final stage) | report only — no density target (owner's choice) |
