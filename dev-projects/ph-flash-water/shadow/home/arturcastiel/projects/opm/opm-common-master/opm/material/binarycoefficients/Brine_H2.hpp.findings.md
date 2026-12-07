# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/binarycoefficients/Brine_H2.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/binarycoefficients/Brine_H2.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: 0926fafeee5047ba1c27962e82b904769d52e1cc5d2a0c3915c78cfd85fe34c0

## Summary
H2 mole fraction in brine after Li et al. (2018, IJHE): ln x = ln y + ln p[MPa] + ln phi_H2 - ln K_H(T) - Poynting(T,p) - ln gamma(T, m_NaCl).

## Key Structures
calculateMoleFractions(T, pg, salinity, extrapolate); computePoyntingFactor_; activityCoefficient_ (Setschenow-type, a = {0.64485, 0.00142}); henrysConstant_ (5-coefficient fit); fugacityCoefficientH2.

## Dependencies
H2 component (fugacity), salinity conversion helpers.

## Architecture Role
Black-oil H2STORE solubility. Already the phi-Henry structure for a single gas.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | Template for the per-gas Henry + Poynting + salting-out chain; single gas, gas phase assumed pure H2 (y from water vapour only) - no mixture coupling. |