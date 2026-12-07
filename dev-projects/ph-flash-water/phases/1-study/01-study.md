# Study — Water in the compositional flash (Henry's law + fugacity) for OPM
Updated: 2026-11-25  ·  Iterations: 1  ·  AXON: 8/10  ·  User: 10/10  ·  Phase 1 complete

## Goal
Write a methodology for adding water to OPM's compositional flash that is complete enough to implement in opm-common
directly. Water means an aqueous phase of H₂O with dissolved CO₂, CH₄, N₂ and H₂, in pure water or NaCl brine, and
water vapour in the gas and oil phases. Both flashes are covered: the isothermal P–T flash (PTFlash) and the
isenthalpic P–H flash (PHFlash). The owner's route is Henry's law for the gases in water and fugacity for water in the
other phases; it is compared fairly with the full-EOS (Søreide–Whitson) and γ–φ (Spycher–Pruess / Duan–Sun) routes,
and the choice is justified. Every step is written out and every open question answered. This project is the basis
of the later OPM implementation project.

## Priorities
1. A complete, sourced equation set for the φ–Henry model: Henry constants k_H(T) (IAPWS G7-04 Eq. 3), the pressure
   correction (v̄^∞), salting-out, water fugacity in the aqueous phase, water–gas k_ij for Peng–Robinson.
2. A three-phase flash algorithm that fits PTFlash: explicit aqueous stability test, augmented free-water
   Rachford–Rice, two-/three-phase switching, phase labelling, derivatives.
3. Thermal consistency for PHFlash: aqueous enthalpy on OPM's ideal-gas datum (IF97 water shift, heat of solution
   from ∂ln k_H/∂T, pressure term), the boiling corner and aqueous dry-out.
4. A Python reference prototype that reproduces published solubility and water-content data, cross-checked against
   OPM's `Brine_CO2`, `Brine_H2` and the `iapws` package.
5. The OPM implementation spec (classes, data, input keywords, tests, PR sequence) and an animated deck in the
   PH-Flash v34 style.
6. (Owner, at the gate) Study how DARTS does it: the open-DARTS `dartsflash` code (hybrid-EoS, Ziabakhsh-Ganji & Kooi
   aqueous model, Jager water, free-water flash, P–H flash) — read the code, not only the papers.

## Constraints
- No invented numbers: every value traceable to a source (paper, table, page) or to a prototype computation that
  cites its inputs; anything unverified is marked UNVERIFIED.
- Basis decks (codebase `basis/`, v30–v36) are read-only; the new deck follows v36's neutral attribution of the
  WinProp runs and reuses only the PH-Flash v34 theme.
- OPM: read-only reference clone `opm-common-master` (30fa09d); the July checkout is untouched; nothing is pushed to
  OPM from this project.
- Range: 0–200 °C, 1–700 bar, 0–6 mol/kg NaCl. Four-phase (VLLA with a CO₂-rich liquid) and hydrates out of scope.
- OPM reads ECLIPSE input: the input design must say how it relates to GASWAT and CO2STORE.
- Gates close only with Artur's sign-off.

## Tech Stack
- OPM opm-common (C++17, header templates, DenseAd automatic differentiation): `PTFlash`, `PHFlash`,
  `MixtureEnthalpy`, `RachfordRice`, `CubicEOS`/`CubicEOSParams`, `GenericOilGasWaterFluidSystem`,
  `HenryIapws`, `Brine_CO2`, `Brine_H2`, `H2O` (IAPWS-IF97), `ComponentCp`.
- opm-simulators `flowexp_comp` (`FlowExpCompProblem<NumComp, EnableWater>`): water today is an immiscible phase.
- Prototype: Python (numpy/scipy), cross-checks with `iapws`, CoolProp, OPM's `co2brinepvt`, optionally PHREEQC
  and open-DARTS `dartsflash` (the published hybrid-EoS code).
- Deck: the PH-Flash v34 Reveal.js theme and animation engine (tno-presentations).

## Key Concepts
- **OPM today**: no water in the compositional flash. `GenericOilGasWaterFluidSystem` has `waterCompIdx = -1`,
  `numMisciblePhases = 2`; water is a separate black-oil phase. `PTFlash.hpp:755` "//todo: take care of water!".
  Water pieces exist on the black-oil side only (CO2STORE, H2STORE).
- **φ–Henry model**: f_i^aq = x_i γ_i H_i(T, p) for gases; f_w^aq = x_w a_w p_sat φ_sat exp(v_w(p − p_sat)/RT)
  for water; Peng–Robinson with water for gas and oil. Aqueous ln φ independent of aqueous composition → explicit
  stability test, cheap K-values.
- **Closest published template**: the hybrid-EoS flash of Wapperom, Heringer, Nichita & Voskov (2026, DARTS):
  PR + Henry (Ziabakhsh-Ganji & Kooi / Akinfiev–Diamond) + Jager water; stability, split, P–H/P–S, derivatives.
- **Three-phase split**: augmented free-water Rachford–Rice (Heringer et al. 2025) as a convex minimisation in a
  restricted domain; Lapene et al. (2010) monotone form for the free-water case; switch to two-phase solvers when a
  phase vanishes; test converged phases, not only the feed.
- **Enthalpy**: h̄_i^aq = h_i^ig(T) − RT² ∂ln(γ_i H_i)/∂T; heat of solution −23 → +5 kJ/mol (CO₂, 0 → 200 °C);
  IF97 water shifted to the ideal-gas datum (liquid at 25 °C ≈ −44.0 kJ/mol).
- **Alternatives**: Søreide–Whitson needs phase-dependent k_ij and a water alpha (OPM's `CubicEOSParams` is phase-blind);
  γ–φ is the most accurate for CO₂–brine (Spycher–Pruess 8.9 % vs SW 17–18 %) but per gas, weak for mixtures.
- **ECLIPSE**: GASWAT = SW-type; CO2STORE = Spycher–Pruess; no Henry option. OPM parses GASWAT only as GAS+WATER.

## Open Questions
1. Water activity in the aqueous phase: Raoult with salt (osmotic) correction, Spycher's K₀ form, or Jager's model?
2. Henry constant: IAPWS G7-04 Eq. 3 + Krichevsky–Kasarnovsky, or Akinfiev–Diamond k_H(T, p) as in ZGK/DARTS?
   Is Krichevsky–Ilinskaya needed at high CO₂ solubility?
3. v̄^∞(T) for CH₄, N₂, H₂ (only CO₂ is sourced: Garcia 2001, Spycher 2003).
4. Salting-out per gas: Setschenow (log₁₀ or ln), Bakker 2003, Duan-type Pitzer λ/ξ, Li 2018 (H₂),
   Weisenberger–Schumpe; salt-free or salt-inclusive mole-fraction basis.
5. H₂ parameters: DARTS's are placeholders; candidates Li 2018 (in OPM), Torín-Ollarves & Trusler 2021, Chabab 2020.
6. Water–gas k_ij in Peng–Robinson for gas/oil (SW non-aqueous Table 5 vs DARTS 0.19014/0.32547/0.47893; H₂?).
7. Flash structure in OPM: a third miscible phase in PTFlash, or an aqueous side-model feeding an augmented RR;
   how the derivative layout (`NewtonJacobian`, `numFlashUnknowns`) changes.
8. PHFlash: boiling corner and dry-out (β-combination of two P–T states), dT/dH, Cp of the aqueous phase.
9. Fix or report: `HenryIapws.hpp` computes K_D·p_sat, not k_H (4–9 % low at 200 °C); Michaelides a00 sign
   conflict (−9633.6 in `Brine.hpp:169`, `BrineDynamic.hpp:207` vs +9633.6 in three others).
10. Input: new keywords for Henry data and salinity in a compositional deck, or reuse of CO2STORE/SALINITY/GASWAT?
11. Validation targets and error budgets per system (CO₂, CH₄, N₂, H₂; pure water and brine; water content of gas).
12. Primary sources still to read (paywalled): Li & Nghiem 1986, ZGK 2012, SW 1992, Wang et al. 2026,
    Akinfiev & Diamond 2003, Lapene 2010, Michelsen 1987, Spycher & Pruess 2010, Koschel 2006, Moncorgé 2022,
    Chabab 2020, Harvey 1996, Michaelides 1981, GEM manual, ECLIPSE Technical Description.

## Architecture Snapshot
(Populated in Phase 2 after codebase analysis.) First view in codebase `ref/opm-reference.md`.

## Sources
- basis: PH-Flash deck v30–v36 (`basis/`), outline `ref/basis-v34-outline.md`
- file: opm-common master 30fa09d — PTFlash, PHFlash, MixtureEnthalpy, GenericOilGasWaterFluidSystem, HenryIapws,
  Brine_H2, Brine_CO2, H2O (shadow index, 8 files); opm-simulators `flowexp_comp.hpp` (GitHub API)
- url/research: `lit/raw/01-henry.md`, `02-sw-eos-gamma-phi.md`, `03-three-phase-flash.md`, `04-thermal-data.md`;
  synthesis `lit/README.md`
