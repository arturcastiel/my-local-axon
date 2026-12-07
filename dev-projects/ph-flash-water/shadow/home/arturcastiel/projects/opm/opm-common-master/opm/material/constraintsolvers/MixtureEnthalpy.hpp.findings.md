# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/constraintsolvers/MixtureEnthalpy.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/constraintsolvers/MixtureEnthalpy.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: 60dfcd27c0ffb87cfed2aa3f53cd9ab4e0d691e164facdd63aea04b525cae625

## Summary
Molar enthalpy of a flashed state: caloric (sum z_i h_i^ig(T)) or eos_departure (adds per-phase residual enthalpy from the cubic EOS via d/dT of sum x ln phi). Datum: ideal gas at T0 = ComponentCp::referenceTemperature().

## Key Structures
enum class EnthalpyModel {caloric, eos_departure}; phaseEnthalpy, mixtureEnthalpy, mixtureCp (values only).

## Dependencies
ComponentCp, CubicEOS.

## Architecture Role
Energy closure of the P-H flash.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | A Henry aqueous phase has no cubic-EOS residual; its enthalpy must be supplied another way (pure water IAPWS + partial molar enthalpy of dissolved gases from dlnH/dT and v_inf) on the SAME ideal-gas datum - a new per-phase enthalpy branch. |