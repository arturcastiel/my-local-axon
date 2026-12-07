# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/binarycoefficients/HenryIapws.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/binarycoefficients/HenryIapws.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: 3904caef827076d9a030fa4850160ac0cb4eadbf0380c09080dd2b5abf946d82

## Summary
henryIAPWS(E,F,G,H,T): IAPWS 2004 guideline form ln(K_D) with c_i, d_i, q constants; returns K_D * p_sat,w(T) = Henry constant [Pa] (mole-fraction basis).

## Key Structures
template <Scalar, Evaluation> Evaluation henryIAPWS(Scalar E, F, G, H, const Evaluation& T).

## Dependencies
components/H2O.hpp (critical, triple T, vaporPressure IAPWS-IF97).

## Architecture Role
Henry constants for gases in pure water; used by H2O_N2 and H2O_CO2 binary coefficients.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | Only N2 (E=2388.8777, F=-14.9593, G=42.0179, H=-29.4396) and CO2 (E=1672.9376, F=28.1751, G=-112.4619, H=85.3807) are wired; CH4 and H2 coefficients from the same IAPWS guideline table are needed (to be taken from the guideline, not invented). Pure water only (no salinity); no Poynting term (needs v_inf). |