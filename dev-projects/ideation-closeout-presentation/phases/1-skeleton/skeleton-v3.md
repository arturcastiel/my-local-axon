# Close-out deck — FaultGeometry (Ideation Challenge 2026) — skeleton v3

**Meeting:** close-out with the Ideation Challenge committee, 1 December 2026, on site, smaller group.
**Asked for:** about 10 slides; a critical look at execution and way of working, realized impact, potential impact,
user groups, technical maturity, route to the next TRL, positive and critical reflections, recommendations for IC2027.
**Structure (owner, v2):** 1–2 project overview (proposed, done) · 3 project tasks, motivated by the synthetic case ·
4–6 the library, told through its workflows · 7–8 case studies · 9 potential impact, reflection and process ·
10 next step: development in science and software. 10 content slides + title; about 15 minutes + discussion.

**Rules for this deck**
- **The story in one line:** *we can now move a fault inside a fixed simulation grid, so data assimilation can update
  where the fault is; the software is ready for wider use, the scientific value is shown on synthetic models only, and
  the next step is fractures.*
- **Headline = the claim:** every title is a full sentence the committee can repeat. The body is the evidence:
  one figure or one table, no walls of bullets.
- **Sources:** numbers come from the study notes, the paper draft, the benchmark or the libraries. Anything not yet
  confirmed is marked **[to confirm]**.
- **Reuse:** animations and figures come from the results deck (Ideation-Challenge-v16) where they carry the point.

---

## 0 · Title

**FaultGeometry — moving faults inside fixed simulation grids, so data assimilation can update them**
Ideation Challenge 2026 · close-out · Artur Castiel Reis de Souza, Sławomir Szklarz · 1 December 2026.

---

## 1 · Project overview (1/2): what we proposed

**Headline:** *We proposed to make fault geometry something data assimilation can update.*

- **The pitch's chain** (v16 slide 8): fault parameters → geometric object → grid operator → simulator deck →
  simulate and check.
- **The three deliverables:**
  - D1: a grid-independent fault parameterization;
  - D2: a data-assimilation workflow (ES-MDA) that uses it;
  - D3: a report.
- **The planned experiments E1–E8 in one line:** compare the fault operators, add dip and throw, test the data's
  worth, then try applications (CO₂ storage, geothermal).

**Visual:** the chain as five boxes, the deliverables named under the links they cover.
**Answers:** the starting point for the evaluation.

---

## 2 · Project overview (2/2): what we have done

**Headline:** *Two deliverables are working software and results; the third is a paper draft.*

| Proposed | Done | Status |
|---|---|---|
| D1 fault parameterization | two open libraries (cpg2unstructured, fault-projections): a fault given as a line, polyline or plane, placed in a fixed corner-point grid; position, dip and throw changeable; zones confine a change. A guide, cpg-fault-fieldbook, documents the nine workflows and how to use them | done |
| D2 data-assimilation workflow | ERT/ES-MDA loop with two fault operators (staircase vs moved grid) on synthetic CO₂ models: 23 one-layer cases; 28 runs on a three-sand model (11 200 member grids, all valid) | done on synthetic models |
| D3 report | paper draft v4, *Moving faults inside fixed corner-point grids for ensemble data assimilation: dip, throw and the limits set by model error*; LUPRA for the GDN community planned | draft [to confirm: submission, LUPRA date] |
| E1–E8 | operator comparison, dip and throw done (paper); CCS leakage, geothermal and a field model not run | partly [to confirm mapping] |

**Visual:** the chain of slide 1 again, each link ticked or open.
**Answers:** realized impact.

---

## 3 · Project tasks, and why: the synthetic case

**Headline:** *In the synthetic CO₂ case the fault's position is uncertain, but the grid pins it, so we split the
work into four tasks.*

**The motivation, shown on the case** (left half):
- **The model:** CO₂TESTMODEL, 99 × 99 × 1 cells of 14 m; a CO₂ injector and a producer; one fault west of the
  injector, about 850 m long, that partly separates the plume.
- **The uncertainty:** its centre, strike and length are uncertain. The prior ensemble draws 200 faults (picture:
  the prior traces over the map).
- **The problem:** in a corner-point grid each member's fault becomes a staircase of cell faces; it cannot slide
  smoothly, and it cannot carry dip or throw.
- **The consequence:** data assimilation can update the rock around the fault, not the fault.

**The tasks** (right half; arrows to the slides that show them):
1. **Library:** represent, move and confine a fault in a fixed grid (slides 4–6). Artur.
2. **Data-assimilation workflow:** put the fault operator in the ES-MDA forward model (ERT). Sławek.
3. **Synthetic case studies and testing:** one-layer and three-sand CO₂ models [and gas, to confirm] (slides 7–8).
   Sławek, Artur.
4. **Report and knowledge sharing:** paper draft, LUPRA. Both.

- **Way of working:** shared open repositories with tests and CI, a guide (the fieldbook) of documented workflows, and the
  results studied in 33 prioritized problem cards.
- **Effort and timeline:** [to confirm].

**Answers:** project execution, way of working, potential impact (the problem it addresses).

---

## 4 · Library, through the workflows (1/3): represent

**Headline:** *Two open libraries turn a fault description into a valid grid and fault file; a guide shows the workflows and how to use them.*

- **Two libraries** (fig05): cpg2unstructured (the grid's topology) → fault-projections (the operators: project,
  fit, tilt, slide, zones).
- **A guide for use:** cpg-fault-fieldbook, the nine workflows step by step, with lessons and examples. It is not a
  third library: it shows how to use the two.
- **Represent:**
  - a fault comes in as a line, a polyline or a plane (v16 slide 9);
  - it is projected onto the grid as named cell faces (v16 slides 6, 12–14);
  - with the grid kept, it becomes the staircase of slide 3.
- **Output:** new grid and fault include files for OPM Flow (v16 slides 28–29).

**Visual:** the two libraries with the guide beside them, then the "fault comes in as…" and staircase animations.

---

## 5 · Library, through the workflows (2/3): move and confine

**Headline:** *Fitting, tilting and sliding move the fault itself (position, dip, throw), and a zone limits where
they act.*

**Animations (v16), one per verb:**
- **Fit the pillars:** the grid follows the fault in plan and in depth (slide 16).
- **Tilt:** sets the dip you ask for without folding a cell. A naive 30° edit folds 16 columns; the library folds
  none (slide 17).
- **Slide:** sets the throw, only along the intended fault (slide 18).
- **Zone:** decides where a move may act (slide 19).

**Answers:** technical maturity (what the tool already does).

---

## 6 · Library, through the workflows (3/3): combine, and verify

**Headline:** *The workflows combine for real fault networks, and OPM Flow builds exactly the connections we compute.*

- **Combine:** graben, T-junction, relay ramp and crossing faults with the same tools (v16 slides 23–26).
- **Verify:**
  - every grid passes validity checks;
  - Flow benchmark, 10 cases: every fault connection matched pair for pair, contact-area error ≤ 1.1 × 10⁻¹³ m²;
  - transmissibility matches an independent calculation to ≤ 4.8 × 10⁻⁷ relative;
  - tests, CI and a strictly built documentation.
- **Limits:**
  - ECLIPSE acceptance not verified;
  - tips, branches and blind faults are outside the benchmark;
  - one fault-file writer issue is open (FAULTDIM).

**Answers:** technical maturity, realized impact.

---

## 7 · Case study 1: one-layer CO₂ model

**Headline:** *Data assimilation moves the fault; the set-up, more than the operator, limited what it learned.*

- **Runs:** 23 ES-MDA cases, 100 members each. Updated: the fault's centre, strike, length and multiplier.
  Observed: gas saturation or pressure.
- **Findings:**
  - posteriors over-confident: 44 of 92 truth–parameter pairs inside the 90 % range, against 83 expected;
  - one prior excluded the sealed truth;
  - staircase and moved grid gave similar posteriors.
- **Sweeps:** with the moved grid the misfit is 31–49 % smoother along the fault position, but only without the one
  observation point on the fault.

**Visual:** prior → posterior fault traces [Sławek's figure, to confirm].
**Presented by:** Sławek [to confirm].

---

## 8 · Case study 2: three-sand CO₂ model, with dip and throw

**Headline:** *With dip and throw in the loop, all 11 200 member grids were valid, and model error limited the answer.*

- **Runs:** 28 ES-MDA runs; 11 200 member grids, all valid.
- **Throw:** the data identified mainly whether the throw exceeds the 10 m shale between two sands. Where it settled
  above that depended on the prior (14.4–15.1 m vs 11.6–12.7 m).
- **Strike:** it ended about 10° from the truth.
- **Cause:** model error from the coarse vertical resolution. A correlated model-error covariance halved the
  evidence against the truth.

**Visual:** throw posterior against prior, with the 10 m threshold [paper figure, to confirm].
**"Gas" on the whiteboard:** [to confirm: a separate gas-field case would take this slide or be added to 7].

---

## 9 · Potential impact, reflection and process

**Headline:** *Promising: the software is ready for wider use, and the data-assimilation value is shown on synthetic
models only.*

**Left: impact and maturity**
- **Potential impact:**
  - fault geometry becomes an updatable uncertainty in history matching;
  - CO₂ containment and leakage past faults;
  - gas field forecasts;
  - geothermal doublets near faults;
  - pressure on faults (induced seismicity).
- **User groups (candidates):** modellers using OPM Flow or ECLIPSE decks; data-assimilation teams (ERT/ES-MDA); GDN
  projects; the OPM community.
- **Maturity [to agree]:**
  - libraries ≈ TRL 4: validated on synthetic grids and with OPM Flow; real-field geometry tried (Norne);
  - data-assimilation workflow ≈ TRL 3: proof of concept on synthetic models.

**Right: reflection on the process**
- **Worked:**
  - complementary expertise;
  - open, tested, documented code from the start;
  - fast iterations;
  - a sharper research question: model error matters more than the fault operator.
- **Critical:**
  - data-assimilation set-up issues found late (prior support, over-confident posteriors);
  - only synthetic models;
  - late integration between the tracks (the study used an older library copy);
  - compute and data access;
  - scope grew (dip, throw) faster than the time;
  - no external user involved yet.

**Answers:** potential impact, user groups, technical maturity, positive and critical reflections, realized impact.

---

## 10 · Next step: development in science and in software

**Headline:** *Next: from faults to fractures in the science, and from prototype to a supported tool in the software.*

- **Science:**
  - associate faults with fractures (the damage zone);
  - project fracture networks, not only faults;
  - data assimilation on a realistic multi-layer model, with model error treated explicitly;
  - applications: CO₂ leakage past a fault, a geothermal doublet, pressure on faults.
- **Software development:**
  - release fault-projections v0.5.0;
  - package the ERT forward job;
  - upstream the fault-file fix;
  - check acceptance by ECLIPSE;
  - integrate with OPM workflows.
- **Route to TRL 5:** validate on a field-like model with realistic data, together with a user project.
  - **Partners:** GDN projects and the OPM team internally; the OPM community and operators externally
    [candidates, to confirm].
- **Recommendations for IC2027 [proposals]:**
  - agree compute and data access at kick-off;
  - hold a mid-term check with a prospective user;
  - plan the integration time between parallel tracks;
  - keep the open-source and documented-lessons approach.

**Answers:** follow-up, next TRL, partners, IC2027 recommendations.

---

## Coverage: what the committee asked, and where it is answered

| E-mail asks | Slides |
|---|---|
| critical look at project execution, way of working | 3, 9 |
| realized impact | 2, 6, 9 |
| promising enough for a follow-up with partners? | 9, 10 |
| potential impact | 3, 9 |
| user groups | 9 |
| technical maturity | 5, 6, 9 |
| perspective to the next TRL | 10 |
| positive and critical reflections | 9 |
| recommendations for IC2027 | 10 |

## Open questions

1. "CO₂, gas" on the whiteboard: a separate gas-field case, or the gas-saturation data of the CO₂ models?
2. TRL levels (≈4 libraries, ≈3 data-assimilation workflow): agree?
3. Effort and timeline for slide 3.
4. Paper submission plan and LUPRA date.
5. Who presents which slides (Artur 1–6, Sławek 7–8, both 9–10)?
6. Format: the ideation deck's engine and animations, or a plain TNO template?
