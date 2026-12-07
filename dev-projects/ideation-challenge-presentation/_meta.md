# Project: Ideation Challenge presentation — Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications
slug:            ideation-challenge-presentation
schema-version:  v4
status:          active
legacy:          false
phase:           1-skeleton
workflow-step:   build
branch:          (no git — codebase is not a repository)
codebase:        /home/arturcastiel/projects/tno-presentations
workflow:        _workflow.yml
parent:          (none)
related:         [tno-sci-presentations (engine/themes/skills), fault-z-slide (libraries/workflows), fault-smo-mesh-adaptation, cpg-to-unstructure]
sub-projects:    []
created:         2026-11-16
updated:         2026-11-24

## Working Context
- Goal: an interactive, animated Reveal.js deck that presents the results of the TNO Ideation
  Challenge 2026 project "Updating fault position in data assimilation": what was proposed
  (D1 fault parameterization, D2 DA workflow, D3 report; experiments E1–E8), what is delivered,
  told as project results demonstrated live: individual functions first, composed cpg-fault-fieldbook workflows,
  then delivery/evidence and the data-assimilation handoff, retaining the animations.
- Title (owner, 2026-11-16): "Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications".
- Part 1 = Artur: the libraries (cpg2unstructured, fault-projections, cpg-fault-fieldbook) and the 9 workflows.
- Part 2 = Sławomir Szklarz ("Sławek"): data assimilation — RESERVED slot at the end, left for him to fill.
- Base: C:\manipulation\delivered\PH-Flash-v25.html (single self-contained Reveal 1280×720 deck, TNO palette,
  Geologica + Plex, KaTeX, fragment-driven data-animation scenes, motion toggle M). v11–v25 have NO source on
  disk — engine/CSS must be extracted from the HTML; the new deck gets its own authoring source.
- Sources: /mnt/c/manipulation/ideation (README, study/05-problems-index.md, diagrams fig01–06, paper-v2/main_v4.tex),
  /mnt/c/projects/library-development/cpg-fault-fieldbook/docs/workflows (index + 9 pages + nnc-benchmark),
  docs/assets/workflows (chooser, concepts, at-a-glance, flow-1..9, ill-*), tools/figures/workflows.py.
- Phase 1-skeleton: v1 rejected; skeleton-v2 (18 slides, one animated slide per workflow) accepted in principle.
- Build (2026-11-16): source in tno-presentations/content/ideation-challenge-v1/ (export_cases.py, wf.js, deck.css, build.py,
  check_deck.py, part2/). Output C:\manipulation\ideation-presentation\Ideation-Challenge-v1.html (18 slides, morphs between
  library-computed grids). Owner: promising; next = organise the slides better.
- Version 2 (owner, 2026-11-16 13:44): from now on all work is v2. v1 (= approved v1.3, 25 slides) is frozen:
  source ideation-challenge-v1/, output Ideation-Challenge-v1.html. Current: source tno-presentations/content/
  ideation-challenge-v2/, output C:\manipulation\ideation-presentation\Ideation-Challenge-v2.html. Never edit v1.
- Version 3 (owner, 2026-11-16): open with what the proposal promised; say "fixed grid" / "moving grid" everywhere;
  slide 7 = the nine workflows as 3D morph cards. Current: source tno-presentations/content/ideation-challenge-v3/,
  output C:\manipulation\ideation-presentation\Ideation-Challenge-v3.html (30 slides, incl. four composed networks 3→6→4: graben, T-junction, relay ramp, crossing). v1 and v2 frozen.
- Version 4 (owner, 2026-11-19): current source tno-presentations/content/ideation-challenge-v4/,
  output C:\manipulation\ideation-presentation\Ideation-Challenge-v4.html (31 slides).
  Functions first: mesh unchanged (trace, surface, zone selection), geometry changes (fit pillars, dip, throw),
  then combinations, field integration and validation. Zone selection is separate from the original zone/dip comparison.
  Original animation definitions and computed data retained; v1–v3 untouched. Part 2 keeps its divider and three reserved DA frames.
  Chromium: 132 stages, zero errors/overflow/external requests/structure or mesh-invariant failures.
  All stages visually reviewed on contact sheets; selected frames at full size. Closing author/decoration overlap corrected
  and rechecked separately. Awaiting owner review; formal project phase unchanged.
- Version 5 (owner, 2026-11-19): current source tno-presentations/content/ideation-challenge-v5/,
  output C:\manipulation\ideation-presentation\Ideation-Challenge-v5.html (32 slides, 2.25 MB).
  Owner chose a mixture of project results and live demonstrations. New spine: project question → keep the mesh →
  change geometry → combine controls → delivery/evidence → conceptual DA handoff → reserved Part 2.
  File-format detail moves after demonstrations; nine-workflow atlas becomes a delivery recap.
  Added presenter notes, sharper transitions and a substantive closing. DA performance is not claimed.
  All drawing/animation definitions, cases.json and exporter identical to v4; v1–v4 frozen.
  Chromium: 135 stages, zero errors/overflow/external requests/structure or mesh-invariant failures.
  Navigation, stage restoration, reduced/live motion and orbit/reset also pass. All stages visually reviewed via
  12 contact sheets, selected frames at full size; final caption recheck passes. No independent reviewer or
  PowerPoint check. Awaiting owner review; formal project phase unchanged.
- Version 6 planning (owner, 2026-11-19): **skeleton-only review completed**.
  Three alternatives and refined D saved under phases/1-skeleton/skeleton-v6-*.md.
  Actual AXON HR council (new-axon checkout): four catalog seats, two sealed rounds,
  eight persisted ballots. All four final seats chose D and scored it 10/10 on the
  pre-locked skeleton-readiness rubric; not a rehearsal, visual QA or scientific certification.
  New opening: proposal → three-sentence executive summary → delivered map → simulator contract.
  Then unchanged-mesh functions → geometry controls → combinations → separate file/Norne/OPM
  evidence → delivery audit → reserved DA. Explicit COORD/ZCORN/FAULTS/MULTFLT/include semantics;
  ECLIPSE execution remains untested. 31 planned main frames, preserving all v5 animations
  across main/appendix; three DA frames empty. Standard/short routes and fail-closed owners/gates.
  Review: phases/1-skeleton/skeleton-v6-hr-review.md. Full checked audit:
  my-axon/hr-team/councils/2026-11-19T135038Z-evaluate-63b597e5/.
  V5 remained current during review; subsequent owner approval and v6 execution are recorded below.
- Version 6 (owner approved "execute now", 2026-11-19): **preserved v6 baseline**.
  Source: tno-presentations/content/ideation-challenge-v6/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v6.html (2.27 MB).
  Approved candidate D implemented: 31 main frames + 6 appendix frames, 163 stages.
  Proposal, exact three-sentence summary, promise/artifact/status map and simulator contract lead.
  Then unchanged-mesh capabilities, geometry controls, combinations, distinct file/Norne/OPM evidence,
  source-grounded deck wiring, delivery audit, conceptual DA handoff and three empty Part 2 frames.
  Advanced animations remain in a navigable appendix. All original scientific animation definitions,
  computed endpoints and exporter preserved; v5 HTML/source fingerprints unchanged.
  Build/syntax pass; Chromium all-stage checks and six interaction groups pass after a scoped fit-slide
  spacing repair (all eight fit stages rechecked). No remaining errors, overflow, structure,
  external-request or mesh-invariant failures. All stages visually reviewed via 14 contact sheets
  and selected full-size frames. Evidence: work/ideation-challenge-v6-review/validation.json.
  Review by primary assistant, not a second reviewer. HR scores apply to the skeleton only.
  No new simulations or ECLIPSE run; PowerPoint/other browsers and actual rehearsal remain unverified.
  Awaiting owner review; formal project phase unchanged.
- Version 7 (owner feedback, 2026-11-19): **preserved v7 baseline**.
  Source: tno-presentations/content/ideation-challenge-v7/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v7.html.
  28 main frames + 6 appendix frames. Removed v6 slides 22 (Norne) and 24 (deck wiring), not relocated.
  Five-slide opening: title → Ideation Challenge/motivation → proposed mesh parametrization →
  explicitly titled Summary → animated grid definitions. Consolidated the previous opening map/contract.
  Story: uncertain fault → line is not a model update → represent/build/check → which fault fits the data?
  Visibly conceptual hypothesis sketch, motivated section transitions and closing callback added.
  Files lead directly to Flow and audit; no remaining Norne claims in slides. DA remains reserved.
  V6 fingerprints/scientific data/exporter preserved. Detailed change rationale: ADR-010.
  34 slides / 149 stages; build and JS/Python syntax pass. Full Chromium run: zero errors, overflow,
  external requests, structure/link or mesh-invariant failures. Six interaction groups pass.
  All stages visually reviewed via 13 sheets; opening/summary at full size. Evidence:
  work/ideation-challenge-v7-review/validation.json. Output 2,220,996 bytes.
  Primary-assistant review only; prior HR scores do not apply to this revision. No new simulations,
  ECLIPSE execution, PowerPoint/other-browser or rehearsal verification. Awaiting owner review;
  formal project phase unchanged.
- Version 8 (owner feedback, 2026-11-19): **preserved v8 baseline**.
  Source: tno-presentations/content/ideation-challenge-v8/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v8.html (2,231,297 bytes).
  31 main frames + six appendix frames. V7's Challenge-led opening and explicit Summary retained.
  Slide 5 explains a corner-point grid: straight pillars, eight corner depths, COORD and ZCORN.
  Slides 6–8 explain FAULTS/MULTFLT, logical connections/NNCs, and simulator prerequisites/solution concept.
  Fault naming is not sealing; Flow-generated benchmark connections are distinguished from explicit NNC input.
  Slides 13–16 distinguish target-based fitting from angle-based tilting, explain physical throw, then introduce
  zone selection as a confinement tool before combinations. Selection itself never moves the mesh.
  Original scientific animation prefix, computed data, benchmark snapshot and exporter byte-identical.
  All v7 source/output fingerprints preserved; Norne/deck wiring remain removed; DA slots remain reserved.
  37 slides / 163 stages; build and JS/Python syntax pass. Full Chromium checks: zero errors, overflow,
  external requests, structure/link or mesh-invariant failures. Seven interaction groups pass, including
  twelve stage-restoration cases, new model-basics navigation and drawn NNC counts.
  All stages visually reviewed via 14 contact sheets; ten concept/control stages inspected at full size.
  Evidence: work/ideation-challenge-v8-review/validation.json. Detailed rationale: ADR-011.
  Primary-assistant review only; prior HR scores do not apply. No new simulation or ECLIPSE run.
  PowerPoint/other browsers, projector/rehearsal and provisional timing remain unverified.
  Awaiting owner review; formal phase/workflow gates unchanged.
- Version 9 (owner clarification, 2026-11-19): **current built presentation**.
  Source: tno-presentations/content/ideation-challenge-v9/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v9.html (2,232,419 bytes).
  Slide 26 is explicitly our Part 1 modelling workflow: apply fault → export model → simulate → check.
  Removed the DA update box/return loop. Observation-driven parameter updating alone belongs to the
  separate reserved DA contribution; slide 27's subtitle now states this boundary.
  37 slides / 164 total stages. All six changed stages pass Chromium checks and full-size visual review;
  eight interaction groups pass, including thirteen restoration cases and the workflow/DA transition.
  Other 35 slide sources, scientific JS/data/exporter and original CSS verified unchanged; CSS additions
  scoped to slide 26. All v8 source/output fingerprints preserved. Complete v8 QA is the inherited baseline,
  not a claimed all-stage v9 rerun. Evidence: work/ideation-challenge-v9-review/validation.json; ADR-012.
  No new simulator run, automated-pipeline claim or DA results. Three DA slots remain empty.
  Prior browser/PowerPoint/rehearsal/ECLIPSE and HR-score limitations remain; phase/gates unchanged.
- Version 10 skeleton (owner, 2026-11-24): **skeleton-only, awaiting approval** — phases/1-skeleton/skeleton-v10.md +
  story-v10.md. Story spine Apply → Export → Simulate → Check; three parameters Position · Dip · Throw; clean-slide
  rules (no Next:/code/ledgers/caveats on slides). 28 main + 8 appendix, 18:50 planned. v9 stays current; no v10 build.
- Version 10.1 storyboard (owner, 2026-11-24): **current planning reference, awaiting approval** —
  phases/1-skeleton/storyboard-v10.1.html. 13 independent-review findings adopted; thesis "Data can only move a fault
  that the model lets move"; Part 1 answers the question on slide 24 before the handoff. 29 main + 7 appendix, 19:15.
- Version 10.2 storyboard (owner, 2026-11-24): **current planning reference, awaiting approval** —
  phases/1-skeleton/storyboard-v10.2.html; ADR-013. Two halves by topic (no paper, no person labels); toolbox map
  (rebuilt v9 S35, Confine its own column); fault-words slide; mixes in main; 2.5D staircase + deformation. 22:20.
- Version 10 (owner "implement it now", 2026-11-24): frozen; superseded by v11. Source tno-presentations/content/
  ideation-challenge-v10/; output C:\manipulation\ideation-presentation\Ideation-Challenge-v10.html. Storyboard v10.2 /
  ADR-013: 34 main + 5 vertical backups; checks 109 stages clean, 8/8 interaction groups. v9 frozen. Awaiting review.
- Version 11 (owner feedback on v10, 2026-11-24): frozen; superseded by v12. Source …/ideation-challenge-v11/;
  output Ideation-Challenge-v11.html. Words redrawn (no clipping, trace defined), throw→connections→NNC, proposal+steps
  merged, "fault line" wording, benchmark why/what-compared. 33 main + 5 backups; 108 stages clean; 9/9. v10 frozen.
- Version 12 (owner, 2026-11-24): frozen; superseded by v13. Simulator slide removed; new inputs slide (line,
  polyline, plane by points → workflows 1,3 · 2,3,5,9 · faces → 4,6,7,8). 33 main + 5 backups; 110 stages clean; 10/10.
- Version 13 (owner, 2026-11-24): frozen; superseded by v14. Slide 4 loops the grid into the computed graben,
  T-junction and crossing faults; INPUT labels on every workflow slide from 11 on. 111 stages clean; 10/10.
- Version 14 (owner, 2026-11-24): frozen; superseded by v15. Toolbox recap removed; slide 9 cards link to their
  slides; calls backup under slide 9. 32 main + 5 backups; 110 stages clean; 10/10.
- Version 15 (owner, 2026-11-24): frozen; superseded by v16. Slide 7 = the pitch's chain (parameters → object →
  operator → deck → simulate·check) linked to slides 8/9/25/26 + parameters folded; paraphrase not yet checked.
- Version 16 (owner, 2026-11-24): **current built presentation**. Tilt slide as a true-scale section with what a fold
  is (naive 30° edit: 16 folded columns → dip_grid: 0); direct titles on 25/26 (we compute the connections, Flow
  builds exactly those); answer slide removed (open items in notes). 31 main + 5 backups; 108 stages clean; 11/11.
