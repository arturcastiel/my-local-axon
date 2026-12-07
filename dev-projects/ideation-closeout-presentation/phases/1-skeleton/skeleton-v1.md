# Close-out deck — FaultGeometry (Ideation Challenge 2026) — skeleton v1

**Meeting:** close-out with the Ideation Challenge committee, 1 December 2026, on site, smaller group.
**Asked for:** about 10 slides; a critical look at execution and way of working, realized impact, potential impact,
user groups, technical maturity, route to the next TRL, positive and critical reflections, recommendations for IC2027.
**Structure:** the whiteboard (1 overview · 2 why · 3 execution · 4–6 library · 7–8 case studies · 9 impact and
reflection · 10 next step). 10 content slides + title. Planned length: about 15 minutes + discussion.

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

## 1 · Project overview: what we proposed, what we did

**Headline:** *We proposed three deliverables; two are working software and results, the third is a paper draft.*

| Proposed (pitch) | Delivered | Status |
|---|---|---|
| D1 grid-independent fault parameterization | three open libraries (cpg2unstructured, fault-projections, cpg-fault-fieldbook): a fault given as a line, polyline or plane is placed in a fixed corner-point grid; position, dip and throw can be changed; zones confine a change; nine documented workflows | done |
| D2 data-assimilation workflow (ES-MDA) | ERT/ES-MDA loop with two fault operators (staircase vs moved grid) run on synthetic CO₂ models: 23 one-layer cases; 28 runs on a three-sand model (11 200 member grids, all valid) | done on synthetic models |
| D3 report | paper draft v4, *Moving faults inside fixed corner-point grids for ensemble data assimilation: dip, throw and the limits set by model error*; LUPRA for the GDN community planned | draft [to confirm: submission plan, LUPRA date] |
| Experiments E1–E8 | E1 (operator continuity) and the dip/throw experiments in the paper; others (CCS leakage, geothermal, field model) not run | partly [to confirm mapping with Sławek] |

**Visual:** the pitch's chain (fault parameters → geometric object → grid operator → simulator deck), with a tick
on each link that was delivered (from v16, slide 8).
**Answers:** realized impact (what exists now).

---

## 2 · Why we did it

**Headline:** *Faults are uncertain, but a simulation grid pins them in place, so data assimilation could not move them.*

- Fault position, dip and throw are interpreted from seismic data and are uncertain. In a corner-point grid a fault
  lies on fixed pillars, so changing it means rebuilding the grid or drawing a staircase.
- Data assimilation therefore updates rock properties around a fault, never the fault itself.
- This matters where faults control the answer: CO₂ containment, gas production forecasts, pressure on faults.

**Visual:** v16 slide 2 ("What if the fault is not where our model puts it?") plus the staircase picture (slide 13).
**Answers:** potential impact (the problem it addresses).

---

## 3 · Project execution

**Headline:** *Two tracks ran in parallel: libraries, and a data-assimilation study on synthetic cases that used them.*

**Diagram (as on the whiteboard):**
`library development → outcome → data assimilation` beside `synthetic case studies / testing: CO₂, gas`, with arrows
to slides 4–6 and 7–8.

- **Roles:** Artur (geometry, libraries, OPM) and Sławek (ES-MDA, ERT, case studies).
- **Way of working:** shared open repositories with tests and CI, a documented fieldbook (lessons and workflows),
  results studied in problem cards (33 cards, prioritized).
- **Effort and timeline:** [to confirm: months, hours, compute].

**Answers:** project execution, way of working.

---

## 4 · Library (1/3): what it is

**Headline:** *Three open libraries turn a fault description into a valid simulation grid and fault file.*

**Stack figure (fig05):** cpg2unstructured (grid topology) → fault-projections (operators: project, fit, tilt,
slide, zones) → cpg-fault-fieldbook (workflows, lessons, documentation).
- **Input:** a line, a polyline or a plane.
- **Output:** new grid and fault include files for OPM Flow.
**Source:** v16 slides 9–11; fault-z-slide log (releases).

---

## 5 · Library (2/3): what it does

**Headline:** *Nine workflows (represent, move, confine) combine to handle real fault networks.*

**Visual:** the v16 animations, one per verb:
- fit the pillars (position);
- tilt (dip without folding a cell);
- slide (throw along the intended fault only);
- confine with a zone;
- then the combinations: graben, T-junction, relay ramp, crossing faults.

**Answers:** technical maturity (what the tool can already do).

---

## 6 · Library (3/3): is it right?

**Headline:** *The grids are checked, and OPM Flow builds exactly the connections we compute.*

- **Validity:** every grid passes validity checks.
- **Flow benchmark:** 10 cases; every fault connection matched pair for pair; contact-area error ≤ 1.1 × 10⁻¹³ m²;
  transmissibility matches an independent calculation to a relative error ≤ 4.8 × 10⁻⁷.
- **Quality:** tests, CI, documentation built strictly.
- **Limits (honest):**
  - commercial ECLIPSE acceptance not yet verified;
  - fault tips, branches and blind faults are not covered by the benchmark;
  - one writer issue is open (FAULTDIM in the fault file).

**Visual:** v16 slides 30–31.
**Answers:** technical maturity, realized impact.

---

## 7 · Case study 1: one-layer CO₂ model

**Headline:** *Data assimilation moves the fault; the set-up, more than the operator, limited what it learned.*

- **Model:** CO₂ injection into a 99 × 99 × 1 synthetic model, gas-saturation and pressure data.
- **Runs:** 23 ES-MDA cases (100 members); the fault's centre, strike, length and multiplier are updated.
- **Findings:**
  - posteriors were over-confident (44 of 92 truth–parameter pairs inside the 90 % range, against 83 expected);
  - one prior excluded the sealed truth;
  - the staircase and the moved grid gave similar posteriors.
- **Sweeps:** with the moved grid, the misfit is 31–49 % smoother along the fault position, but only without the one
  observation point on the fault.

**Visual:** prior → posterior fault traces (Sławek's figure) [to confirm which].
**Owner of this slide:** Sławek [to confirm].

---

## 8 · Case study 2: three-sand CO₂ model, with dip and throw

**Headline:** *With dip and throw in the loop, all 11 200 member grids were valid, and model error limited the answer.*

- **Runs:** 28 ES-MDA runs; 11 200 member grids, all valid.
- **Throw:** the data identified mainly whether the throw exceeds the 10 m shale between two sands. Where it settled
  above that depended on the prior (14.4–15.1 m vs 11.6–12.7 m).
- **Strike:** it ended about 10° from the truth.
- **Cause:** model error from the coarse vertical resolution. A correlated model-error covariance halved the evidence
  against the truth.

**Visual:** throw posterior against prior, with the 10 m threshold marked (paper figure) [to confirm].
**"Gas" on the whiteboard:** [to confirm: a separate gas-field case, or the gas-saturation data of these CO₂ models?
If a gas-field case exists, it takes this slide and the three-sand model moves into slide 7.]

---

## 9 · Potential impact and reflection

**Headline:** *Promising: the software is ready for wider use, and the data-assimilation value is shown on synthetic
models only.*

**Left: impact, users, maturity**
- **Potential impact:**
  - fault geometry becomes an updatable uncertainty in history matching;
  - containment and leakage questions for CO₂ storage;
  - gas field forecasts;
  - geothermal doublets near faults;
  - pressure on faults (induced seismicity).
- **User groups (candidates):** subsurface modellers using OPM Flow or ECLIPSE decks; data-assimilation teams
  (ERT/ES-MDA); GDN projects; the OPM community (open source).
- **Maturity [to agree with Sławek]:**
  - libraries ≈ TRL 4: validated on synthetic grids and with OPM Flow; real-field geometry tried (Norne);
  - data-assimilation workflow ≈ TRL 3: proof of concept on synthetic models.

**Right: reflection on the process**
- **Worked:**
  - complementary expertise (geometry and software, data assimilation);
  - open, tested, documented code from the start;
  - fast iterations;
  - a sharper research question: model error matters more than the fault operator.
- **Critical:**
  - the data-assimilation set-up issues were found late (prior support, over-confident posteriors);
  - only synthetic models;
  - late integration between the tracks (the study used an older library copy);
  - compute and data access;
  - scope grew (dip, throw) faster than the time;
  - no external user involved yet.

**Answers:** potential impact, user groups, technical maturity, positive and critical reflections, realized impact.

---

## 10 · Next step: science and software

**Headline:** *Next: from faults to fractures in the science, and from prototype to a supported tool in the software.*

- **Science:**
  - associate faults with fractures (the damage zone);
  - project fracture networks, not only faults;
  - data assimilation on a realistic multi-layer model with model error treated explicitly;
  - applications: CO₂ leakage past a fault, a geothermal doublet, pressure on faults.
- **Software:**
  - release fault-projections v0.5.0;
  - package the ERT forward job;
  - upstream the fault-file fix;
  - check acceptance by ECLIPSE;
  - integrate with OPM workflows.
- **Route to the next TRL (TRL 5):** validate on a field-like model with realistic data, together with a user project.
  - **Partners:** internal GDN projects and the OPM team; external OPM community and operators [candidates, to confirm].
- **Recommendations for IC2027 [proposals, to agree]:**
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
| realized impact | 1, 6, 9 |
| promising enough for a follow-up with partners? | 9, 10 |
| potential impact | 2, 9 |
| user groups | 9 |
| technical maturity | 5, 6, 9 |
| perspective to the next TRL | 10 |
| positive and critical reflections | 9 |
| recommendations for IC2027 | 10 |

## Open questions for Artur (and Sławek)

1. Whiteboard "CO₂, gas": is there a separate gas-field case, or is it the gas-saturation data of the CO₂ models?
2. TRL levels (≈4 libraries, ≈3 data-assimilation workflow): agree?
3. Effort and timeline to show on slide 3 (months, hours, compute).
4. Paper: submission plan? LUPRA date?
5. Who presents which slides (Artur 1–6, Sławek 7–8, both 9–10)?
6. Format: reuse the ideation deck's engine and animations (same look), or a plain TNO slide template?
