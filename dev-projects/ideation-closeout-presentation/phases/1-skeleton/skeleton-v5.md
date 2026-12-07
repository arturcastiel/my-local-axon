# Close-out deck — FaultGeometry (Ideation Challenge 2026) — skeleton v5

**Meeting:** close-out with the Ideation Challenge committee, 1 December 2026, on site, smaller group.
**Asked for:** about 10 slides; a critical look at execution and way of working, realized impact, potential impact,
user groups, technical maturity, route to the next TRL, positive and critical reflections, recommendations for IC2027.

**Order (owner, v4):**
- 1–2 project overview (proposed, done);
- 3 project tasks, motivated by the synthetic case;
- 4–6 the library: why it is needed, how it was developed, all workflows;
- 7–8 synthetic cases, CO₂ injection and geothermal, presented by Sławek;
- 9 potential impact and reflections, with the TRL;
- 10 next steps.

About 15 minutes + discussion.

**Rules for this deck**
- **The story in one line:** *we can now move a fault inside a fixed simulation grid, so data assimilation can update
  where the fault is; the libraries are ready for wider use, the data-assimilation use is a proof of concept on
  synthetic cases, and the next step is fractures.*
- **Headline = the claim:** every title is a full sentence the committee can repeat. The body is the evidence:
  one figure or one table.
- **Sources:** numbers come from the study notes, the paper draft, the benchmark or the libraries; anything not yet
  confirmed is marked **[to confirm]**. Slides 7–8 are Sławek's: drafted from his material, for him to correct.

---

## 0 · Title

**FaultGeometry — moving faults inside fixed simulation grids, so data assimilation can update them**
Ideation Challenge 2026 · close-out · Artur Castiel Reis de Souza, Sławomir Szklarz · 1 December 2026.

---

## 1 · Project overview (1/2): what we proposed

**Headline:** *We proposed to make fault geometry something data assimilation can update.*

- **The pitch's chain:** fault parameters → geometric object → grid operator → simulator deck → simulate and check.
- **Deliverables:**
  - D1: a grid-independent fault parameterization;
  - D2: a data-assimilation workflow (ES-MDA) that uses it;
  - D3: a report.
- **Experiments E1–E8 in one line:** compare the fault operators, add dip and throw, test the data's worth, then try
  applications (CO₂ storage, geothermal).

**Visual:** the chain as five boxes, deliverables under the links they cover (from v16 slide 8).

---

## 2 · Project overview (2/2): what we have done

**Headline:** *Two deliverables are working software and results; the third is a paper draft.*

| Proposed | Done | Status |
|---|---|---|
| D1 fault parameterization | two open libraries, cpg2unstructured and fault-projections: a fault given as a line, polyline or plane is placed in a fixed corner-point grid; its position, dip and throw can be changed; zones confine a change. A guide, cpg-fault-fieldbook, documents the nine workflows and how to use them | done |
| D2 data-assimilation workflow | ERT/ES-MDA loop with the fault operator in the forward model; synthetic CO₂ injection cases; geothermal synthetic case | done on synthetic cases [geothermal: to confirm with Sławek] |
| D3 report | paper draft v4, *Moving faults inside fixed corner-point grids for ensemble data assimilation: dip, throw and the limits set by model error*; LUPRA for the GDN community planned | draft [to confirm: submission, LUPRA date] |
| E1–E8 | operator comparison, dip and throw done; field model not run | partly [to confirm] |

**Visual:** the chain of slide 1 again, each link ticked or open.
**Answers:** realized impact.

---

## 3 · Project tasks, and why: the synthetic case

**Headline:** *In the synthetic CO₂ case the fault's position is uncertain, but the grid pins it, so we split the
work into four tasks.*

**Left half: the motivation, shown on the case**
- **The model:** a 99 × 99 × 1 grid of 14 m cells, a CO₂ injector and a producer, one fault about 850 m long that
  partly separates the plume.
- **The uncertainty:** the fault's centre, strike and length are uncertain. The prior ensemble draws 200 faults
  (picture: the prior traces over the map).
- **The problem:** in a corner-point grid each member's fault becomes a staircase of cell faces; it cannot slide
  smoothly or carry dip or throw. Data assimilation can update the rock around the fault, not the fault.

**Right half: the tasks**, each with an arrow to the slides that show it
1. **Library development:** Artur (slides 4–6).
2. **Data-assimilation workflow:** the fault operator in the ES-MDA forward model (ERT). Sławek.
3. **Synthetic case studies:** CO₂ injection, geothermal (slides 7–8). Sławek, with Artur.
4. **Report and knowledge sharing:** the paper draft, the LUPRA. Both.

- **Way of working:** shared open repositories with tests and CI, a guide of documented workflows, and results
  studied in prioritized problem cards.
- **Effort and timeline:** [to confirm].

**Answers:** project execution, way of working, potential impact (the problem).

---

## 4 · Library (1/3): why a library is needed

**Headline:** *Data assimilation needs hundreds of valid grids per iteration, each with the fault moved, so the move
must be automatic, repeatable and checked.*

- **The scale:** one ES-MDA run updates 100 members over 4 iterations, so 400 grids with a moved fault. The
  three-sand study made 11 200 member grids.
- **Why existing routes fail:**
  - rebuilding the grid by hand per member is impossible;
  - the staircase cannot move smoothly and cannot carry dip or throw;
  - re-gridding changes the cells, so members cannot be compared.
- **What a library must guarantee:**
  - the same cells for every member;
  - a valid grid every time: no folded cells, checked automatically;
  - fault connections the simulator accepts;
  - a call that fits in a forward model.

**Visual:** one fault, three members: staircase vs moved grid (v16 slides 13–16); the 400-grids arithmetic as a
small counter.
**Answers:** potential impact (why it matters), technical maturity (requirements).

---

## 5 · Library (2/3): how we developed it

**Headline:** *Two open libraries do the work, a guide shows how to use them, and OPM Flow confirms the result.*

- **The two libraries:**
  - cpg2unstructured: the grid's topology;
  - fault-projections: the operators, i.e. project, fit, tilt (dip), slide (throw) and zones.
- **The guide:** cpg-fault-fieldbook, the nine workflows step by step, with lessons and examples. It is not a library:
  it shows how to use the two.
- **Built to be used:** open repositories, versioned releases, tests and CI, a strictly built documentation.
- **Verified against the simulator** (Flow benchmark, 10 cases):
  - every fault connection matched pair for pair;
  - contact-area error ≤ 1.1 × 10⁻¹³ m²;
  - transmissibility within 4.8 × 10⁻⁷ relative of an independent calculation.
- **Limits:**
  - ECLIPSE acceptance not verified;
  - fault tips, branches and blind faults lie outside the benchmark;
  - one fault-file writer issue is open (FAULTDIM).

**Visual:** the two libraries with the guide beside them (fig05), then the "Flow builds exactly those" panel
(v16 slides 30–31).
**Answers:** technical maturity, realized impact.

---

## 6 · Library (3/3): all workflows

**Headline:** *Nine workflows on one grid: keep the grid, or move pillars and corners to set position, dip and throw.*

- **Visual:** the fieldbook figure *The workflows at a glance* (one synthetic grid of 16 × 8 × 6 cells, the grids the
  calls return):
  1. stair-step;
  2. full 3D;
  3. pillars moved onto the trace, then tilted into the plane;
  4. slide 20 m;
  5. slide with pillar shift, 60°;
  6. dip 60°;
  7. zone;
  8. the field-deck wrapper;
  9. 3D slide.
- **Caption:** the chooser in two questions: should the grid's geometry change, and what should move?
- **Combinations (one line):** graben, T-junction, relay ramp and crossing faults with the same tools (v16 slides 23–26).

**Source:** cpg-fault-fieldbook/docs/assets/workflows/at-a-glance.png (and chooser.png).
**Answers:** technical maturity.

---

## 7 · Synthetic case 1: CO₂ injection (presented by Sławek)

**Headline [draft, for Sławek]:** *Data assimilation moves the fault in a CO₂ injection case; model error, more than
the fault operator, limits what the data reveal.*

- **One-layer model:** 23 ES-MDA cases updating the fault's centre, strike, length and multiplier from gas saturation
  or pressure data.
  - posteriors were over-confident (44 of 92 truth–parameter pairs inside the 90 % range, 83 expected);
  - the staircase and the moved grid gave similar posteriors;
  - the moved grid made the misfit 31–49 % smoother along the fault position, but only without the observation
    point on the fault.
- **Three-sand model, dip and throw:** 28 runs, 11 200 member grids, all valid.
  - The data identified mainly whether the throw exceeds the 10 m shale.
  - The strike ended about 10° from the truth.
  - The cause is model error from the coarse vertical resolution.

**Visual:** prior → posterior fault traces; throw posterior against the 10 m threshold [Sławek's figures].
**Source:** study notes 03–04, paper draft v4 [Sławek to confirm and update].

---

## 8 · Synthetic case 2: geothermal (presented by Sławek)

**Headline:** [Sławek].
**Frame:**
- **Set-up:** a doublet near a fault (model, grid, wells, which fault parameters are updated);
- **Data:** which observations, e.g. temperature or pressure;
- **Results:** what the fault update changes, e.g. the thermal breakthrough time;
- **What it shows for the method:** one line.

**Visual:** [Sławek].
**Note:** our study notes (October) list this case as planned (problem card C2: "geothermal doublet near a fault,
Dutch Rotliegend style"). The results are Sławek's; nothing on this slide is drafted beyond the frame.

---

## 9 · Potential impact and reflections

**Headline:** *Promising: the libraries are ready for wider use (TRL 4); using them in data assimilation is a proof of
concept on synthetic cases (TRL 3).*

**Left: impact, users, maturity**
- **Potential impact:**
  - fault geometry becomes an updatable uncertainty in history matching;
  - CO₂ containment and leakage past faults;
  - geothermal doublets near faults;
  - gas field forecasts;
  - pressure on faults (induced seismicity).
- **User groups (candidates):** modellers who build OPM Flow or ECLIPSE decks; data-assimilation teams (ERT/ES-MDA);
  GDN projects (CO₂ storage, geothermal); the OPM community.
- **Maturity:** the TRL table below, in one line each.

**Right: reflection on the process**
- **Worked:**
  - complementary expertise: geometry and software, data assimilation;
  - open, tested, documented code from the start;
  - fast iterations;
  - a sharper research question: model error matters more than the fault operator.
- **Critical:**
  - data-assimilation set-up issues were found late (prior support, over-confident posteriors);
  - synthetic cases only;
  - late integration between the tracks (the study ran on an older library copy);
  - compute and data access;
  - the scope grew (dip, throw) faster than the time;
  - no external user involved yet.

**Answers:** potential impact, user groups, technical maturity, positive and critical reflections, realized impact.

### TRL assessment (proposal; EU Horizon TRL scale)

TRL 3 = experimental proof of concept · TRL 4 = validated in the lab · TRL 5 = validated in a relevant environment ·
TRL 6 = demonstrated in a relevant environment.

| Component | TRL now | Evidence for it | What is missing for the next level |
|---|---|---|---|
| **Libraries** (cpg2unstructured, fault-projections) | **4**: validated in the lab | versioned releases, tests and CI; every grid checked for validity; OPM Flow builds exactly the computed fault connections (10 benchmark cases); used inside 11 200 data-assimilation members without an invalid grid; a real field grid (Norne) tried | **5**: run end to end on 2–3 field decks (Norne, Drogon, a TNO project model), accepted by OPM Flow and ECLIPSE, by a user outside the team |
| **Guide** (cpg-fault-fieldbook) | not rated: documentation | nine workflows with lessons and examples | kept in step with each library release |
| **Fault position in data assimilation** (operator in the ES-MDA loop) | **3**: proof of concept | runs on synthetic CO₂ injection (one-layer, three-sand) [and geothermal] cases; shows what the data can and cannot identify; not packaged | **4**: a packaged forward job (ERT); a reproducible benchmark with the set-up fixed (prior support, calibrated posteriors, repeated seeds). **5**: a realistic multi-layer model with realistic data and model error treated explicitly |
| **The idea as a whole** | **3** | as above: the weakest link sets the level | a follow-up aimed at TRL 5 needs a field-like model and a user project |

**Why not higher:**
- **Libraries:** no outside user has run them yet, ECLIPSE is unverified, and the field-deck use stops at a trial.
- **Data assimilation:** only synthetic truths, made with the same simulator and a known model error.

**Why not lower:**
- **Libraries:** they are independently verified against the target simulator, not just demonstrated.
- **Data assimilation:** it ran end to end at scale, with all 11 200 grids valid.

---

## 10 · Next steps: science and software development

**Headline:** *Next: from faults to fractures and real fields in the science, and from prototype to a supported tool
in the software.*

**Science** (owner's six points; sub-bullets proposed)
1. **Associate faults with fractures (the damage zone).**
   - Model the damage zone as part of the fault: its width, and fracture intensity or permeability falling with
     distance from the fault core.
   - Update the damage zone together with the fault's position, dip and throw in data assimilation.
2. **Project fractures, not only faults (fracture networks).**
   - Apply the same projection operators to many discrete fractures in the corner-point grid.
   - Carry their connectivity into the flow model: fault connections, or an equivalent fracture permeability.
3. **Which data best constrain the fault, and how to design well tests for it.**
   - A data-worth study: saturation, pressure, interference and tracer data against position, dip, throw and sealing.
     Our cases already show that well pressures barely see the fault, and that one observation point on the fault
     dominates the misfit.
   - Well-test and monitoring designs that make the fault identifiable, chosen before the data are acquired.
4. **Apply it to a real field case.**
   - First open field models (Norne, Drogon), then a TNO project field (CO₂ storage or geothermal) with real data.
   - Treat model error explicitly: our synthetic results show it limits the answer more than the fault operator does.
5. **Field development workflows.**
   - Well placement and spacing under fault-geometry uncertainty, e.g. a geothermal doublet near a fault.
   - Containment and pressure assessments: CO₂ leakage past a fault, pressure on faults for induced seismicity.
6. **Publications.**
   - Submit the paper (draft v4) [journal to choose].
   - A software paper for the two libraries and the guide.
   - Conference papers on the case studies [venues to choose]; the LUPRA for the GDN community.

**Software development** (proposed)
- **Releases and maintenance:**
  - release fault-projections v0.5.0;
  - versioned releases with a changelog;
  - keep the guide in step with each release.
- **Data-assimilation integration:**
  - package the forward job for ERT;
  - export geometry diagnostics as ERT output;
  - make sure no member is lost silently.
- **Simulator interoperability:**
  - fix the fault-file writer (FAULTDIM);
  - an ECLIPSE acceptance test;
  - a closer fit with OPM's own tools.
- **Scope:**
  - fault tips, branches and blind faults;
  - fracture objects, for science points 1–2.
- **Users:**
  - a worked field example in the guide;
  - one onboarding session for a GDN team;
  - feedback from a first outside user.

**Route to TRL 5** (proposed)
- **Libraries 4 → 5:** two or three field decks, run end to end by a user outside the team, accepted by OPM Flow and
  ECLIPSE.
- **Data assimilation 3 → 4 → 5:**
  - a packaged forward job and a reproducible benchmark with the set-up fixed;
  - then a field-like model with realistic data.
- **Partners [candidates, to confirm]:**
  - internal: GDN projects (CO₂ storage, geothermal), the OPM team;
  - external: the OPM community, operators, a university group for the science points.
- **Funding routes [to discuss]:** an internal follow-up project, a joint industry project, or a national or European
  call.

**Recommendations for IC2027** (proposed)
- **Compute and data:** agree access at kick-off, e.g. cluster time and shared folders.
- **Users:** a mid-term check with a prospective user, to fix the use case early.
- **Integration:** plan time to bring parallel tracks together, e.g. one shared code version from the first month.
- **Sharing:** an interim LUPRA or demo halfway, not only at the end.
- **Keep:** open source, tests and documented workflows from day one.

**Layout note:** this is more than one slide holds. Options:
- keep the six science points on slide 10 and put software, the TRL route and IC2027 in its speaker notes or a backup;
- or split it into 10a (science) and 10b (software, route to TRL 5, IC2027).

**Answers:** follow-up, next TRL, partners, IC2027 recommendations.

---

## Coverage: what the committee asked, and where it is answered

| E-mail asks | Slides |
|---|---|
| critical look at project execution, way of working | 3, 9 |
| realized impact | 2, 5, 9 |
| promising enough for a follow-up with partners? | 9, 10 |
| potential impact | 3, 4, 9 |
| user groups | 9 |
| technical maturity | 5, 6, 9 (TRL table) |
| perspective to the next TRL | 9 (table), 10 |
| positive and critical reflections | 9 |
| recommendations for IC2027 | 10 |

## Open questions

1. Slide 8: the geothermal case is Sławek's. What exists, and which figure?
2. TRL proposal (libraries 4, data assimilation 3, overall 3): agree, after the table above?
3. Effort and timeline for slide 3.
4. Paper submission plan and LUPRA date.
5. Format: the ideation deck's engine and animations, or a plain TNO template?
6. Slide 10: split into 10a/10b, or keep science only on the slide?
