# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/constraintsolvers/PHFlash.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/constraintsolvers/PHFlash.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: ad496086d424e94627e49d7ecb3a006928e35c42544ad469753eb7f90cccae3d

## Summary
Isenthalpic flash: bracketed false-position search on r(T) = H(T) - hSpec around an unmodified PTFlash; caloric or eos_departure enthalpy (MixtureEnthalpy) or a replacement provider.

## Key Structures
PHFlash<Scalar, FluidSystem>::solve(...) - bracket, Illinois-type false position, skips non-evaluable T; returns failure at a pure-fluid saturation jump.

## Dependencies
PTFlash, MixtureEnthalpy, ComponentCp (fit ranges bound the T search).

## Architecture Role
Owner work (PR #5450). Water work must keep its contract: same enthalpy datum (ideal gas at ComponentCp::referenceTemperature()) and model for hSpec and the search.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | Values only: dT/d{H,p,z} not propagated. Search limited to every Cp polynomial fit range (water ideal-gas Cp: 250-600 K). Pure water boiling = a real enthalpy jump; search over T alone fails there (documented limitation) - relevant if steam is in scope. A replacement enthalpy provider hook exists: an aqueous enthalpy (IAPWS water + dissolved-gas partial molar enthalpy) can plug in there. |