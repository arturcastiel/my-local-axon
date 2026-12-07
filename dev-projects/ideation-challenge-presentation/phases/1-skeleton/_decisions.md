# Decisions (ADRs) — 1-skeleton

| # | Decision | Why | Status |
|---|---|---|---|
| D-1 | Engine = v25 pattern (Reveal 1280×720, fragments as stages, `data-animation` + `sync()` render, motion toggle M, KaTeX, inline fonts) in a NEW authoring source + single-file packer | owner asked "based on v25" and "slide.js"; v25 has no source on disk | proposed |
| D-2 | Workflow pictures are computed by the real libraries on the fieldbook synthetic grid and exported to `models.js`; motion between computed endpoints is illustration | "never fabricate"; same grid as the fieldbook figures | proposed |
| D-3 | Organising spine = the fieldbook chooser: an interactive hub slide + a mini-chooser on every workflow slide | "everything organised based on the workflows" | superseded by ADR-006 |
| D-4 | Visual grammar of call chains reuses the fieldbook flowchart legend (start / data / call / gate / decision / result / refused / note) | the audience can open the fieldbook and see the same shapes | proposed |
| D-5 | Part 2 (DA) = reserved, empty frames + suggestions only | owner: "leave space so Sławek adds the data assimilation" | proposed |

## ADR-006 · Organize the next deck by capability, then composition

**Date:** 2026-11-19  ·  **Phase:** 1-skeleton

### Context
The owner likes the v3 animations but wants the presentation organized around
individual capabilities first, followed by examples that combine them into
workflows. The data-assimilation contribution must retain its own space.

### Decision
Use a feature-first storyboard for the next deck version: explain the
projection, zoning, grid fitting, dip, throw, and field-validation capabilities
before the composed workflows. Preserve the existing animations, keep v3
unchanged, and leave the Part 2 slides as generic reserved frames for Sławomir.
The detailed order is a proposal in `skeleton-v3-feature-first.md`.

### Alternatives
Keep the workflow-first v3 order; or turn the first half into an exhaustive
function/API reference.

### Consequences
The audience learns the operations before seeing them composed, while the
existing animated evidence remains reusable. The next deck version needs a
reframed capability map and section transitions. This draft records the
storyboard only; no v3 source or deck was changed.

---

## ADR-007 · Blend project results with live demonstrations in v5

**Date:** 2026-11-19 · **Phase:** 1-skeleton

### Context
The owner asked for a more polished, stronger story in a new v5, and clarified
the emphasis as a mixture of project results and live demonstrations.

### Decision
Keep ADR-006's capability-first structure, but give it a project argument:
project question and delivered toolkit → representation without mesh changes →
geometry controls → progressively harder combinations → file and simulator
evidence → delivery audit and limits → an explicit data-assimilation handoff.
Move the technical input/output explanation after the demonstrations. Use the
animated nine-workflow atlas as a delivery recap, not a second introduction.

Retain all existing drawing definitions, animation endpoints and computed data.
Keep v4 unchanged. Add presenter notes explaining what each case proves and
where a switch to a different test input occurs. The closing repeats the
take-home result instead of ending on a generic thank-you.

### Evidence boundary
The geometry/file checks, Norne checks and small OPM Flow benchmark are distinct
pieces of evidence. Do not imply that they validate every field model. Part 2
remains Sławomir's reserved contribution; neither the delivery audit nor the
conceptual handoff claims demonstrated assimilation performance.

### Consequences
V5 has a clearer reason for each demonstration, fewer implementation details
before the first example, and a sharper separation between delivered geometry
tools, measured evidence, open limitations and the next speaker's contribution.
The detailed DA method and results remain unfilled.

---

## ADR-008 — Review several v6 skeletons before implementation

**Date:** 2026-11-19 · **Phase:** 1-skeleton · **Status:** approved by owner ("execute now")

### Context
The owner requested several better-organized skeletons, an earlier proposal and
summary, a proposal-to-delivery audit, explicit COORD/ZCORN/FAULTS and ECLIPSE/OPM
integration, and evaluation by the actual AXON HR Team before building v6.

### Advisory recommendation
Three alternatives were independently reviewed: project-verdict-first,
keyword-contract-first, and hypothesis-journey-first. All four seats preferred
the first but identified concrete defects. Refined candidate D adds exact
opening copy, source-labelled proposal paraphrase, artifact/evidence/status map,
source-checked keyword placement, separate file/Norne/Flow evidence, case labels,
timed routes, animation reuse map and proposed/unassigned owner gates.

The second sealed round independently returned four votes for D and four 10/10
scores under the unchanged ten-criterion skeleton-readiness rubric. Preserve
the first-round objections and final empirical reservations; scores do not
certify a talk, commercial simulator or research outcome.

### Boundaries
This supersedes ADR-007's placement of **all** interface information after the
demonstrations: v6 shows a concise destination early and
retain technical wiring/proof later. Capability-first teaching and animation
preservation remain. DA frames stay empty. ECLIPSE execution is untested.
Owner approval granted on 2026-11-19. Implement in separate v6 source/HTML;
preserve v5 and the reviewed skeleton/ballot artifacts.

### Evidence
`skeleton-v6-alternatives.md`, `skeleton-v6-recommended.md`,
`skeleton-v6-hr-review.md`, eight ballots under `v6-hr/`, and checked HR audit
`2026-11-19T135038Z-evaluate-63b597e5`.

---

## ADR-009 — Implement approved D as a separate v6, with a retained appendix

**Date:** 2026-11-19 · **Phase:** 1-skeleton · **Status:** implemented, awaiting owner review

The owner approved execution of ADR-008's candidate D. V6 has 31 main frames
and six appendix frames. The original proposal/summary/delivery/contract now
lead; capability-first teaching remains; separate file, Norne and small OPM
evidence closes Part 1 before the reserved DA handoff.

Keep stable workflow ids and all prior scientific animation definitions/data.
Use a file-proof alias to hold the original read-back endpoint; show the recorded
Norne figure separately. Advanced scenes remain accessible from closing and
appendix navigation. Main/short-route timing remains a plan, not a rehearsal.

The benchmark report is snapshotted without recomputation. Build-time contact
pair equality supports the displayed match; keyword placement follows the actual
tested generator. A deck copy's active references change; the original master
does not. ECLIPSE execution, writer fix, release and source/rehearsal gaps remain
explicit. No DA method or results invented.

All 163 stages were checked and visually reviewed; an isolated fit-side-panel
overflow was repaired and all eight affected stages rechecked. Six interaction
groups pass. Source/output and consolidated evidence are recorded in `_meta.md`
and `04-log.md`. V5 is fingerprint-verified unchanged.

---

## ADR-010 — Lead v7 with the Challenge and a recurring hypothesis question

**Date:** 2026-11-19 · **Phase:** 1-skeleton · **Status:** implemented, awaiting owner review

Owner feedback on v6: remove slide 22 (Norne) and slide 24 (deck wiring);
introduce the Ideation Challenge and motivation before the proposal; consolidate
the opening, call Part 1 mesh parametrization, and provide a well-defined summary.
Follow-up: "I think we are missing some story telling."

Implement separately as v7; preserve v6. The five-slide opening is title,
Challenge/motivation, proposal, explicit Summary, animated grid definitions.
Remove the separate delivered map and simulator-contract introduction rather
than layering more introductory explanation onto them. Keyword definitions
remain in the animated primer; technical file details remain in appendix A5.
Remove Norne/deck wiring outright, including their links and downstream claims.

The recurring question is: **what if the fault is not where our model puts it?**
A visibly conceptual alternative-location sketch establishes uncertainty and the
obstacle: moving a line is not a model update. The proposal answers with mesh
parametrization. The summary defines represent → build → check. Section
transitions motivate geometry changes, combinations and proof. Files lead
directly to Flow and the delivery audit; Part 2 inherits "which fault fits the
data?" Closing returns to making the hypothesis a model input.

The question connects explicitly labelled cases; it must not imply a continuous
simulation or fabricated application result. Mesh parametrization is the owner's
Part 1 framing of proposed D1 grid-independent fault parameterization, not a
verbatim pitch quotation or a general-purpose mesher claim. DA remains reserved.
Prior HR readiness scores apply to the reviewed v6 skeleton, not this revision.

V7 delivered as 28 main + six appendix frames. All 149 stages pass Chromium
layout/structure/link/mesh-invariant/offline checks and were visually reviewed.
Six interaction groups pass, including the direct Files → Flow → Audit route.
Original scientific definitions/data/exporter and v6 fingerprints preserved.
No independent built-deck review, rehearsal or PowerPoint verification claimed.

---

## ADR-011 — Teach the grid contract before controls; distinguish target, angle, throw and mask

**Date:** 2026-11-19 · **Phase:** 1-skeleton · **Status:** implemented, awaiting owner review

Owner accepted v7's storytelling and requested clearer foundations and control
semantics. Implement separately as v8; preserve v7 and the Challenge-led opening,
proposal, explicit Summary and reserved DA section.

Slide 5 defines corner-point geometry through straight pillars and eight corner
depths per cell. Then explain named FAULTS faces/MULTFLT, regular versus NNC
connections, and the simulator's additional physical data, initial state and
controls. Naming a fault does not seal it. The benchmark's NNCs are generated by
Flow from exported geometry, not explicit NNC/EDITNNC input; explicit input in
other models supplies cell pairs and connection transmissibility. This early
conceptual lesson is separate from the later recorded simulator proof.

Teach fitting as a coordinate-target control and dip as an angle-target control.
Both change pillar geometry; surface fitting can tilt straight pillars without
being an exact-angle prescription. Keep this comparison visible on the dip
slide, with an explicit connecting hook. They can be alternatives or deliberately
composed, rather than automatically required consecutive operations.

Define throw through physical vertical layer offset, not pillar manipulation.
Then introduce zone selection as a confinement mask, not a fault type, directly
before local-zone/dip composition. Selection alone changes no mesh geometry.
Retain technical COORD/ZCORN/FAULTS ledgers and existing scientific animations.

V8 has 31 main + six appendix frames. All 163 stages pass Chromium checks and
were visually reviewed on 14 sheets; seven interaction groups pass. The original
scientific animation prefix, data, benchmark snapshot and exporter remain
byte-identical; all v7 source/output fingerprints pass. Norne/deck wiring remain
removed; no new simulation or DA results are claimed. Prior HR scores certify
only the reviewed v6 skeleton, not this revision. Timing, rehearsal, PowerPoint,
other-browser and ECLIPSE execution limitations remain explicit.

---

## ADR-012 — Keep apply/export/simulate/check wholly in our Part 1 workflow

**Date:** 2026-11-19 · **Phase:** 1-skeleton · **Status:** implemented, awaiting owner review

Owner clarified that applying the fault, exporting model files, simulation and
checking results belong to our workflow. Observation-driven parameter updating
belongs to the separate DA contribution.

Implement separately as v9, preserving v8. Replace slide 26's mixed geometry/DA
interface with four staged Part 1 steps. Remove its DA update box and return loop.
Slide 27 introduces only updating fault parameters from observations; preserve
the three empty DA slots. The workflow is conceptual: the libraries write files,
active references change in a runnable copy, and a simulator supplies the response.
No automatic pipeline, new simulator run or assimilation result is implied.

Only these two slide sources change. All six changed stages pass Chromium checks
and full-size visual review; eight interaction groups pass. Verify the remaining
35 slide sources, scientific runtime/data/exporter and original CSS unchanged;
additional styles are scoped to slide 26. Inherit verified v8 full-stage evidence
without claiming a full v9 rerun. Preserve existing scientific and review limits.

---

## ADR-013 — Two halves by topic; true workflow map; fault words; mixes in the main story; 2.5D views

**Date:** 2026-11-24 · **Phase:** 1-skeleton · **Status:** implemented as v10 (owner: "implement it now"), awaiting owner review

Owner feedback on storyboard v10.1:
- No paper/report in this deck (more budget will be requested later) — no report, manuscript or deliverable codes.
- No person-labelled section ("Sławek part" is unprofessional): the second half is titled **Data assimilation** only.
  Authors stay on the cover. Data-assimilation examples start in that half.
- Everything we have now stays in the first half. Backups hang vertically under their parent slide; nothing of
  ours follows the data-assimilation half.
- v9 slide 35 (nine workflows) must reflect the real workflows; the confinement zone is **its own category**, not a
  "no-move" workflow. Rebuilt as the toolbox map: Represent (1, 2) · Move (3, 6, 4, 5, 9) · Confine (7: select, or
  confine 4–6) → Deliver (8). It opens the toolbox, lights up at each chapter and closes it as the recap.
  (The fieldbook chooser files 7 under "no geometry change"; aligning that figure is an optional follow-up.)
- Mixed-technique examples belong in the main story: zone + tilt, fit/tilt + slide, graben, T-junction, relay ramp,
  crossing faults; slide-a-3D-surface sits directly under fit/tilt + slide.
- A quick animated vocabulary slide (trace, surface, dip, hanging wall/footwall, throw, slip, tip) with a word sheet
  below it mapping our verbs to library calls. Throw is the parameter; slip is defined, not used interchangeably.
- 2.5D views: the stair-step staircase through all six layers, and deformation stage 2 (pillars tilt into a dipping
  plane, tops/bases up to 72 m apart). Both drawn from stored library results (g0 + faces; w3s1/w3s2).

First half 22:20 (short route 20:55 skipping 13 and 23) in the provisional 25-minute envelope. Seven open
decisions listed in storyboard-v10.2.html. Claims boundary unchanged.
