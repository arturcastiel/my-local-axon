# GDN Publication project 2027 — answers (for Artur)

Sources: the study results, the close-out deck v20 (1 Dec 2026), the repositories (private on GitHub as of 4 Dec 2026). Journal figures: OpenAlex and Crossref (4 Dec
2026). Items in [brackets] are for you to check or fill.

---

**1. Main author** — Artur Castiel Reis de Souza

**2. Work relates to** — Geo-Energy

**3. Topic** — **CCS** (the test models are CO₂ injection; containment past faults is the application). Second choice,
if two are allowed: Heat (the geothermal case).

**4. Title** — a title that states the result:
*Moving faults inside fixed corner-point grids for ensemble data assimilation: dip, throw and the limits set by model error*
(the project title "FaultGeometry: moving faults inside fixed simulation grids, so data assimilation can update them" is
fine as a fallback).

**5. Intended journal** — Computational Geosciences (Springer)

**6. Co-authors** — Sławomir Szklarz (TNO); Eduardo Barros (TNO)

**7. Project on which work is based** — TNO Ideation Challenge 2026, project FaultGeometry ("Updating fault position in
data assimilation"). *(Not the co-author names: those go in 6.)*

**8. Status of publication** — Draft (25%)

**9. Hours needed** — 120 (writing 60 · figures, data and code archive with DOI, public repositories 20 · co-author review
and revision 20 · language edit and submission 10 · reserve for coaching feedback 10)

---

## 10. Strategic relevance for Topic (≈ 330 words)

Safe CO₂ storage depends on faults. Whether injected CO₂ stays in place, where the pressure front goes and whether a
fault may be reactivated all depend on where the fault is, how steep it is and how far it offsets the layers. These are
uncertain, yet in today's simulation models they are fixed: the grid decides where a fault can lie, so monitoring data
cannot correct it. History matching then adjusts rock properties instead, and the fault error is hidden in the wrong
parameters.

This article removes that obstacle. It shows how to move a fault — its map position, dip and throw — inside a fixed
corner-point grid, so that ensemble data assimilation can update the fault itself, and it tests this on synthetic CO₂
injection models with saturation data. It also states honestly what the data can and cannot reveal: model error, more
than the choice of method, limits what is learned about the fault.

Relevance for the CCS topic: storage permits and monitoring plans for Dutch storage sites in depleted gas fields and
aquifers require a demonstrated understanding of containment and of the uncertainty around faults. A model in which
faults are uncertain parameters, updated by monitoring data, supports exactly that: containment assessments,
monitoring design (which data identify the fault) and the conformance checks operators must make during injection.
[Link to the CCS roadmap item on containment / monitoring — name it here.]

Relevance for stakeholders: the method plugs into the open tools the community already uses — OPM Flow and ERT —
through libraries that will be public when the article is submitted, so regulators' advisors, operators and other
institutes can reproduce and use it. The same
approach serves geothermal doublets near faults and the assessment of pressure on faults for induced seismicity.

Strategic relevance for TNO and the GDN: TNO advises government on the subsurface and maintains fault interpretations
of the Dutch subsurface. This work links those interpretations to dynamic models and monitoring data, and positions the
GDN in model-based uncertainty quantification for CCS. It converts an Ideation Challenge 2026 result into a
peer-reviewed reference, the first step towards a follow-up project at a higher technology readiness level (real field
case, external users).

## 11. Scientific and societal impact (≈ 430 words)

**Novelty and contribution.** Ensemble data assimilation is routine for rock properties but rarely updates fault
geometry, because a corner-point grid fixes where faults can lie; re-gridding every member changes the cells and breaks
the ensemble. We place a fault inside a fixed corner-point grid by moving and tilting pillars (map position and dip) and
by changing corner depths (throw). Every ensemble member keeps the same cells, and every grid passes automatic validity
checks: in 28 ES-MDA runs, all 11 200 member grids were valid. We compare this "moved grid" with the common staircase
approach inside ES-MDA on two synthetic CO₂ injection models. The moved grid removes operator-made roughness from the
misfit (31–49 % lower total variation), but the main finding is a different one: model error from coarse vertical
resolution biases the fault strike by about 10° and lets the prior decide the throw once the data show it exceeds a
shale thickness. Posteriors were overconfident, and a correlated model-error covariance did not remove the bias. The
article therefore advances knowledge on two fronts: a verified, reproducible way to make fault geometry an
assimilation parameter, and quantified evidence of what limits its identification. Negative and ambiguous results are
reported, which the field needs.

**Quality and reproducibility.** The operations are implemented in tested, versioned libraries (cpg2unstructured
0.4.0, fault-projections 0.4.0) with a guide of worked examples (cpg-fault-fieldbook 0.5.0), to be made public under
GPL-3.0 with the submission. OPM Flow, run on the grids the
libraries write, builds exactly the fault connections the libraries predict in 10 benchmark cases. Data and scripts that
regenerate every figure will be archived with a DOI.

**Societal relevance.** Better-constrained faults mean better containment and pressure assessments for CO₂ storage,
better placement of geothermal doublets near faults and better inputs for induced-seismicity risk — all part of the
energy transition in the Netherlands. The article also tells practitioners which data are worth acquiring to identify a
fault.

**Journal and audience.** Computational Geosciences (Springer, since 1997) publishes numerical methods for the
subsurface, with reservoir simulation and data assimilation as its main topics — exactly this audience: reservoir and CO₂
storage modellers, data-assimilation researchers and simulator developers. Indicators: h-index 103 and 2-year mean
citedness 2.9 (OpenAlex, 2026); [Impact Factor and quartile from the journal page / JCR].

**Co-authors and collaborations.** Artur Castiel Reis de Souza (TNO, GDN): grid operations, software, OPM verification,
lead writing. Sławomir Szklarz (TNO): ensemble data assimilation (ES-MDA, ERT), design and runs of the assimilation
experiments. Eduardo Barros (TNO): reservoir simulation and data assimilation, review of method and results [confirm
roles]. The work builds on and feeds back into the open-source OPM and ERT communities.

## 12. Maturity and feasibility

The research is finished; no new analyses are needed. It was carried out in the TNO Ideation Challenge 2026 and its
results are complete:
- the method — placing a fault inside a fixed corner-point grid by moving and tilting pillars and changing corner depths —
  implemented in tested, versioned libraries (cpg2unstructured 0.4.0, fault-projections 0.4.0) with a guide of worked
  examples (cpg-fault-fieldbook 0.5.0);
- verification with OPM Flow: in 10 benchmark cases, the simulator builds exactly the fault connections the libraries
  predict;
- the numerical experiments: two synthetic CO₂ injection models, 28 ES-MDA runs (11 200 member grids, all valid),
  forward sweeps, sensitivity runs and a model-error analysis, with every figure and table produced by scripts.

The results were reviewed within the team and presented to the Ideation Challenge committee at the close-out
(1 December 2026); a LUPRA for the GDN community is planned. The repositories are private and will be made public with
the submission.

Writing has started (25 %): the structure, the figures and the main results are in place. What remains, within the hours
of question 9:
1. writing the text of the article around the existing figures and results;
2. archiving the input decks, observations, ensemble results and scripts on Zenodo with a DOI, and making the
   repositories public;
3. review by the co-authors and one revision round;
4. a language edit, the cover letter and submission; then the response to the journal's reviewers.

Writing team: three people — Artur Castiel Reis de Souza (lead author, most of the writing), Sławomir Szklarz
(data-assimilation sections, checks of the experiments) and Eduardo Barros (review). Submission is feasible within the
first half of 2027.

## 13. Links

The repositories are **private** today (checked 4 Dec 2026): the committee cannot open these links unless you make them
public or give access. Options: list them as "available on request / public at submission", or invite the reviewers.
- https://github.com/arturcastiel/cpg2python (cpg2unstructured, v0.4.0, GPL-3.0)
- https://github.com/arturcastiel/fault-projections (v0.4.0; no licence file yet)
- https://github.com/arturcastiel/cpg-fault-fieldbook (the guide with worked examples, v0.5.0, GPL-3.0)
- Ideation Challenge 2026 close-out presentation (1 Dec 2026): available on request [or a SharePoint link]

**14.** Yes (after reading the rules in the e-mail).
