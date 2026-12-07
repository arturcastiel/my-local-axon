# FaultGeometry — Ideation Challenge 2026 close-out — skeleton v7

- **Meeting:** committee close-out, 1 December 2026, on site.
- **Length:** about 10 slides, 15 minutes + discussion.
- **Presenters:** Artur Castiel Reis de Souza (slides 1–6, 9–10), Sławomir Szklarz (slides 7–8).
- **Story in one line:** we can now move a fault inside a fixed simulation grid, so data assimilation can update where
  the fault is; the libraries are ready for wider use, the data-assimilation use is a proof of concept on synthetic
  cases, and the next step is fractures and real fields.
- **Marks:** [to confirm] = still to check; [Sławek] = his content.

---

## 0. Title

- FaultGeometry: moving faults inside fixed simulation grids, so data assimilation can update them
- Ideation Challenge 2026 · close-out · Artur Castiel Reis de Souza, Sławomir Szklarz · 1 December 2026

## 1. Project overview: what we proposed

**Message:** we proposed to make fault geometry something data assimilation can update.

- **The idea:** treat the fault's position, dip and throw as uncertain parameters, and update them from data.
- **The chain we proposed:**
  - fault parameters → geometric object → grid operator → simulator deck → simulate and check.
- **Deliverables:**
  - D1: a grid-independent fault parameterization;
  - D2: a data-assimilation workflow (ES-MDA) that uses it;
  - D3: a report.
- **Planned experiments (E1–E8):**
  - compare fault operators (staircase vs moved grid);
  - add dip and throw;
  - test which data inform the fault;
  - applications: CO₂ storage, geothermal.
- **Visual:** the chain as five boxes, deliverables under their links.

## 2. Project overview: what we have done

**Message:** two deliverables are working software and results; the third is a paper draft.

- **D1, fault parameterization: done.**
  - Two open libraries, cpg2unstructured and fault-projections:
    - a fault given as a line, a polyline or a plane;
    - placed in a fixed corner-point grid;
    - position, dip and throw changeable; zones confine a change.
  - A guide for use, cpg-fault-fieldbook: nine documented workflows.
- **D2, data-assimilation workflow: done on synthetic cases.**
  - ERT/ES-MDA loop with the fault operator in the forward model.
  - Synthetic CO₂ injection cases (one-layer, three-sand) and a geothermal case [Sławek, to confirm].
- **D3, report: draft.**
  - Paper draft v4: "Moving faults inside fixed corner-point grids for ensemble data assimilation: dip, throw and
    the limits set by model error" [submission plan to confirm].
  - LUPRA for the GDN community planned [date to confirm].
- **Experiments:** operator comparison, dip and throw done; field model not run [to confirm].
- **Visual:** the chain of slide 1, each link ticked or open.

## 3. Project tasks, motivated by the synthetic case

**Message:** in the synthetic case the fault's position is uncertain but the grid pins it, so we split the work into
four tasks.

- **Motivation, on the synthetic CO₂ case:**
  - 99 × 99 × 1 grid, 14 m cells; one CO₂ injector, one producer;
  - one fault, about 850 m long, partly separating the plume;
  - its centre, strike and length are uncertain: the prior draws 200 faults;
  - in the grid each member's fault becomes a staircase of cell faces: it cannot slide smoothly or carry dip or throw;
  - so data assimilation updates the rock around the fault, not the fault.
- **Tasks:**
  1. Library development (Artur), slides 4–6.
  2. Data-assimilation workflow: the fault operator in the ES-MDA forward model (Sławek).
  3. Synthetic case studies: CO₂ injection, geothermal (Sławek, with Artur), slides 7–8.
  4. Report and knowledge sharing: paper draft, LUPRA (both).
- **Way of working:**
  - shared open repositories, tests and CI;
  - the guide with documented workflows;
  - results studied in prioritized problem cards.
- **Effort and timeline:** [to confirm: months, hours, compute].
- **Visual:** the case map with the 200 prior faults (left), the four tasks with arrows to their slides (right).

## 4. Library: why it is needed

**Message:** data assimilation needs hundreds of valid grids per iteration, each with the fault moved, so the move
must be automatic, repeatable and checked.

- **The scale:**
  - one ES-MDA run: 100 members × 4 iterations = 400 grids with a moved fault;
  - the three-sand study: 11 200 member grids.
- **Why existing routes fail:**
  - rebuilding the grid by hand per member is impossible;
  - the staircase cannot move smoothly and cannot carry dip or throw;
  - re-gridding changes the cells, so members cannot be compared.
- **What the library must guarantee:**
  - the same cells for every member;
  - a valid grid every time, with no folded cells, checked automatically;
  - fault connections the simulator accepts;
  - a call that fits in a forward model.
- **Visual:** one fault, three members: staircase vs moved grid.

## 5. Library: how we developed it

**Message:** two open libraries do the work, a guide shows how to use them, and OPM Flow confirms the result.

- **The two libraries:**
  - cpg2unstructured: the grid's topology;
  - fault-projections: the operators, i.e. project, fit, tilt (dip), slide (throw), zones.
- **The guide:** cpg-fault-fieldbook, the nine workflows step by step, with lessons and examples.
- **Built to be used:**
  - open repositories, versioned releases;
  - tests and CI;
  - strictly built documentation.
- **Verified against the simulator (Flow benchmark, 10 cases):**
  - every fault connection matched pair for pair;
  - contact-area error ≤ 1.1 × 10⁻¹³ m²;
  - transmissibility within 4.8 × 10⁻⁷ relative of an independent calculation.
- **Limits:**
  - ECLIPSE acceptance not verified;
  - fault tips, branches and blind faults not in the benchmark;
  - one fault-file writer issue open (FAULTDIM).
- **Visual:** the two libraries with the guide beside them; the "Flow builds exactly those" panel.

## 6. Library: all workflows

**Message:** nine workflows on one grid: keep the grid, or move pillars and corners to set position, dip and throw.

- **Keep the grid:**
  - 1 stair-step projection;
  - 2 full 3D projection;
  - 7 fault zones.
- **Move the grid:**
  - 3 pillars moved onto the trace, then tilted into the plane;
  - 4 slide (throw, corner depths only);
  - 5 slide with pillar shift;
  - 6 dip angle (pillar tops only);
  - 9 slide a 3D surface.
- **On a field deck:** 8 wraps any of them; the master deck is never rewritten.
- **Combinations:** graben, T-junction, relay ramp, crossing faults with the same tools.
- **Visual:** the at-a-glance figure; the chooser as the caption ("should the grid change? what should move?").

## 7. Synthetic case: CO₂ injection [Sławek]

**Message [draft for Sławek]:** data assimilation moves the fault in a CO₂ injection case; model error, more than the
fault operator, limits what the data reveal.

- **One-layer model:**
  - 23 ES-MDA cases: the fault's centre, strike, length and multiplier, updated from gas saturation or pressure;
  - posteriors over-confident: 44 of 92 truth–parameter pairs inside the 90 % range, against 83 expected;
  - staircase and moved grid gave similar posteriors;
  - the moved grid made the misfit 31–49 % smoother, but only without the observation point on the fault.
- **Three-sand model, dip and throw:**
  - 28 runs, 11 200 member grids, all valid;
  - the data identified mainly whether the throw exceeds the 10 m shale;
  - strike about 10° from the truth;
  - the cause: model error from the coarse vertical resolution.
- **Visual:** prior → posterior fault traces; throw posterior against the 10 m threshold [Sławek's figures].

## 8. Synthetic case: geothermal [Sławek]

**Message:** [Sławek].

- **Set-up:** a doublet near a fault; the model, grid and wells; which fault parameters are updated.
- **Data:** which observations (temperature, pressure).
- **Results:** what updating the fault changes (e.g. thermal breakthrough time).
- **What it shows for the method:** one line.
- **Visual:** [Sławek].

## 9. Potential impact and reflections

**Message:** promising: the libraries are ready for wider use (TRL 4); using them in data assimilation is a proof of
concept on synthetic cases (TRL 3).

- **Potential impact:**
  - fault geometry becomes an updatable uncertainty in history matching;
  - CO₂ containment and leakage past faults;
  - geothermal doublets near faults;
  - gas field forecasts;
  - pressure on faults (induced seismicity).
- **User groups (candidates):**
  - modellers who build OPM Flow or ECLIPSE decks;
  - data-assimilation teams (ERT/ES-MDA);
  - GDN projects (CO₂ storage, geothermal);
  - the OPM community.
- **Technical maturity (TRL, proposal):**
  - libraries: TRL 4, validated in the lab (checked against OPM Flow, 11 200 grids used without an invalid one, a
    real field grid tried);
  - fault position in data assimilation: TRL 3, proof of concept (synthetic cases, not packaged);
  - the idea overall: TRL 3 (the weakest part sets the level).
- **What worked:**
  - complementary expertise: geometry and software, data assimilation;
  - open, tested, documented code from the start;
  - fast iterations;
  - a sharper research question: model error matters more than the fault operator.
- **What was critical:**
  - data-assimilation set-up issues found late (prior support, over-confident posteriors);
  - synthetic cases only;
  - late integration between the tracks (the study ran on an older library copy);
  - compute and data access;
  - scope grew (dip, throw) faster than the time;
  - no external user involved yet.

## 10. Next steps

**Message:** from faults to fractures and real fields, with the software made ready for users.

1. **Associate faults with fractures (damage zone)**
   - the damage zone as part of the fault: its width, and fracture intensity or permeability falling with distance;
   - update it together with the fault's position, dip and throw.
2. **Project fractures, not only faults (fracture networks)**
   - the same projection operators applied to many discrete fractures;
   - their connectivity carried into the flow model.
3. **Which data constrain the fault**
   - saturation, pressure, interference and tracer data compared;
   - which parameter each data type can identify.
4. **Design of well tests**
   - tests and monitoring chosen before the data are acquired;
   - designed so that position, dip, throw and sealing become identifiable.
5. **Real field case application**
   - first the open field models, then a TNO field (CO₂ storage or geothermal) with real data;
   - model error treated explicitly.
6. **Field development workflows**
   - well placement and spacing under fault uncertainty (e.g. a geothermal doublet);
   - containment and pressure assessments.
7. **Induced seismicity risks**
   - pressure and stress on the updated fault: where it may slip;
   - the uncertainty of the fault's position, dip and throw carried into the risk.
8. **Publications**
   - the method and the case results;
   - the libraries as open software; the LUPRA.

- **Software development:**
  - release fault-projections v0.5.0; keep the guide in step;
  - package the forward job for ERT;
  - fix the fault-file writer (FAULTDIM); test ECLIPSE acceptance;
  - add fault tips, branches and blind faults, then fracture objects;
  - a worked field example in the guide; a first outside user.
- **Route to TRL 5:**
  - libraries: field decks run by a user outside the team, accepted by OPM Flow and ECLIPSE;
  - data assimilation: a packaged forward job and a reproducible benchmark (TRL 4), then a field-like model (TRL 5);
  - partners [candidates]:
    - internal: GDN projects, the OPM team;
    - external: the OPM community, operators, a university group.
- **Recommendations for IC2027:**
  - agree compute and data access at kick-off;
  - a mid-term check with a prospective user;
  - plan integration time between parallel tracks;
  - an interim LUPRA or demo halfway;
  - keep open source, tests and documented workflows from day one.

---

## Committee questions → slides

- critical look at execution, way of working → 3, 9
- realized impact → 2, 5, 9
- promising for a follow-up with partners → 9, 10
- potential impact → 3, 4, 9
- user groups → 9
- technical maturity → 5, 6, 9
- next TRL → 9, 10
- positive and critical reflections → 9
- recommendations for IC2027 → 10

## Open questions

- Slide 8: what does Sławek have for the geothermal case?
- TRL (libraries 4, data assimilation 3, overall 3): agree?
- Slide 3: effort and timeline?
- Paper submission plan; LUPRA date?
- Format: the ideation deck's look and animations, or a plain TNO template?
