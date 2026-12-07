# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/components/H2O.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/components/H2O.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: d3b1a10b6069a2c418fd0c76af1abca5844ce8414b0f06a619797ffd8db6eaac

## Summary
Water after IAPWS-IF97 (regions 1, 2, 4): saturation pressure/temperature, liquid/gas enthalpy, heat capacity, density, viscosity, conductivity; critical/triple constants; ideal-gas Cp polynomial for the compositional enthalpy.

## Key Structures
vaporPressure(T), vaporTemperature(p), liquidEnthalpy(T,p), gasEnthalpy(T,p), liquidDensity(T,p), liquidHeatCapacity, idealGasHeatCapacityPolynomial() = {35.0836, -1.70752e-2, 4.8871e-5, -2.82995e-8, 250, 600 K}.

## Dependencies
iapws/Common, Region1, Region2, Region4; ComponentCp.

## Architecture Role
Pure-water properties: p_sat for the aqueous water fugacity, IF97 liquid enthalpy as the aqueous enthalpy base.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | IF97 enthalpy datum (triple-point liquid) differs from the compositional ideal-gas datum at T0 - a datum shift is needed to combine them; the ideal-gas Cp polynomial is only valid 250-600 K. |