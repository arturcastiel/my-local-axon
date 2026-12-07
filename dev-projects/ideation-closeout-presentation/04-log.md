# Implementation Log — Ideation Challenge 2026 close-out

## SESSION START — 2026-11-26T14:26:55+00:00
project:        ideation-closeout-presentation
phase:          1-skeleton
workflow-step:  build
branch:         (no git)

## Entries

## 2026-11-26T14:27:48+00:00 — skeleton v1
- Owner: skeleton for the close-out deck (Holger e-mail, 1 December, ~10 slides) based on the whiteboard.
- skeleton-v1.md: title + 10 slides following the whiteboard (overview · why · execution · library ×3 · case studies ×2 ·
  impact + reflection · next step), claim headlines, evidence and sources per slide, coverage table of the e-mail asks,
  6 open questions ("gas" case, TRL, effort, paper/LUPRA, who presents, format). Delivered
  C:\manipulation\ideation-closeout\skeleton-v1.md. Awaiting owner approval.

## 2026-11-26T14:30:45+00:00 — skeleton v2 (owner restructure)
- Owner: 1–2 overview (proposed / done); 3 project tasks motivated by the synthetic case; 4–6 library told through
  the workflows (represent · move and confine · combine and verify); 7–8 case studies; 9 impact, reflection, process;
  10 next step: development in science and software. Delivered C:\manipulation\ideation-closeout\skeleton-v2.md.

## 2026-11-26T14:32:14+00:00 — skeleton v3
- Owner: "remove the third library; the fieldbook is a guideline for use: two libraries plus a guide of workflows and use".
  Slides 2, 3, 4 updated (cpg2unstructured + fault-projections; cpg-fault-fieldbook = the guide). Delivered skeleton-v3.md.

## 2026-11-26T14:37:01+00:00 — skeleton v4 (owner reorder + TRL help)
- Owner: 4–6 library (why needed · development · all workflows = the at-a-glance image); 7–8 CO₂ injection and
  geothermal synthetic cases presented by Sławek; 9 impact + reflections; 10 next steps; "help us with the TRL".
- TRL proposal (EU scale) with evidence and gaps: libraries 4; fault position in data assimilation 3; idea overall 3;
  route to 5 = field-like model + user project. Slide 8 is a frame only (geothermal results are Sławek's; study notes
  list C2 as planned). Delivered skeleton-v4.md + at-a-glance.png + chooser.png to C:\manipulation\ideation-closeout\.

## 2026-11-26T14:39:12+00:00 — skeleton v5
- Owner: slide 10 science points: (1) faults with fractures / damage zone, (2) projecting fracture networks,
  (3) which data constrain the fault + well-test design, (4) real field case, (5) field development workflows,
  (6) publications; sub-bullets proposed for these and for software development, route to TRL 5, IC2027.
  Layout option: split 10a/10b. Delivered skeleton-v5.md.

## 2026-11-26T14:41:05+00:00 — skeleton v6 (outline form)
- Owner: the six points are the Next steps of slide 10; wants everything in one markdown with topics and
  sub-bullets. skeleton-v6.md: slides 0–10 as topic + message + bullets/sub-bullets; slide 10 = six next steps +
  software development, route to TRL 5, IC2027. Delivered.

## 2026-11-26T15:06:30+00:00 — deck v1 built (skeleton v6)
- Owner: "go and execute one version, but do not mention the manuscript". Built in the ideation engine (v16 copy):
  co-cover · 1 proposed · 2 done · 3 tasks (200 prior faults map; backup: challenge) · 4 why a library (backups w1, w3) ·
  5 how developed (backups nnc, nnc-detail) · 6 all workflows (10 panels from at-a-glance; backups at-a-glance+chooser,
  w6, w4, zone, wcx) · 7 CO₂ injection [Sławek; his case-101 prior/posterior strips; study-note numbers] · 8 geothermal
  [empty frame for Sławek] · 9 impact, TRL (4 / 3 / 3), reflections · 10 next steps (six + software, TRL 5, IC2027) ·
  closing. Three-sand / dip–throw results left out of the slides (manuscript-only numbers).
- check_closeout.py: 22 slides, 62 stages, 0 errors, 0 overflow, 0 external requests, 0 manuscript/paper mentions
  (incl. notes), no Norne, links OK. Output C:\manipulation\ideation-closeout\Ideation-Closeout-v1.html (3.33 MB).

## 2026-11-26T15:09:06+00:00 — v1 updated: slide 10 eight next steps
- Owner: add induced seismicity risks; also design of well tests. Slide 10 now 8 steps (4 × 2): faults with fractures ·
  fracture networks · which data · design of well tests · real field case · field development workflows · induced
  seismicity risks · publications. check_closeout (slide 10): 3 stages clean. skeleton-v7.md delivered.

## 2026-11-27T07:42:31+00:00 — deck v2 built (owner feedback on v1)
- Owner: 02 parameters ⇄ geometric object, input/output explicit; report → the guide everywhere ("the examples are
  there, you can use it and do everything"); 04 less text, images and animation; no Artur/Sławek/"slides" on slides;
  05 numbers removed (data-assimilation numbers come later); 06 good; 07 → the animated toolbox; new 2D staircase
  slide (line moves, staircase appears, then deformation) and new 3D fault slide (deform, slide, dip), both
  animation-led; 08/09 data-assimilation content pending; 10 nice; 11 split into slides with notes + a story.
- Built v2 (v1 frozen, sha verified): 17 main + 11 backups. New wf.js scenes DEF.costair (w1 stages 1/2/4 → w3 2/3/4,
  chart kept) and DEF.cofault3d (w5 with camera az 12/el 11 for the slides). Build guards: no person names except the
  authors line and the GitHub URL; no slide-number references. Next steps → co-next-sci (1–4), co-next-app (5–7),
  co-next-sw (software, TRL ladder 3→4→5, partners, 8 publications), co-ic2027 (4 changes, 1 keep).
- check_closeout: 28 slides, 88 stages, 0 errors, 0 overflow, 0 external requests, structure clean (order, names,
  slide refs, notes, links). Delivered Ideation-Closeout-v2.html (3.36 MB) + presenting-story-v2.md.
- Open: data-assimilation content (10, 11); authors line (Eduardo Barros); effort/timeline.

## 2026-11-27T08:24:55+00:00 — deck v3 (15 slides, clearer ending)
- Owner: after slide 9 show a complex case (show off); 13 onward convoluted and excessive, story unclear, four slides
  too many; remove slides elsewhere; 13–15 slides is fine.
- Built v3 (v1, v2 frozen; sha verified): 15 main + 15 backups.
  - 02 proposed + done merged (D1–D3 + experiments with status badges); the table is a backup below it.
  - New 09 co-cross: the computed crossing-faults network (clone of v16 wcx) + a fifth stage where the view turns
    (DEF.cocross, az 28 ∓ 32°, stops on drag; checked in frame at both extremes); graben, T-junction, relay as backups.
  - Ending: 12 impact (unchanged) → 13 IC2027 (what slowed us down → what we would change; keep) → 14 one next-steps
    slide (geology 1–2 · data 3–4 · decisions 5–7 · software band TRL 3 → 4 → 5 · 8 publications); detailed route to
    TRL 5 as a backup; co-next-sci / co-next-app removed (detail in the notes).
- check_closeout: 30 slides, 97 stages, 0 errors, 0 overflow, 0 external requests, structure clean. Delivered
  Ideation-Closeout-v3.html (3.37 MB) + presenting-story-v3.md.

## 2026-11-27T09:00:05+00:00 — deck v4 (deliverables by name; 03 → 04 on the synthetic case)
- Owner: 02 call them deliverables (what we promised), not D1; 03 tile (1) library image unrelated to the synthetic case;
  03 and 04 better connected and hooked; explain better what the point is.
- Built v4 (v1–v3 frozen; sha verified). New make_synth.py: adapt_grid (the forward-model call of
  fault-morph/create_morphed_grid.py) on CO2TESTMODEL.EGRID for prior member 0 and four more (63, 13, 16, 167) →
  closeout_img/synth.json (fixed vs adapted grid lines and fault faces in a 16 × 20-cell window; library summary:
  member 0 staircase ≤ 9.2 m, mean 4.3 m → 0.3 m, no folds).
  - 02: "The deliverables we promised · where we are": Deliverable 1/2/3 + planned experiments, status on top; table
    backup by name.
  - 03: "Where is the fault?" → 200 candidates → one zoomed: fixed grid staircase → the pillars move onto the line (CSS
    d-path morph of the computed grids) → four task tiles (tile 1 = the synthetic grid fitted).
  - 04: "Every member needs its own grid, at every iteration: hence a library" — four prior members' fitted grids in the
    same window, then the iteration loop, what fails, the guarantees.
- check_closeout: 30 slides, 100 stages, 0 errors, 0 overflow, structure clean. Delivered Ideation-Closeout-v4.html
  (3.47 MB) + presenting-story-v4.md.

## 2026-11-27T14:19:01+00:00 — deck v5 (data-assimilation part filled)
- Owner: resume; the study's review material is in C:\manipulation\ideation-presentation\slides (review deck + figures,
  CO₂ and geothermal study notes). Pending since v2: the data-assimilation slides 10–11.
- Built v5 (v1–v4 frozen; sha verified). New make_da.py stages the review figures (cropped, downsized; parametrization
  sketches and the doublet view taken from the review deck) into closeout_img/da/ and writes da.json with every number
  and its source (geothermal notes Exp 2a–2e and two faults; CO₂ deck "12 data assimilation cases").
  - 10 co-da-test (3 stages): why it matters (six Dutch geothermal projects with wells near faults) → two synthetic
    models with a known truth (CO₂ storage; geothermal doublet) → updated / observed / how (ES-MDA in ERT).
  - 11 co-da-found (5 stages): one fault, four wells (distance 75 %, strike 64 %, multiplier 49 % of the prior spread
    removed; throw 8, length 3, dip 1) → two faults (62 / 66 %) → multiplier and throw compete (throw 8 → 51 % with the
    multiplier fixed; 81.2 → 126.5 m vs 136.0 m) → CO₂ plume, geology known: fault found → geology uncertain: it moves
    away (centre error grew in 6 of 6); "a narrower ensemble is not evidence that the fault was found".
  - Backups: co-co2-ex kept under 10; under 11 co-da-welltest (buildup vs distance, WELL1 fit), co-da-co2cases (12-case
    error table), co-da-geotable (spread removed per experiment). Old frames co-co2 / co-geo removed.
- Still 15 main slides (owner's limit); act 3 ≈ 3 min. Parametrization sketches dropped from 11 (illegible at size).
- check_closeout: 33 slides, 109 stages, 0 errors, 0 overflow, 0 external requests, structure clean. Delivered
  Ideation-Closeout-v5.html (5.48 MB) + presenting-story-v5.md.
- [to confirm] all data-assimilation numbers and wording on 10–11 and backups: drafted from Sławek's material — he confirms.
- Open: who presents 10–11; authors line (Eduardo Barros); effort/timeline.

## 2026-11-27T15:45:24+00:00 — feedback on v5 (Sławek, endorsed by owner) → skeleton v8
- Too technical, overloaded (cannot listen and read at once); no motivation slide; slides repeat the same message;
  early slides suggest the project is not done; "report" still in the deliverables; we identify faults, we do not move
  them; "open library" unclear; Sławek's slides merged under one title (each had its own message); TRL numbers (used at
  TNO?); the IC2027 "slowed us down" slide confusing and wrong (data was available in a directory; "one code version
  for everyone" unclear; a go/no-go meeting for re-scoping did take place). Owner: keep our constraints.
- Deviation logged: the "what slowed us down" / "what was critical" items (late data and compute access, late
  integration, scope growth) were never sourced from the team; they must not be reused. Slide 13 content only from the
  team.
- Delivered skeleton-v8.md (15 slides, one message each; Sławek's five slides restored as his own; no TRL; "identify").
  Awaiting owner approval and the slide-13 content before building v6.

## 2026-11-27T16:23:35+00:00 — deck v6 (skeleton v8, owner approved; deliverable 3 = "A guide with worked examples")
- Built v6 (v1–v5 frozen). New layer closeout_v6.py (exec'd after closeout_slides.py) replaces the main line:
  01 cover "identifying faults from well data" · 02 why (wells near faults; position uncertain) · 03 the question
  (candidates → simulate → compare → keep) · 04 delivered (3 × ✓, no report) · 05 the software puts every candidate into
  the grid · 06 dipping and crossing faults (workflow labels hidden) · 07–11 Sławek's five review slides, each with his
  own title, bullets and figures · 12 where it matters and who can use it (no TRL) · 13 looking back / IC2027 = empty
  frame for the team · 14 next: real field, fractures, well-test design · 15 "Well data can locate the fault, when the
  geology is known."
- Removed from the main line: tasks, why-a-library, how-we-built, toolbox, staircase, 3D fault, DA summaries, TRL block,
  TRL ladder, "slowed us down". Backups kept: deliverables (rewritten), staircase, Flow check, glance, 3D fault, graben,
  T-junction, relay, CO₂ example, 12 CO₂ cases, geothermal table.
- New build guards: no "TRL", "report", "open librar", "move the fault", "data can move" on any slide; the person-name
  guard now ignores embedded image data (a base64 false positive).
- check_closeout: 26 slides, 56 stages, 0 errors, 0 overflow, 0 external requests, structure clean. Delivered
  Ideation-Closeout-v6.html (6.38 MB) + presenting-story-v6.md.
- Open: slide 13 content from the team; DA numbers in the notes [confirm]; authors line.

## 2026-11-27T18:50:19+00:00 — owner on v6: Sławek's slides look poor; keep ours, take his ideas → skeleton v9
- Plan only (no build): 15 slides in four acts; Act 3 = his five findings, one slide each, in our design (v5 bars,
  section pair, geology strip; his buildup-vs-distance data redrawn from review_figures/data/buildup_distance.json).
- To decide: TRL (Holger asks for "route to the next TRL"; Sławek asked to drop numbers); who presents Act 3 and
  Sławek's review of 07–11; slide 13 content.

## 2026-11-27T19:16:42+00:00 — deck v7 (skeleton v9 approved; owner presents all; TRL in, Holger asks)
- Built v7 (v1–v6 frozen). Layer closeout_v7.py after closeout_v6.py. Act 3 in our design, one finding per slide:
  07 two models with a known fault · 08 position and sealing found (bars + histograms, our axis names) · 09 sealing and
  throw compete (sections + 126.5 m vs 136.0 m) · 10 uncertain geology hides the fault (6 of 6) · 11 a longer well test
  sees further (new SVG chart from buildup_distance.json: signal 0.02 / 0.05 / 0.10 bar vs 0.005 bar noise).
  03 step 3 redrawn from well1_fit.json. Cover: position · dip · throw panel. Sławek's review slides → backups under 07–11.
- make_da.py crops the study's plot titles and axis names (DIST0, MULTFLT, "Posterior mean SGAS…", "WELL1: section…");
  the deck writes plain captions.
- 12: maturity row (TRL software 4 · finding the fault 3); 14: band "Route to TRL 5". TRL guard removed.
- check_closeout: 31 slides, 68 stages, 0 errors, 0 overflow, 0 external requests. Delivered Ideation-Closeout-v7.html
  (7.14 MB) + presenting-story-v7.md.
- Open: slide 13 (team's words); Sławek sees 07–11 and confirms numbers; authors line.

## 2026-11-29T20:15:39+00:00 — owner rejects v6 and v7 ("horrible"); v5 is the base
- Owner: go back to the version before the co-presenter's comments (v5), build on top of it; take from his comments only
  what is useful. v6/v7 stay frozen, not to be developed further.
- v5 source verified: rebuilds byte-identical to the delivered v5 (sha f3570928a9c2). Copied to ideation-closeout-v8/
  (output Ideation-Closeout-v8.html). Triage of the comments sent to the owner; nothing applied yet.

## 2026-11-29T20:28:10+00:00 — deck v8 = v5 + five owner-chosen points from the co-presenter's comments
- Owner ticked: (1) IC2027 + 'what was critical' without the unsourced points; (2) 'A guide with worked examples' instead
  of 'report'; (3) deliverables shown as done (on synthetic cases); (4) cover and closing line: "The data can identify
  where the fault is."; (6) a motivation slide up front. Not taken: 'open libraries' wording. Slide 13/14 frame empty (owner).
- Changes on v5 source only (closeout_slides.py, build.py ORDER + a "report" guard, check_closeout.py, closeout.css):
  new 02 co-why (six Dutch projects, three short lines), removed from slide 10's first stage; slide 10 title "Can the
  data identify the fault?"; 02/backup deliverables all green; 'GUIDE · WORKED EXAMPLES'; slide 12 'what was critical'
  keeps set-up issues + synthetic only; slide 13 → "Looking back, and our advice for the Ideation Challenge 2027": three
  empty frames. Notes updated (cover, why, proposed, da-test, cross hand-over, ic2027, closing).
- 16 main slides (v5's 15 + motivation), one above the owner's 15 — flagged to the owner.
- check_closeout: 34 slides, 107 stages, 0 errors, 0 overflow, 0 external requests, structure clean. Delivered
  Ideation-Closeout-v8.html (5.48 MB) + presenting-story-v8.md. v1–v7 frozen (sha verified).

## 2026-11-29T23:42:55+00:00 — LOOP START (owner: ten more versions, non-stop, evaluate each; charter phases/2-build/loop-charter.md)
- Watch: schedule #1 every 30 min re-starts the loop if it stalls. Tools: content/closeout-loop/ (evaluate.py,
  new_version.py, finish.sh, story.py + story-src.md keyed by slide id). Skills loaded: technical-writing, debloat.
- Baseline v8 evaluated: 16 main slides (> 15), ≈ 19.2 min labelled / 17.6 min estimated (> 15), 1 two-line footer.
- v9: 'why a library' → backup under the tasks; tasks notes carry its point and hand over to "how we built it"; findings
  footer shortened; cover hand-over; IC2027 timed. Gate pass (34 slides, 107 stages). 15 main slides; est 16.8 min.

## 2026-11-29T23:51:20+00:00 — loop v10
- speaker notes tightened in six slides (every fact kept: proposed, tasks, data test, findings, next, crossing); every main slide's ≈ label recalibrated to speaking time + 5 s per click; story act timings.
- Notes 12.4 → 11.2 min read aloud; labels 19.2 → 15.8 min; estimate 16.8 → 15.6 min (target 15 ± 1). Skill: debloat (scope: speaker notes).
- Gate pass (34 slides, 107 stages); main 15, ≈ 15.8 min labelled / 15.6 min estimated, small-text words 175. Delivered Ideation-Closeout-v10.html + presenting-story-v10.md.

## 2026-11-30T07:21:48+00:00 — loop v11
- readability: every label on the main slides at 13 px or more (deliverable tags, status badges, toolbox keywords, grid-file ledger, chart ticks, TRL scale, workflow tags).
- Small-text words on main slides 175 → 0 (evaluate.py); layout unchanged, no overflow. Visual check: toolbox and staircase slides.
- Gate pass (34 slides, 107 stages); main 15, ≈ 15.8 min labelled / 15.6 min estimated, small-text words 0. Delivered Ideation-Closeout-v11.html + presenting-story-v11.md.

## 2026-11-30T07:28:17+00:00 — loop v12
- backups answer-ready: speaker notes for the deliverables detail, the guide overview, the CO₂ example and the route to TRL 5 (facts from the slides only); story gains 'questions to expect, and where the answer is'.
- Backup notes 7/9/19/25 → 105/47/130/46 words; main-slide timing unchanged.
- Gate pass (34 slides, 107 stages); main 15, ≈ 15.8 min labelled / 15.6 min estimated, small-text words 0. Delivered Ideation-Closeout-v12.html + presenting-story-v12.md.

## 2026-11-30T07:40:21+00:00 — loop v13
- independent review (rubber-duck) applied: findings title no longer overclaims ('uncertain geology hides it'); confirmation flags on every data-assimilation note; benchmark and route-A dip caveats; toolbox caption scoped to workflows 3–7 and 9; two hand-overs fixed; ES-MDA/ERT glossed; venue check at four resolutions; PDF fallback.
- Reviewer: 11 findings, 9 applied (notes or single words), 1 false alarm (export truncation), 1 kept by choice ('identified' is the study's word). LUPRA left unexpanded (not guessed). Viewports 1920×1080 / 1366×768 / 1280×800 / 1024×768: no overflow, no errors. PDF: Ideation-Closeout-v13.pdf, 34 pages. evaluate.py now skips [bracketed] cues in the timing.
- Gate pass (34 slides, 107 stages); main 15, ≈ 15.8 min labelled / 16.0 min estimated, small-text words 0. Delivered Ideation-Closeout-v13.html + presenting-story-v13.md.

## 2026-11-30T07:49:01+00:00 — loop v14
- projector contrast: every main-slide text at WCAG AA (TRL 3 badge 3.36 → 4.83, toolbox 'confines' 4.21 → 5.12); timing labels recalibrated; every main-slide note opens with its pacing mark ('starts at mm:ss'); story gains a pacing table and act timings computed from the notes; PDF fallback.
- Contrast failures 3 → 0. Labels total 16:00; estimate 15.9 min. evaluate.py skips the timing cue at the start of each note.
- Gate pass (34 slides, 107 stages); main 15, ≈ 16.0 min labelled / 15.9 min estimated, small-text words 0. Delivered Ideation-Closeout-v14.html + presenting-story-v14.md.

## 2026-11-30T07:58:32+00:00 — loop v15
- committee-view review (12 likely questions) answered from the deck's own facts: [If asked …] cues on impact, promise, partners and reproducibility; bar meaning and multiplier/throw explained; operator comparison (moved grid lower centre error in 4 of 6 CO₂ pairs) and invalid-geometry behaviour in backups; strike, 'fixed grid' and the grid-file strip glossed; timing held at 16:00.
- Reviewer: 4 questions already answered, 6 weak → answered in notes or backups, 2 not answerable from the deck (what changed after the late set-up issues; IC2027 advice) — left for the team. [Bracketed] cues are not counted as speech. PDF fallback v15.
- Gate pass (34 slides, 107 stages); main 15, ≈ 16.0 min labelled / 15.9 min estimated, small-text words 0. Delivered Ideation-Closeout-v15.html + presenting-story-v15.md.

## 2026-11-30T08:05:39+00:00 — loop v16
- speaker view added (key S, speaker.js inline, offline): notes with cues dimmed and hand-over in bold, step count, next slide, talk timer and ahead/behind against the pacing marks; arrow keys in that window drive the deck — the deck had no speaker view since v1 although every story promised one.
- Found by evaluation: no notes plugin in the build, S did nothing. Tested headless: opens on S, follows slide, step and backups, arrows drive the deck, no errors, no external requests. Story explains the two-screen set-up. PDF fallback v16.
- Gate pass (34 slides, 107 stages); main 15, ≈ 16.0 min labelled / 15.9 min estimated, small-text words 0. Delivered Ideation-Closeout-v16.html + presenting-story-v16.md.

## 2026-11-30T08:20:27+00:00 — loop v17
- regression review applied: clicker-safe navigation (Space, N, Page Down step along the 15 main slides, never into backups; ↓ opens them); speaker view uses directional keys, fixes ahead/behind on arrival at each slide, ignores keys on its button; crossing-faults notes match the stages; closing quote closed.
- Reviewer: pacing chain, story vs deck, brackets and slide constraints clean; 5 findings, all applied. Found while fixing: in v1–v16 a clicker (Page Down) walked down into the backups. Tested: Page Down walk = 15 main slides, 0 backups; pace fixed on arrival; no errors. PDF fallback v17.
- Gate pass (34 slides, 107 stages); main 15, ≈ 16.0 min labelled / 15.9 min estimated, small-text words 0. Delivered Ideation-Closeout-v17.html + presenting-story-v17.md.

## 2026-11-30T08:31:01+00:00 — loop v18
- hand-off: printable notes handout (one A4 page per main slide + questions to expect); summary changes-v8-to-v18.md; README of the speaker view, clicker keys and loop tools; final acceptance on the delivered file.
- Acceptance: Page Down walk 15 main slides / 0 backups; speaker view opens, pace fixed on arrival; contrast failures 0; text under 13 px 0; overflow 0 at 1920×1080, 1366×768, 1280×800, 1024×768; no errors; no external requests. LOOP COMPLETE: ten versions v9–v18 delivered and evaluated.
- Gate pass (34 slides, 107 stages); main 15, ≈ 16.0 min labelled / 15.9 min estimated, small-text words 0. Delivered Ideation-Closeout-v18.html + presenting-story-v18.md.

## 2026-11-30T08:32:34+00:00 — LOOP COMPLETE (v9 → v18, ten versions, each gated and evaluated)
- Watch (schedule #1) stopped. Recommended deck: Ideation-Closeout-v18.html (+ .pdf fallback, -notes.pdf handout,
  presenting-story-v18.md). Summary for the owner: changes-v8-to-v18.md. v1–v8 frozen (sha verified).
- Defects found by evaluation and fixed: no speaker view since v1 (S did nothing); clicker / Space / Page Down walked into
  the backups; data-assimilation title overclaimed; confirmation flags missing; several notes out of step with slides.
- Open for the owner: slide 13 (team's words); Sławek's confirmation (incl. 200 candidates vs 100 members); what changed
  after the late set-up issues; authors line; LUPRA expansion.

## 2026-12-01T07:44:26+00:00 — loop v19
- Eduardo's review applied: SMO Geo-Energy Ideation Challenge 2026 name; three authors; strike on cover (columns aligned); slide 2 fields full width; slide 3 new title, step 0 = the ensemble loop (from v7), DA wording, no deliverable highlighted; slide 4 ensemble, three tasks (guide tile removed); toolbox wider and aligned; slides 8-9 recomputed with vertical grid sides (tilt confined to the fault zone); slide 11 CO2 first, case labels, parametrization sketches, wider histograms; slide 12 TRL 3 for libraries and DA alike + EU TRL table, no outside user; slide 13 Eduardo's reflection; slide 14 TRL band labelled, 8 Software (open source?), 9 Publications; open-source wording removed.
- v19: Eduardo Barros review (16 points) applied on v18; gate pass 34 slides 109 stages, 0 overflow, 0 errors, 16:00; probes clean
- Gate pass (34 slides, 109 stages); main 15, ≈ 16.0 min labelled / 16.1 min estimated, small-text words 0. Delivered Ideation-Closeout-v19.html + presenting-story-v19.md.

## 2026-12-01T10:16:27+00:00 — loop v20
- Sławek's review applied on v19: slide 3 step 1 = prior mean SGAS + ensemble faults (counterpart of step 4); slide 5 states what OPM Flow verified (same cell connections, transmissibility), ECLIPSE removed; slide 10 title without 'each with a known fault'; slide 11 boxes under their figures, new title and stage messages (geology competes with geometry; distance and multiplier consistently easier; multiplier competes with throw), map views with wells and faults replace the parametrization sketches, bars reordered; slide 14 headings and items as full sentences (How to handle multiple faults · Which data identify which fault characteristics · Future research), software and publications as sentences.
- v20: Sławek Szklarz review applied on v19; gate pass 34 slides 109 stages, 0 overflow, 0 errors, 16:00; probes clean
- Gate pass (34 slides, 109 stages); main 15, ≈ 16.0 min labelled / 16.2 min estimated, small-text words 0. Delivered Ideation-Closeout-v20.html + presenting-story-v20.md.

## 2026-12-04T11:27:06+00:00 — booted
- Owner booted the project. State: v20 delivered (Sławek's review applied; gate pass 34 slides, 109 stages). Awaiting the owner.

## 2026-12-04T11:31:14+00:00 — GDN Publication project 2027 form
- Owner: help answer the GDN Publication 2027 form (paper on the FaultGeometry work). Drafted all answers from manuscript v4
  (complete draft, one internal referee round answered), close-out v20 and the repositories: gdn-publication-2027-answers.md
  (C:\manipulation\ideation-closeout\ and phases/2-build/). Flags: status 75% not 25%; Q7 is the project, not the co-authors;
  repositories private (fault-projections has no licence file); journal IF/quartile to fill (OpenAlex: h 103, 2-yr citedness 2.9).
