# Project: Water in the compositional flash (Henry's law + fugacity) for OPM
slug:            ph-flash-water
schema-version:  v4
status:          active
legacy:          false
phase:           2-literature
workflow-step:   build
branch:          main
codebase:        /home/arturcastiel/projects/ph-flash-water
parent:          (none)
sub-projects:    []
created:         2026-11-25
updated:         2026-11-25

## Working Context
- Goal: a methodology for adding water (aqueous phase: H2O + dissolved CO2, CH4, N2, H2; NaCl brine) to OPM's
  compositional P–T flash (PTFlash) and isenthalpic P–H flash (PHFlash), complete enough to implement in opm-common
  directly. Owner's route: Henry's law for the gases in water + fugacity for water in the gas/oil phases; compared
  against full-EOS (Søreide–Whitson) and γ–φ (Spycher–Pruess / Duan–Sun). This project is the basis for a later
  OPM implementation project.
- Basis: the PH-Flash deck (tno-sci-presentations), iterations v30–v36 copied read-only to codebase basis/;
  v34 = basis (most complete: 37 slides, 11,990 words); v35–v36 differ only by neutral attribution of the WinProp runs.
- Deliverables: (1) methodology document, (2) literature review with parameters, (3) Python reference prototype
  reproducing published solubility data, (4) OPM implementation spec (classes, data, tests, PR sequence),
  (5) animated deck in the PH-Flash v34 style.
- References: current opm-common master clone (read-only) /home/arturcastiel/projects/opm/opm-common-master
  (30fa09d, 2026-11-25, has PHFlash, MixtureEnthalpy); July checkout /home/arturcastiel/projects/opm/opm-common untouched.
- 2026-11-25: scaffolded; four literature reports in (codebase lit/); phase 1 gate passed (AXON 8, Artur 10).
  Phase 2-literature: DARTS code study (owner request) + primary PDFs (Artur downloads from lit/pdf/DOI-LIST.md).
  Template found: hybrid-EoS flash (Wapperom et al. 2026, DARTS) = PR + Henry + water model, with P–H and derivatives.
