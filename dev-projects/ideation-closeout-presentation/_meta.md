# Project: Ideation Challenge 2026 close-out — FaultGeometry
slug:            ideation-closeout-presentation
schema-version:  v4
status:          active
legacy:          false
phase:           2-build
workflow-step:   build
branch:          (no git — codebase is not a repository)
codebase:        /home/arturcastiel/projects/tno-presentations
parent:          (none)
related:         [ideation-challenge-presentation (results deck v16, engine, animations), fault-z-slide (libraries)]
sub-projects:    []
created:         2026-11-26
updated:         2026-11-27

## Working Context
- Wording: we IDENTIFY faults (never 'move'); deliverables all delivered; no report; no 'open library'; TRL kept (Holger asks).
- Goal: ~10-slide close-out deck for the Ideation Challenge 2026 committee meeting, 1 December 2026, on site
  (Holger's e-mail "Close-out Meeting Ideation Challenge 2026 projects GEDAS & FaultGeometry"). Our project:
  FaultGeometry (Artur Castiel Reis de Souza, Sławomir Szklarz). GEDAS (Camille) presents separately.
- The committee asks: critical look at project execution and way of working, realized impact, whether results are
  promising enough for a follow-up (internal/external partners), potential impact, user groups, technical maturity,
  route to the next TRL, positive and critical reflections, recommendations for IC2027.
- Structure: the owner's whiteboard (1 overview: proposed / done; 2 why; 3 execution: library development → outcome →
  data assimilation, and synthetic case studies CO₂ / gas; 4–6 library; 7–8 case studies; 9 potential impact +
  reflection; 10 next step: science, software; possible next steps: faults with fractures (damage zone), projecting
  fracture networks).
- Sources: /mnt/c/manipulation/ideation (study/, paper-v2/main_v4.pdf), /mnt/c/manipulation/ideation-presentation/slides (DA review), Ideation-Challenge-v16.html, fault-z-slide log
  (NNC benchmark), fieldbook docs.
- Build v1 (owner: "go and execute one version, but do not mention the manuscript", 2026-11-26; build/check granted):
  source tno-presentations/content/ideation-closeout-v1/ (v16 engine copy; v16 frozen), output
  C:\manipulation\ideation-closeout\Ideation-Closeout-v1.html. 12 main + 10 backups; check_closeout: 62 stages, 0 errors,
  0 overflow, 0 external requests, no manuscript mention (slides and notes).
- Build v2 (owner feedback on v1, 2026-11-27): source tno-presentations/content/ideation-closeout-v2/ (v1 frozen),
  output C:\manipulation\ideation-closeout\Ideation-Closeout-v2.html; story: presenting-story-v2.md (also
  phases/2-build/). 17 main + 11 backups; 02 input ⇄ object → operator → output + loop; report → guide everywhere;
  no person names / slide references (build guard + checker); 05 without numbers; 07 = animated toolbox; 08 co-stair
  (DEF.costair: staircase moves, then deform and follow); 09 co-fault3d (DEF.cofault3d: deform, slide, dip; camera
  along strike); 10–11 data-assimilation frames (content pending); next steps split into 13 science, 14 application,
  15 software + TRL ladder, 16 IC2027. check_closeout: 88 stages, 0 errors, 0 overflow, 0 external requests.
- Build v3 (owner, 2026-11-27): source ideation-closeout-v3/, output Ideation-Closeout-v3.html + presenting-story-v3.md.
  15 slides: cover · proposed+done · tasks · why library · how built · toolbox · staircase · 3D fault · crossing faults
  (show-off, view turns) · DA CO₂ · DA geothermal · impact · IC2027 · next steps (one slide) · closing. 97 stages clean.
- Build v4 (owner, 2026-11-27): ideation-closeout-v4/ → Ideation-Closeout-v4.html + presenting-story-v4.md. Deliverables
  named on 02; 03/04 drawn from grids computed on the synthetic case (make_synth.py → closeout_img/synth.json). 100 stages clean.
- Build v5 (owner, 2026-11-27): ideation-closeout-v5/ → Ideation-Closeout-v5.html + presenting-story-v5.md. Data-assimilation
  part filled from the study's review material (make_da.py → closeout_img/da/da.json): 10 what we tested, 11 what the data find
  (+ 3 backups). 15 main + 18 backups; 109 stages clean. DA numbers [to confirm by Sławek].
- Feedback on v5 (Sławek + owner): too technical, repetitive, no motivation; 'identify', not 'move'; no report, no TRL;
  his slides as his own. Skeleton v8 approved → build v6: 15 slides, one message each; slide 13 awaits the team.
- Build v7 (owner, 2026-11-27 evening; skeleton v9): our design, Sławek's five findings one slide each (07–11), his review
  slides as backups; owner presents all; TRL on 12/14. 31 slides, 68 stages clean. Open: slide 13; Sławek's check of 07–11.
- v6 and v7 rejected (owner, 2026-11-29). Build v8 = v5 + five chosen points (IC2027 fix, guide not report, deliverables done,
  'identify' on cover/closing, motivation slide). Source ideation-closeout-v8/. 16 main slides, 107 stages clean. Slide 13→14 frame awaits the team.
- Self-improvement loop v9–v18 (owner, 2026-11-30): ten versions on the v8 base, each gated and evaluated. Recommended: v18
  (+ PDF fallback, printable notes, speaker view S, clicker-safe). Summary: changes-v8-to-v18.md. Open: slide 13, Sławek's check.
