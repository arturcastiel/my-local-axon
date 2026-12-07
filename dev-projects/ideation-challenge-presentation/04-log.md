# Implementation Log — Ideation Challenge presentation

## SESSION START — 2026-11-16T08:02:14Z
project:        ideation-challenge-presentation
phase:          1-skeleton
workflow-step:  build
branch:         (no git)

## Entries
- 2026-11-16T08:02Z — Project created (code-dev-new, v4; numbered phases like tno-sci-presentations/fault-z-slide, no _phases.json).
  Context gathered: ideation workspace (README, problems index D1–D3 / E1–E8 / 33 cards, diagrams fig01–06, paper v4 abstract),
  fieldbook workflows index + 9 pages + NNC benchmark + figure inventory, v25 anatomy (Reveal 1280×720, KaTeX 0.16.11,
  Geologica/Plex inline, 27 slides, data-animation + fragments + sync(), motion toggle; no source for v11–v25 on disk).
- 2026-11-16 — Owner set the title: "Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications".
- 2026-11-16 — Skeleton v1 written: phases/1-skeleton/skeleton-v1.md (+ copy in C:\manipulation\ideation-presentation\). Awaiting approval.

- 2026-11-16T08:19:54Z · skeleton deck generated: C:\manipulation\ideation-presentation\Ideation-Challenge-skeleton-v1.html (5.38 MB, 39 slides, 22 staged). Machine-checked: headless Chromium, 0 page errors, 0 content overflow on all 39 slides; screenshots of 18 slides looked at. Fixes: slide id 'limits' collided with v25 #limits CSS → renamed wf-limits; ⧈ glyph missing from font → ◇; how-to-read legend overlap. Awaiting owner review.
- 2026-11-16T08:26:22Z · owner rejected v1 structure ('orient through the workflows, animate the projection on the slide, way more concise'); asked for the skeleton as a table in chat. Wrote skeleton-v2.md (18 slides, one animated slide per workflow). Deck v2 not generated (owner asked for table, not presentation).
- 2026-11-16T09:40Z · owner: "deep think … animate the workflow, use the library to create cases and do the morphing" → granted running the libraries/build/checks for this deck.
  Source in tno-presentations/content/ideation-challenge-v1/: export_cases.py → data/cases.json (25 grid states, every number computed;
  cpg2unstructured 0.4.0 @ 09affc9, fault-projections main @ 48dd1ec = v0.4.0+8, fieldbook a5d20f0), wf.js (SVG morph engine + 9 workflow
  scenes, tree, flip), deck.css, build.py (v25 base → one self-contained HTML), check_deck.py (headless: errors, overflow, a PNG per step),
  part2/README.md (drop-in format for Sławomir; images in part2/img are inlined).
- 2026-11-16T09:40Z · Ideation-Challenge-v1.html built: 1.78 MB, 18 slides, 64 steps. Check: 0 page errors, 0 overflow (h2 descender 4 px only).
  Fixes from the check: tween start before rAF (chain[-1]) clamped; decision tree re-laid (box 9 off-slide, tree under stepbar);
  W3 section unclipped → clipPath per pane; card widths to the 784 px column; W5/W6 label collisions; Norne card uses the plan panel of 33_K.
  Honesty fixes: footer says "fault-projections main @ 48dd1ec" (dips/zones unreleased), W5 card says 63.869–67.744° is the benchmark grid.
  Preview PNGs: C:\manipulation\ideation-presentation\preview\. Owner: "promising, we still need to organize slides better".

## 2026-11-16 — deck v1.1: story order, plain language, authors
- Workflow slides now in story order 1, 2, 3, 4, 5, 9, 6, 7, 8 (build.py `STORY`); header nav follows slide order (wf.js `wfOrder`).
- Jargon removed or explained once: ledger chips show pillars/depths/faces/zone with the keyword small; NNC, ΔV, SHA-256, FAULTDIM, PR #50, J index, X/Z faces replaced; ES-MDA and D1–D3 spelled out; INCLUDE explained in W8.
- Messages and headlines shortened; cross-refs W5 route B → workflow 6, W9 routes "as in workflow 5".
- Cover: authors Artur Castiel Reis de Souza · Eduardo Barros · Sławomir Szklarz (owner request).
- check_deck: 0 page errors; only h2 descender overflow. preview/ refreshed (64 PNGs).

## 2026-11-16 — deck v1.2: reorganised, less text, no acronyms
- Order: cover → summary (new) → Part 1 divider (new) → chooser → grid stays 1, 2, 7 → grid moves 3, 4, 5, 6, 9 → real field 8 → proposed→delivered + open/limits (merged, flip 5 steps) → Part 2 → closing. 19 slides.
- Workflows 1 and 2 not merged: plan vs section layouts; merging would shrink one animation (told owner).
- Text cut on every slide: one-line headlines, short messages, 2–4 measured items, short cards in larger type; calls shortened.
- Acronyms removed: ledger chips plain words only; ES-MDA, D1–D3, NNC, SHA, commit hash, FAULTS/COORD/ZCORN gone from visible text; OPM Flow and ECLIPSE named as simulators.
- Header nav grouped (1 2 7 | 3 4 5 6 9 | 8); authors on cover and closing incl. Eduardo Barros.
- check_deck: 0 errors, 0 overflow. preview/ refreshed.
- Owner approved v1.2.

## 2026-11-16 — deck v1.3: 3D, native flowcharts, in/out, flow check
- 25 slides: cover → summary → Part 1 → grid in 3D (new) → a fault in, files out (new; 3D plane corners as input) → chooser → divider → 1, 2, 7 → divider → 3, 4, 5, 6, 9 → divider → 8 → flow check in OPM Flow (new) → delivered → Part 2 (4) → closing.
- 3D (drag to turn, double-click reset) for every dipping/sliding workflow: 2, 7, 3 (stage 2), 4, 5, 6, 9, 8 and the flow check; 1 and 3 (stage 1) stay plan views.
- Flowcharts rebuilt as HTML (no images), highlighted step by step; every slide ends on a "Next: …" hook.
- export_cases.py adds 3D states, fault polygons, the NNC benchmark (OPM Flow 2025.10, passed) and the in/out block.
- Fixes from review: w8 face count (8 in plan × 6 layers, from faults_from_deck), w6/w8 hanging wall paled so the fault shows, w3 fault-line pillars bold, nnc header readable and legend in plain words.
- check_deck: 0 page errors, 0 overflow (h2 glyphs padded). preview/ refreshed (98 PNGs). Backups: /tmp/build.py.v12, /tmp/wf.js.bak3.
- Owner approved v1.3.

## 2026-11-16 — version 2 started
- Owner: "from now on everything is version 2". v1 frozen as approved v1.3 (source ideation-challenge-v1/, Ideation-Challenge-v1.html).
- New source tno-presentations/content/ideation-challenge-v2/ (copy of v1.3; build.py, check_deck.py, part2/README.md point to v2).
- Ideation-Challenge-v2.html built: 25 slides, 2.01 MB. check_deck: 0 page errors, 0 overflow.

## 2026-11-16 — 3D engine documented; released as a library (tno-deck-3d 2.0.0)
- Owner asked whether a 3D library had to be built: yes, an own SVG engine in wf.js (no three.js), drawing the real COORD/ZCORN grids.
- Guide written: ideation-challenge-v2/docs/wf3d.md (data, steps, panes, camera, helpers, limits).
- Library: C:\projects\library-development\tno-deck-3d → private repo github.com/arturcastiel/tno-deck-3d, release v2.0.0 (wheel + example deck).
  - tnodeck (Python): build(), html helpers, Cases (grids → window.CASES), box/throw/lean, checker.
  - wf3d.js (WF3D): engine + runtime made generic (load/define/extend/start/groupNav); kit.css; v25 theme; reveal.js 5; KaTeX; logos. NOTICE + LICENSES (MIT, OFL 1.1).
  - Docs: README, docs/template.md, docs/wf3d.md, CHANGELOG. 18 tests pass; example and README quick start checked: 0 errors, 0 overflow.
- Parity: Ideation v2 rebuilt on the library gives byte-identical slide HTML and CASES; 98 screenshots match except looping steps and Reveal's arrow pulse.
- Teams preview error (replaceState in about:srcdoc): owner said Teams not needed, run as HTML. Docs note: open in a browser, or start({reveal:{hash:false}}).
- Repo confirmed private (owner only, anonymous 404). AGENTS.md added (commands, change rules, gotchas, deck recipe, content rules, release steps), linked from README; template.md checker call fixed. Commit f4454a3 on main. Note: push via gh credential helper (plain git push picks another account).

## 2026-11-16 — version 3 built
- Owner: say up front what was promised (more is delivered); always say fixed grid or moving grid; slide 06 becomes a summary that morphs into the nine workflows, named by number and by what moves.
- Source ideation-challenge-v3/ (copy of v2). Ideation-Challenge-v3.html: 26 slides, 2.03 MB. check_deck: 0 page errors, 0 overflow; all headlines one line.
- New slide 2 "What we promised": the proposal (location, dip, extent + transmissibility; deliverables 1–3; decision point) beside each promise → workflow numbers, then "beyond the proposal" (slip, zones, Norne, released code).
- Modes: fixed grid = workflows 1, 2, 7; moving grid = 3, 4, 5, 6, 9; workflow 8 = either, on a field. A badge under every workflow headline and the flow check; dividers renamed; header nav labels the groups ("all 9 · fixed grid 1 2 7 · moving grid 3 4 5 6 9 · field 8").
- Slide 7 (was the decision tree): nine clickable 3D cards; fixed cards show faces/zone on the unmoved grid, moving cards morph grid before ↔ after (interpolated frames, labelled in source).
- Delivered slide: fourth card for the decision point — 10 fault cases simulated, water produced 316 to 0 m³/day (OPM Flow benchmark).

## 2026-11-16 — v3: composed example
- Owner: add a composed-workflow example at the end (a curved fault, or a grid with several faults).
- New slide 18 "Composed" (moving grid, nav "3+6+4"), after workflow 9: a curved trace (x = 230 + 90·sin(πy/400)) and a straight line at x = 600 in one grid → adapt_grid (W3) → dip_grid B 60° (W6) → slide_grid [A 15 m, B 10 m] in one call (W4).
- Library numbers (export_cases.py, states c1/c2/c3): curve 10 faces, line 8; 73 pillars move ≤ 30.0 m; mean distance to the traces 9.06 → 3.18 m; dip 60.0°, pillar columns 0–9 untouched (curve stays vertical); 3 blocks drop 0/15/25 m; 18 faces open, 0 unexpected; pillars unchanged by the slide.
- Re-export left every earlier state identical (n_* differ only in pool index).
- Engine (v3 wf.js only): a fault entry may carry a 6th flag "up" to draw the face from the upper cell (fixes the scarp where the hanging side is the lower-index cell). Default unchanged; not yet ported to tno-deck-3d.
- Promise slide: row "Composed → 3 6 4". Divider: "workflows 3, 4, 5, 6, 9, then composed".
- Deck: 27 slides, 2.08 MB; check_deck 0 errors, 0 overflow.

## 2026-11-16 — v3: four composed fault networks
- Owner: crossing fractures, the curved fault inclined too; then "a few more interesting cases".
- The one composed slide became four (slides 18–21, nav group "composed A B C D"), each the real chain adapt_grid (W3) → dip_grid (W6) → slide_grid (W4) on deck grid 16×8×6; export_cases.py: COMPOSED spec + composed(), states <key>1..3, data comp.<key>.
- A graben: W (230,0)→(290,400), E (570,0)→(510,400); both 65° toward the middle (rigid); throws 20 m, hanging=0.5 → sides 0, middle 20 m down. 89 pillars ≤ 24.1 m; 18 faces open.
- B T-junction: curve M (x = 230 + 90·sin(πy/400)) 70°, branch T (320,200)→(800,260) 65°; throws M 15, T 8 → M's realized throw steps 15 → 23 m at the junction; junction pillar holds 3 depths (0/15/23 m). 96 pillars ≤ 29.6 m; 21 open.
- C relay ramp: F1, F2 end inside the grid (decay mode), 65°; 20 m asked, realized peak 18.1 m, 0 at tips; along row 4 the drop fades 18 → 9 → 0 m between them; one block. 99 pillars ≤ 17.6 m; 10 open. Drawn with depth ×3 (labelled).
- D crossing: A curve 70°, B x = 600 60°, C (0,160)→(800,240) 70° crossing both; throws 15/10/8 → six blocks 0/15/25/8/23/33 m; two crossing pillars with 4 depths each; 99 pillars ≤ 27.4 m; 36 open; 0 unexpected.
- Note: max cell-volume change dip/slide: graben 53%/15%, tee 41%/27%, relay 21%/5%, cross 56%/58% (three dip fade zones overlap on the small grid); all library gates pass.
- Every earlier state identical after re-export. Promise row, w9 hook, divider text updated; nav links get the headline as tooltip.
- Deck: 30 slides.
## SESSION RESUME — 2026-11-19T09:17:48Z
project:         ideation-challenge-presentation
phase:           1-skeleton
workflow-step:   build
branch:          (no git — codebase is not a repository)
shadow:          fresh:0 stale:0 branch-stale:0
reviewer:        no PR in review
prohibitions:    9 active (0 promoted)

## Entry — 2026-11-19
pr: general
files: phases/1-skeleton/skeleton-v3-feature-first.md, phases/1-skeleton/_decisions.md
drift: none

### What was done
Recorded the owner-approved feature-first direction in ADR-006 and drafted a storyboard: capability animations first, composed workflows after, data-assimilation section left reserved. Existing v3 source and deck remain unchanged.
---

## 2026-11-19 — version 4: functions first, then combinations
- Owner requested execution in a new version. Created ideation-challenge-v4/ alongside the frozen earlier versions.
  Output: C:\manipulation\ideation-presentation\Ideation-Challenge-v4.html (31 slides, 2.24 MB, standalone/offline).
- Added the capability atlas and four-part Part 1 narrative: mesh unchanged; geometry changes; combinations;
  field integration and validation. Six capabilities are introduced individually before their composed uses.
- Separated pure fault_zone selection from zone-plus-dip: the first holds the unmoved mesh, the later comparison
  retains the original full animation. Badges distinguish unchanged geometry, pillar changes and corner-depth changes.
  Contextual navigation names functions/recipes instead of leading with workflow numbers.
- Preserved original drawing/animation definitions, adding only the two-step zone alias; retained cases.json and
  export_cases.py byte-for-byte. V3 source/output fingerprints unchanged. No scientific data regenerated.
- Data assimilation remains Part 2 for Sławomir: divider plus three empty frames, with the existing drop-in mechanism.
- Validation: JavaScript syntax and build pass. Full Chromium run covers all 31 slides / 132 stages with zero runtime
  errors, overflow, external requests, broken structure/links or mesh-invariant failures. Separate interaction checks
  cover capability links, contextual navigation, stage jumps/backtracking, reduced motion and a live throw morph.
- Visual review: all 132 stage images inspected via 11 contact sheets; selected new/long-header/composed frames
  inspected at full resolution. Found closing decoration over the authors; moved it below the copy in v4 only,
  added a closing-overlap check, rebuilt and passed the targeted closing check; inspected the corrected full-size image.
  Review evidence: tno-presentations/work/ideation-challenge-v4-review/report.json and closing-fix/report.json.
  Browser HTML verified in Chromium; PowerPoint appearance/font embedding not verified. Awaiting owner review.

## 2026-11-19 — version 5: project results demonstrated live
- Owner: "polish more, deep think make a better story, v5 now"; clarified the emphasis as a mixture of project
  results and live demonstrations. Recorded ADR-007 without changing the formal project phase.
- New source: tno-presentations/content/ideation-challenge-v5/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v5.html (32 slides, 2.25 MB, standalone/offline).
  V4 output and build.py/wf.js/deck.css fingerprints confirmed unchanged.
- Replaced the dense opening promise/workflow table with the project question, delivered toolkit and three
  demonstration goals: represent the fault, change geometry, test what was written. Kept the capability split.
- Reframed section transitions around the audience's next question. The two-function recipes lead into four
  progressively harder networks; the 3D-surface example then exposes the method boundary. The original animated
  nine-workflow atlas now recaps what the project packages, rather than introducing the capabilities twice.
- Moved the technical file-interface explanation to the evidence section. Distinguished file round-trip,
  Norne checks and the separate small OPM Flow benchmark. The delivery audit no longer labels reserved DA
  performance as demonstrated delivery. Added a staged conceptual Part 1 → Part 2 handoff; left three DA frames empty.
- Added presenter notes for every staged explanation, including what each case proves, input changes, numerical
  provenance and limits. Closing now states the result: make fault geometry a model input, then test the model.
- Preservation: all drawing helpers and animation definitions before the header/runtime region are byte-identical
  to v4. cases.json SHA256 remains 13a1c61ed41ff366233d4ba8124db019a32e9429a5d57f6e19a90ae2e44b9bcf;
  export_cases.py is unchanged. No scientific results regenerated.
- Validation: JavaScript syntax and build pass. Full Chromium check: 32 slides / 135 stages, zero runtime errors,
  overflow, external requests, structure/link/note failures or mesh-invariant failures. Added checks cover the new
  running order, presenter context, reserved DA status and bookend/new narrative layouts. Fixed h1 descender padding.
- Interaction checks pass for all six capability links/current-page markers, sequential/back/direct stage restoration
  on zone selection, zone/dip and handoff, reduced motion, a live throw tween matching its reduced endpoint, and
  3D orbit/reset. Confirmed hidden notes and three reserved DA frames.
- Visual review: all 135 stages inspected via 12 contact sheets; opening, capability map, handoff, closing,
  combination divider, 3D refusal and final delivery frame inspected at full resolution. Shortened an orphaned
  transition caption, rebuilt, and passed all seven delivery-slide stages again.
  Evidence: work/ideation-challenge-v5-review/all-stages/report.json, interaction-report.json and
  caption-polish/report.json. Reviewed by this assistant, not an independent reviewer. Chromium only;
  PowerPoint appearance/font embedding and other browsers remain unverified. Awaiting owner review.

## 2026-11-19 — v6 skeleton alternatives and actual AXON HR review; no build
- Owner requested several skeletons, panel evaluation, and a refined recommendation before v6 implementation.
  Confirmed that “HR team” means AXON's actual HR Team, not invented human panelists.
- Located authoritative programs/catalog/helper in /home/arturcastiel/projects/new-axon/axon. The older checkouts
  lacked the feature. Used real host subagents for cognition, not the Python council fixture.
- Grounded the proposal mapping in the study index, verified the version-4 manuscript source, read field-deck
  and NNC evidence, and checked keyword placement in benchmark_workflow5_nnc.py::simulator_deck.
  Original proposal PPTX could not be relocated; the recommended opening visibly labels its traceable paraphrase.
- Created skeleton-v6-alternatives.md (A project-verdict, B keyword-contract, C hypothesis-journey),
  locked ten-criterion rubric/evidence contract, and skeleton-v6-recommended.md (D).
- Four catalog roles: presentation-designer, reservoir-simulation-specialist, project-manager, mandatory challenger.
  Medium tier, equal initial weights, two independent sealed rounds. No model override or claimed model diversity.
  Round 1: four votes A; readiness means A 8.625, B 7.875, C 7.625. Recorded real criticism, not forced 10s.
- Revised exact opening summary/proposal provenance, artifact/status traceability, exact benchmark-specific deck
  wiring, separate read-back/Norne/48-cell Flow proof, case labels, standard/short routes, owner/check gates.
  All v5 animations map to main/appendix. D plans 31 frames including DA divider and three empty frames.
- Round 2: four votes D, four independently returned 10/10 readiness scores, no remaining structural defects.
  Confidence aggregate 0.89 is separate from readiness. Timing/source/release/writer/ECLIPSE/DA/visual checks remain
  explicit pending gates, not silently closed by the score. No claims of actual human HR approval or talk success.
- Eight authentic ballots saved under phases/1-skeleton/v6-hr/. Full report: skeleton-v6-hr-review.md.
  Deterministic AXON metrics/seal/verify-surfaceable pass. Full audit with transcript, manifest, events and verified
  hashes saved at my-axon/hr-team/councils/2026-11-19T135038Z-evaluate-63b597e5/.
- Frozen v4 HTML, shared v5 cases.json and exporter fingerprints verified. No v6 source or HTML exists.
  Documentation-only round; no browser test claimed. ADR-008 remains advisory pending owner approval.

## 2026-11-19 — version 6: approved proposal-to-proof skeleton implemented
- Owner: "execute now" approved candidate D. Updated ADR-008 approval; built v6 separately from frozen v5.
  Source: tno-presentations/content/ideation-challenge-v6/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v6.html, 2,270,046 bytes.
- 31 main frames plus six appendix frames. Opening now states the original commitment as a visibly sourced
  paraphrase, three actual executive-summary sentences, an artifact/evidence/status map, and the simulator
  destination before the teaching sequence. D2 remains reserved and D3 is explicitly a version-4 draft.
- Kept unchanged-mesh functions before geometry changes and compositions. Main examples are local dip,
  dip/slide, graben and crossing; T-junction, relay, full 3D limits, nine-workflow atlas, full I/O and expanded
  benchmark remain in a linked appendix. Stable existing workflow ids retained to preserve deep links.
- Split the original file/Norne slide: the file-proof animation holds the existing read-back endpoint via
  a non-scientific DEF.files alias; the original Norne figure becomes its own held evidence frame.
  Main OPM proof is a distinct 48-cell case, not Norne. Visible case labels accompany reused demonstrations.
- Added exact COORD/ZCORN/FAULTS roles and separate MULTFLT semantics. Checked the benchmark generator:
  FAULTDIM in RUNSPEC, grid/fault includes and MULTFLT in GRID. Extract visibly remains schematic, not a full deck.
  Corrected the inherited "deck gains two INCLUDE lines" ambiguity to active-reference replacement in a copy.
- Added an exact snapshot of fieldbook output/workflow5-nnc/results-flow.json as data/benchmark-results.json;
  no new simulation. Build compares the B_THROW15 predicted IJK pair set with recorded simulator pairs and
  rejects duplicates; proof metrics derive from the snapshot/shared data, with documented acceptance gates.
  Separate pair/area/two-point-T/global-water-balance evidence; no explicit NNC input or ECLIPSE-run claim.
- Existing scientific drawing/animation definitions byte-identical to v5. cases.json and export_cases.py
  byte-identical; frozen v5 HTML/build.py/wf.js/deck.css/data/exporter fingerprints reconfirmed.
  Local fault-projections release check: v0.4.0-8-g48dd1ec; dip/zones remain main-only. Writer fix not claimed.
- Added timing/short-route notes, proposed/unassigned owner gates, source README, updated Part 2 drop-in guide,
  and focused check_interactions.py. Kept the DA divider and three empty frames.
- Validation: build, node --check and Python syntax pass. Full Chromium run: 37 slides / 163 stages, zero errors,
  external requests, structure or mesh-invariant failures; found a 10 px fit-slide side-panel overflow at w3:4.
  Reduced only #w3 flowchart gaps; rebuilt and rechecked all eight fit stages, zero remaining issues.
  Initial and repair reports retained separately rather than presenting the initial run as clean.
- Six interaction groups pass: opening/capability navigation and active markers; seven explanations' sequential,
  back/direct-stage restoration; file-readback hook/Norne separation; appendix entry/A6/return; live throw versus
  reduced-motion endpoint; 3D drag/reset. All 163 stages visually reviewed on 14 contact sheets; selected new
  contract/proof/wiring/audit frames and corrected fit stage inspected at full resolution.
  Consolidated evidence: work/ideation-challenge-v6-review/validation.json, with hashes and explicit repair scope.
- Chromium only; no independent visual reviewer or built-deck HR re-score. Skeleton scores do not certify the
  resulting visuals. PowerPoint/other browsers, projector/rehearsal/comprehension and commercial ECLIPSE execution
  remain unverified. No formal phase/gate advancement; awaiting owner review.

## 2026-11-19 — version 7: Challenge-led story, explicit summary, less repetition
- Owner requested removal of v6 slide 22 (Norne) and slide 24 (deck wiring), a Challenge/motivation-led
  introduction before the proposal, mesh-parametrization framing and a well-defined summary. Follow-up:
  "I think we are missing some story telling." Implemented in a separate v7; v6 remains unchanged.
- Source: tno-presentations/content/ideation-challenge-v7/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v7.html, 2,220,996 bytes.
  28 main frames + six appendix frames = 34 slides, 149 stages.
- Replaced the previous five-slide opening sequence with title, Challenge/motivation, proposal, explicit
  Summary, then the original animated grid definitions. Removed the separate promise map and early simulator
  contract rather than adding introductory repetition. COORD/ZCORN/FAULTS definitions remain in the primer.
- Narrative question: what if the fault is not where our model puts it? A labelled conceptual two-location
  sketch motivates the obstacle (a line is not a model update), the mesh-parametrization proposal and three
  summary steps: represent the fault, build the model update, check the result. Changed section transitions
  to motivate the staircase alternative, combinations and proof; closing returns to the hypothesis.
  The handoff leaves which fault fits the data to Part 2. Cases stay explicitly distinct.
- Removed Norne and deck wiring outright, not to the appendix; removed stale navigation, hooks, Norne delivery
  claims and the external image/Pillow build dependency. Files now lead directly to Flow, then the audit.
  Stable retained scene ids, six appendix frames and three empty DA frames preserved.
- Kept the proposal paraphrase/source caveat. Mesh parametrization is the owner's Part 1 label for original
  D1, not a verbatim proposal quotation/general-purpose-mesher claim. No new application/assimilation results.
  Updated notes, timing targets (approximately 21 minutes), source guide, Part 2 paths and regression guards.
- Validation: build and JS/Python syntax pass. Full live Chromium run: 34 slides / 149 stages; zero runtime/
  console errors, external requests, structure/link issues, mesh-invariant failures or layout overflow.
  Six interaction groups pass, including six explanations' sequential/back/direct restoration, opening/
  capability navigation, direct Files/Flow/Audit handoffs, appendix return, live throw endpoint and orbit/reset.
  All 149 stages visually reviewed via 13 contact sheets; new opening/summary also inspected at full size.
- Frozen v6 HTML/build/wf/CSS/cases/exporter hashes pass. Scientific drawing/animation prefix byte-identical;
  cases.json, benchmark-results.json and exporter byte-identical to v6. No simulation/exporter rerun.
  Evidence: work/ideation-challenge-v7-review/{all-stages/report.json,interaction-report.json,validation.json}.
- Primary-assistant review only; no HR review/re-score of v7. Prior skeleton 10/10 is not a v7 score.
  PowerPoint appearance/fonts, other browsers, projector/rehearsal/comprehension and commercial ECLIPSE execution
  remain unverified. No formal phase/gate advancement; awaiting owner review.

## 2026-11-19 — version 8: grid foundations, distinct controls and confinement
- Owner strongly preferred v7's story and requested: define a corner-point grid on slide 5; immediately explain
  fault keywords, NNCs and simulator requirements; move the zone because it is not a fault; clarify pillar
  deformation versus prescribed dip; introduce throw as displacement, then combine the controls.
- Implemented separately in tno-presentations/content/ideation-challenge-v8/. Output:
  C:\manipulation\ideation-presentation\Ideation-Challenge-v8.html, 2,231,297 bytes.
  31 main + six appendix frames = 37 slides, 163 stages. V7's Challenge/motivation/proposal/Summary retained.
- Slide 5 now contains only grid/cell geometry: four straight pillars, eight corner depths, COORD and ZCORN.
  New slides 6–8 teach FAULTS naming/index ranges/face direction, MULTFLT as connection-T scaling, regular versus
  cross-layer NNC connections, and grid/properties/initial conditions/wells/schedule simulator prerequisites.
  The conceptual solve route is connections → fluxes → mass balance → updated pressure/saturation.
- Kept a visible FAULTS record and explicit non-sealing caveat. The NNC lesson reuses the distinct labelled
  48-cell benchmark geometry; Flow generates its connections, without explicit NNC/EDITNNC input. Other explicit
  NNC input supplies cell pairs and transmissibility. Early explanation is not an additional simulation result.
  Existing later proof remains the bounded measured check; ECLIPSE execution remains untested.
- Slides 13/14 separate fitting to target trace/surface coordinates from tilting named fault faces to a requested
  angle. Both alter geometry; fitting may tilt pillars approximately, but is not an exact-angle instruction.
  Added a persistent comparison and explicit connecting hook; the two controls are not mandatory duplicate steps.
  Removed a redundant dip-flowchart result row to fit the comparison without reducing text size or hiding content.
- Slide 15 defines throw through the east block's 20 m vertical offset and its taper to zero at a finite tip.
  Technical file-change ledger remains. Slide 16 now says a zone confines deformation and is not a fault;
  selecting it moves nothing. Its new position directly motivates the following local-zone/dip combination.
  Corrected the coupled old surface-projection statement that named faces automatically block flow.
- Scientific drawing/animation prefix, cases.json, benchmark-results.json and exporter are byte-identical to v7.
  Small post-prefix adapters reuse grid/fault/NNC scenes; the primer omits the former deformation preview.
  Verified every frozen v7 source file and its HTML. Norne and redundant deck wiring stay removed.
  DA divider and three reserved frames remain empty. No exporter, simulation or HR-council rerun.
- Validation: build and JS/Python syntax pass; final full live Chromium run covers all 37 slides / 163 stages,
  with zero runtime/console errors, external requests, structure/link issues, mesh-invariant failures or overflow.
  Seven interaction groups pass: opening/capability navigation; new model-basics links, drawn NNC count and
  throw-to-confinement order; twelve sequential/back/direct restoration cases; Files/Flow/Audit handoffs;
  appendix entry/return; live throw versus reduced-motion endpoint; 3D drag/reset.
  All 163 stages visually reviewed across 14 sheets; ten concept/control frames also inspected at full size.
  Evidence: work/ideation-challenge-v8-review/{all-stages/report.json,interaction-report.json,validation.json}.
- Primary-assistant review only; no v8 HR score or independent built-deck review claimed. PowerPoint/fonts,
  other browsers, projector, rehearsal/comprehension and commercial ECLIPSE execution remain unverified.
  About 23 minutes plus two minutes buffer is provisional; added lessons require retiming the short route.
  Formal phase remains 1-skeleton/build. Awaiting owner review.

## 2026-11-19 — version 9: modelling workflow belongs to Part 1, not DA
- Owner said material placed with DA actually belongs to our workflow. Clarified the boundary with the owner:
  apply fault → export → simulate → check belongs to us; observation-driven parameter updating stays in DA.
- Built separately as tno-presentations/content/ideation-challenge-v9/; v8 remains frozen.
  Output: C:\manipulation\ideation-presentation\Ideation-Challenge-v9.html, 2,232,419 bytes.
  Still 31 main + six appendix frames; 164 total stages.
- Replaced slide 26's mixed geometry/DA interface with a staged four-step Part 1 workflow. Removed the
  observation-update box and return arrow. Export explicitly updates active references in a runnable copy;
  simulation is performed by the simulator, not the geometry libraries. The workflow map is conceptual,
  not an automated pipeline, a new simulation or a field-model validation claim.
  Slide 27 now introduces DA solely as updating fault parameters from observations. Three DA slots stay empty.
- Validation: build, JS and Python syntax pass. All six changed stages (five workflow stages and the divider)
  pass live Chromium runtime/offline/layout and deck-wide structural checks; all six inspected at full size.
  Eight interaction groups pass, including thirteen stage-restoration cases and the Audit → our workflow →
  reserved DA transition. No errors or overflow. Other 35 slide sources are byte-identical to v8.
- Verified full scientific JS, computed data, benchmark snapshot and exporter byte-identical. Original CSS
  preserved; added rules all scoped to slide 26. Every v8 source/output fingerprint passes. V8's complete
  163-stage QA remains the baseline; no all-stage v9 rerun claimed.
  Evidence: work/ideation-challenge-v9-review/{changed-stages/report.json,interaction-report.json,validation.json}.
- Primary-assistant review only; existing PowerPoint/other-browser, projector/rehearsal, ECLIPSE execution and
  prior-HR-score limits remain. No formal phase/gate advancement; awaiting owner review.

## SESSION RESUME — 2026-11-24T07:10:42.694443Z
project:         ideation-challenge-presentation
phase:           1-skeleton
workflow-step:   build
branch:          (no git)  (git: not-a-repo  ?)
shadow:          fresh:0 stale:0 branch-stale:0
reviewer:        no PR in review
prohibitions:    9 active (0 promoted)

## 2026-11-24 — v10 skeleton + story skeleton (no build)
- Owner: "skeleton for presentation, and a corresponding skeleton for the story … nice story … clean slides
  to avoid unnecessary information." Skeleton-only; v9 remains current and frozen; no source/HTML created.
- Files: phases/1-skeleton/skeleton-v10.md + story-v10.md (copies in C:\manipulation\ideation-presentation\).
- Story: problem before proposal (grid → faces → contacts → "move it in the mesh, not on the map"); answer =
  three parameters Position · Dip · Throw; Apply → Export → Simulate → Check becomes the spine (slide 7) and
  returns completed (slide 23). Four one-line question beats; closing answers the opening question.
- Cleaning rules: no "Next:" lines, no code panels (→ new appendix A8), 3-icon pillars/depths/faces strip instead
  of the file ledger, caveats → notes except the schematic tag and slide-23 limits line; ≤ 40 visible words.
- Structure: 28 main (24 Part 1 + Part 2 divider + 3 empty slots) + 8 appendix; S8 simulator inputs → A7;
  zone-alone merged into zone+dip; audit + workflow merged. Planned 18:50 incl. closing (calculator), 6:10 buffer
  in the provisional 25-min envelope. All numbers reused from v9 library-computed slides; no new science.
- Six open decisions listed in skeleton-v10.md, to be asked one per turn. Awaiting owner approval.

## 2026-11-24 — v10 storyboard: story vs slide, side by side
- Owner: "see the whole picture … skeleton vs story slide by slide, what we want with everything."
- phases/1-skeleton/storyboard-v10.html (copy in C:\manipulation\ideation-presentation\): self-contained page,
  no external requests. Logline, Q→A frame, three threads, act time bar, 28-slide overview strip, then one row per
  slide: story (what we want · audience question · takeaway · what we say · spoken transition) vs slide (headline ·
  on-screen stages · reused v9 scene · callback) + what was cleaned off. Appendix, cleaning rules, open decisions.
- Content identical to skeleton-v10.md / story-v10.md; no new numbers. Script syntax/run checked (26 rows, 4 acts);
  headless screenshot inspected. Still skeleton-only; awaiting owner approval.

## 2026-11-24 — v10.1 storyboard: review-hardened (no build)
- Owner: "improve even more to make it perfect". Independent rubber-duck review of v10 → 13 findings (high/medium),
  all adopted. v10 files kept unchanged; v10.1 supersedes them as the planning reference.
- phases/1-skeleton/storyboard-v10.1.html (copy in C:\manipulation\ideation-presentation\), self-contained.
- Key fixes: slide-5 punchline no longer contradicts the fixed-grid route; runnable-copy step restored + "separate test
  cases"; fit ≠ tilt ("align the pillars first", achieved geometry may differ); writer patch/ECLIPSE/release stay
  visible; simulator-inputs slide restored to main (compact, states our scope); one result number per demo slide;
  graben = worked network, crossing = 25 s visual; Part 1 answers the question on slide 24 BEFORE the handoff; joint
  closing to agree with Sławomir; zone "when locality is required"; "offset appears on" instead of "faces open";
  "naming does not seal" visible; capability recap shown once (slide 17); libraries named in plain words.
- Added: cover thesis "Data can only move a fault that the model lets move"; one colour per parameter; input →
  operation → result reveal grammar; setups/payoffs with case boundaries; likely-question → appendix map.
- 29 main (25 Part 1 + 3 reserved + joint close) + 7 appendix (A7 = calls behind each slide). Part 1 19:15
  (calculator), buffer 5:45. Numbers re-verified against v9 + export_cases.py (Dip('F1', 60.0) → 60.0°).
- Open decisions now 6 (simulator-slide decision resolved by review). Awaiting owner approval.

## 2026-11-24 — v10.2 storyboard: owner feedback applied (no build)
- Owner: no paper; no person-labelled DA part ("just data assimilation"); DA examples start in the second half and all
  our material stays in the first; slide 35 must reflect the real workflow with the zone as its own thing; mixed
  examples in the first part; a quick animated vocabulary (dip, throw, …); 2.5D examples for the staircase and the
  deformation staircase.
- phases/1-skeleton/storyboard-v10.2.html (copy in C:\manipulation\ideation-presentation\). ADR-013 recorded; four
  prohibitions added to the phase _dont-do.md.
- 34 frames: first half 1–29 (words slide 3; toolbox map 10/25 rebuilt from v9 S35 with Confine as its own column;
  stair-step 2D→2.5D 12; deformation 2D→2.5D 15; zone as its own tool 18; mixes 20–24 incl. T-junction and relay
  ramp from the old appendix), DA half 30–33 titled "Data assimilation", joint close 34. Backups vertical under 3, 20,
  25, 27, 28. 22:20 first half, short route 20:55 (calculator).
- Verified: w3 stage-2 plane x 300→380 m and stored tilt 71.75 m (fieldbook "up to 72 m"); T-junction/relay/crossing
  numbers from v9 S32/S33/S21; no removed terms in on-slide or spoken text; page renders (32 rows), screenshot inspected.
- Awaiting owner approval; seven open decisions.

## 2026-11-24 — version 10: storyboard v10.2 implemented (ADR-013)
- Owner: "implement it now" (structure approved). Built separately as tno-presentations/content/ideation-challenge-v10/;
  v9 frozen (build.py, wf.js, deck.css and HTML sha256 verified unchanged).
  Output: C:\manipulation\ideation-presentation\Ideation-Challenge-v10.html (2233491 bytes).
- 34 main slides + 5 backups as vertical stacks under their parents (words→word sheet, w5→slide a 3D surface,
  recap→calls, w8→file interface, nnc→benchmark detail). First half 1–29 (fault geometry), data assimilation
  30–33 titled by topic only (empty frames), closing 34. No person labels, no report, no D-codes (asserted in build).
- New: cover thesis + position/dip/throw chips; two-well hook schematic; animated fault-words block (trace, surface,
  dip, hanging/footwall, throw vs slip, tip); compact simulator slide; three-parameter proposal; four-step spine;
  toolbox map rebuilt from v9 S35 (Represent 1,2 · Move 3,6,4,5,9 · Confine 7 own column · Deliver 8) with live
  thumbnails, map-lit dividers, recap with slide links; stair-step 2D→2.5D; deformation 2D→2.5D (stored w3s2,
  72 m); zone as its own tool; T-junction and relay ramp in the main story; answer slide with open items visible.
- Clean slides: no Next: lines, no code panels (calls backup), 3-icon file strip, result card per demo, model
  badges, header spine nav (Question · Apply · Export · Simulate·check · Answer). ≤4 stages per main slide
  (toolbox 5). Open-decision defaults applied: caveat to footer/notes, 3-icon strip, one verb tag, existing palette
  colours, same trace for 2.5D, vertical backups, closing = proposed thesis callback (agree with co-presenter).
- Scientific JS/data/exporter unchanged; new scenes are wrappers mapping stages onto stored computed steps; no
  exporter or simulation rerun. Numbers asserted in build from cases.json / benchmark-results.json.
- Validation (granted): build, node --check; check_deck.py (v10 rules) 39 slides / 109 stages: 0 errors, 0 external
  requests, 0 structure/mesh/overflow issues; check_interactions.py 8/8 groups (spine nav, backups down/right,
  toolbox recap links, 13 restoration cases, 2.5D geometry, DA frames, live tween endpoint, orbit/reset).
  All stages visually reviewed (contact sheets). Evidence: work/ideation-challenge-v10-review/.
- Limits: provisional timing (~19–22 min) not rehearsed; other browsers/projector/PowerPoint unverified; ECLIPSE
  untested; one small Flow benchmark. Awaiting owner review.

## 2026-11-24 — version 11: owner feedback on v10 (words, connections, merge, fault line, benchmark)
- Owner on v10: slide 3 animation cut and trace not well defined; slide 6 should show throw creating new connections,
  then explain NNC; slides 8–9 more concise as one; dislikes "trace" on slide 15; slide 28 benchmark must explain what
  was compared and why — concise but didactic.
- Built separately as tno-presentations/content/ideation-challenge-v11/; v10 frozen (sha256 verified).
  Output: C:\manipulation\ideation-presentation\Ideation-Challenge-v11.html (2242328 bytes). 33 main + 5 backups.
- Slide 3: block redrawn by wf.js (DEF.words): the hanging wall's top drops by the throw while its base stays and its
  layers slide inside — nothing clipped; trace = "the fault's line on the top surface — what a map shows", shown on the
  block and in a map-view inset; dip arc; throw (vertical) vs slip (along the fault); tip on the map. Schematic.
- Slide 6: "Throw creates new connections across a fault": no throw → 6 new connections between layers (5 m) →
  their name, NNC → takeaway. Slides 8+9 merged: three parameters + four steps + "then data assimilation".
- "Fault line" replaces "trace" on stair-step, fit, toolbox and network slides; trace is defined once on slide 3 and in
  the word sheet. Ratio label: "staircase length / fault-line length".
- Benchmark (slide 27): "Flow builds exactly the connections our geometry predicts." Why-box (Flow builds connections
  only from the written grid → same connections = it received the intended fault) and a three-row comparison:
  which cells connect (10 vs 10 pairs, none missing/extra), how strongly (independent two-point transmissibility,
  error ≤ 4.8×10⁻⁷, limit 5×10⁻⁶), the flow run (water balance 3.8×10⁻⁸, limit 1×10⁻⁶). Values from the recorded
  benchmark; setup in notes (48 cells, 100 mD, 220/180 bar, 30 days; no explicit NNC/EDITNNC).
- Validation: check_deck 38 slides / 108 stages: 0 errors / requests / structure / mesh / overflow; check_interactions
  9/9 groups (adds: words stay inside the drawing; benchmark why + comparisons). Changed slides inspected at full size.
  Evidence: work/ideation-challenge-v11-review/. Awaiting owner review.

## 2026-11-24 — version 12: simulator slide removed; the inputs slide (line, polyline, plane → workflows)
- Owner on v11: remove slide 7 (the simulator slide); show the input types — a fault as a line, a polyline and a plane
  given by points — and which workflows they match. Built separately as …/ideation-challenge-v12/; v11 frozen (sha256 OK).
  Output: C:\manipulation\ideation-presentation\Ideation-Challenge-v12.html (2248433 bytes). 33 main + 5 backups.
- Slide 7 removed; its scope sentence (our tools change grid and fault input, not rock/fluids/initial state/wells) moved
  to the proposal notes. New slide 8 "A fault comes in as a line, a polyline or a plane." (before the toolbox):
  line (stored trace, 2 points) and polyline (stored curved fault, 9 points) in plan on the teaching grid; plane (stored
  45° polygon, 4 corner points x, y, depth) in 3D. Mapping per the library's input forms (fieldbook adapt-grid, full-3d,
  slide-3d, stair-step): line/polyline (N,2) → 1 stair-step, 3 fit in plan; plane (N,3) → 2 full 3D, 3 fit 2.5D,
  5 fit then slide, 9 slide a 3D surface; faces (projected, fitted, or the deck's FAULTS) → 4 slide, 6 tilt, 7 zone,
  8 field deck. Chips link to the slides; examples link to graben / T-junction / relay / crossing. Facets, quad mesh,
  sticks, point cloud and read_shapefile in notes. Toolbox start bar and card 2 aligned with the input names.
- Validation: check_deck 38 slides / 110 stages, all clean; check_interactions 10/10 (adds inputs → workflow links).
  Evidence: work/ideation-challenge-v12-review/. Awaiting owner review.

## 2026-11-24 — version 13: slide 4 deforms the grid; input labels from slide 11 on
- Owner on v12: add to slide 4 an animation showing that CPGs can be deformed to represent complex geological features;
  from slide 11 on, say what kind of input fault each slide has (a label is enough).
- Built separately as …/ideation-challenge-v13/; v12 frozen (sha256 OK). Output: Ideation-Challenge-v13.html (2252537 bytes).
- Slide 4: fourth stage (loop) morphs the base grid into three library-computed networks stored in cases.json —
  graben3, tee3, cross3 — with their fault faces, depth ×2 (labelled), "computed by the library · shown later";
  new card "Deformed, not rebuilt". Frames between are interpolated (footer and notes say so).
- Input labels (INPUT chip in the category row) on w1, w2, w3, w6, w4, zone, w5, w9, wcg, wct, wcr, wcx, w8, nnc,
  nnc-detail; counts from the stored inputs (line 2 points; plane 4 corner points; graben 2 lines × 2 points; tee
  polylines 9 + 3; relay 3 each; crossing 9 + 2 + 2; faces + 60° / 20 m / 100 m; the deck's own FAULTS F1, 8 faces).
- Validation: check_deck 38 slides / 111 stages all clean (new rules: input label on every workflow slide; slide 4 ends
  in the loop); check_interactions 10/10. Loop frames inspected (graben, T-junction, crossing). Awaiting owner review.

## 2026-11-24 — version 14: toolbox recap removed (it repeated slide 9)
- Owner: "slide 24 and 9 are pretty much the same, why?" — the v10.2 storyboard planned the map to open the toolbox and
  return as a recap with slide links; built, the recap differed only by small badges. Owner chose: remove.
- Built separately as …/ideation-challenge-v14/; v13 frozen (sha256 OK). Output: Ideation-Challenge-v14.html (2248642 bytes).
  32 main slides + 5 backups. Slide 9's cards (and the deliver "8") now link to the slide demonstrating each workflow;
  the calls backup hangs under slide 9. Crossing faults → evidence divider directly ("That is the whole toolbox. But
  pictures are not proof.").
- Validation: check_deck 37 slides / 110 stages all clean (recap absent; every toolbox card links); check_interactions
  10/10. Awaiting owner review.

## 2026-11-24 — version 15: slide 7 shows what we proposed (the pitch's chain)
- Owner: "what we proposed, should we add this?" Sources: study/05-problems-index.md (pitch deliverables), diagrams
  fig02 (stair → morph → proposed 3-D operator), fig03 (grid-independent parameterization), fig06 (E1–E8, "for the
  paper"). Recommendation accepted: upgrade slide 7 with deliverable 1 only; E1–E8 and the report stay out (paper /
  assimilation experiments, mostly not run). Owner: not yet checked against the original pitch → footer says so.
- Built separately as …/ideation-challenge-v15/; v14 frozen (sha256 OK). Output: Ideation-Challenge-v15.html (2252449 bytes).
- Slide 7 "We proposed a chain from fault parameters to a simulator deck.": chain 1 fault parameters → 2 geometric
  object (→ slide 8) → 3 grid operator (→ slide 9) → 4 simulator deck (→ slide 25) + simulate · check (→ slide 26),
  with Apply / Export / Simulate·Check underlines; slide numbers computed from the running order. Stage 2: the pitch's
  eight parameters folded — position (location, strike, length), dip (dip, dip side), throw (throw, taper at the tip),
  sealing → MULTFLT, a separate control. Stage 3: then data assimilation. Notes carry the source and mapping.
- Validation: check_deck 37 slides / 110 stages all clean (new rule: chain links, fold, paraphrase marked);
  check_interactions 10/10. Awaiting owner review.


## 2026-11-24 — version 16: tilt in section with "what is a fold", direct titles, answer slide removed
- Owner: slide 15 not established (animation ≈ slide 14, fold unexplained); slide 25 needs a direct title; slide 26:
  "we compute NNCs and Flow builds them as predicted (no need to output them)" — if true; slide 27: what is open, what
  does it accomplish, remove? Explained; owner chose **remove**.
- Verified before claiming: benchmark pairs + contact areas come from cpg2unstructured topology (via fieldbook
  zslide.process → contacts); they matched the independent overlap answer pair for pair in all 10 cases, area error
  ≤ 1.1e-13 m²; Flow positive NNC pairs matched; no NNC/EDITNNC written. Transmissibility = independent calculation
  (not the library). Writer patch still open (faults_text appends FAULTDIM). Dip/zone on main (v0.4.0-8-g48dd1ec).
- Built separately as …/ideation-challenge-v16/; v15 frozen (sha256 OK). Output: Ideation-Challenge-v16.html (2283147 bytes).
- Slide 15 "Tilting sets the dip you ask for — without folding a cell.": true-scale section of the teaching grid;
  input → 60° (hanging wall one block, footwall fades 100 m) → naive edit at 30° (only F's pillars, lesson 31 B):
  folded cells drawn red, check_validity 16 folded columns → dip_grid 30°: neighbours move over 245 m, 0 folded.
  Schematic "what is a fold" card. New library results w6n/w6d in export_cases.py. Removed "15° refused · 30° passes"
  (from lesson 32's tilted-bedding grid; on the teaching grid 15° passes).
- Slide 25: "We hand back new grid and fault files for the model and simulator." Slide 26: "We compute the fault
  connections — and Flow builds exactly those." (+ "computed by our libraries", scope line "tested cases, OPM Flow
  only"). Answer slide + nav "Answer" removed; open items moved to the benchmark notes. 31 main + 5 backups.
- Validation: check_deck 36 slides / 108 stages all clean (new rules: answer absent, scope line, open items in notes,
  tilt section + fold card, one-line workflow titles); check_interactions 11/11 (new: naive fold red, library none).
  Awaiting owner review.

## SESSION RESUME — 2026-11-26T14:23:39+00:00
- Owner: "resume code dev ideation challenge presentation for the one on delivered". Current = v16
  (C:\manipulation\ideation-presentation\Ideation-Challenge-v16.html; source tno-presentations/content/ideation-challenge-v16/),
  31 main + 5 backups, 108 stages clean, 11/11 interactions. v1–v15 frozen. Phase 1-skeleton, workflow-step build.
  Next: owner feedback on v16 → v17 built separately (v16 frozen).
