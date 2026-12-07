# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/binarycoefficients/Brine_CO2.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/binarycoefficients/Brine_CO2.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: b1e6cbfffaca5ea104d14d4f4bf0d88627afbd16fabe82f617cb496fc49ab3d6

## Summary
CO2-brine mutual solubility: Spycher, Pruess & Ennis-King (2003), Spycher & Pruess (2005) with Duan & Sun (2003) activity coefficients (activityModel 1/2/3); also a Henry coefficient for CO2 in brine.

## Key Structures
calculateMoleFractions(T, pg, salinity, knownPhaseIdx, xlCO2, ygH2O, activityModel, extrapolate); mutualSolubilitySpycherPruess2005_; henry(T); fugacityCoefficientCO2/H2O.

## Dependencies
CO2 tables, H2O, Brine.

## Architecture Role
Black-oil CO2STORE (ECLIPSE-compatible) solubility - the gamma-phi reference already in OPM.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | Ready-made numerical reference for CO2-brine solubility to cross-check a new Henry/EOS aqueous model in proto/. Binary CO2-H2O only; activityModel 2 switches above 372.15 K. |