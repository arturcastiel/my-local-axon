# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/fluidsystems/GenericOilGasWaterFluidSystem.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/fluidsystems/GenericOilGasWaterFluidSystem.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: c6450145df34f7cfc32a9691e1195e1be66aaa1f1db0594829c60e9d3daf224e

## Summary
Compositional fluid system <Scalar, NumComp, enableWater>: NumComp miscible components in oil/gas via a cubic EOS; optional immiscible water phase from the black-oil WaterPvt multiplexer.

## Key Structures
numPhases = enableWater ? 3 : 2; numMisciblePhases = 2; waterCompIdx = -1; oil 0, gas 1, water 2; ComponentParam{name, molar_mass, Tc, Pc, Vc, acentric, volume_shift}; ParameterCache = PTFlashParameterCache; CubicEOS.

## Dependencies
EclipseState/Schedule (deck), CubicEOS, WaterPvtMultiplexer, ViscosityModels.

## Architecture Role
The fluid system of OPM compositional runs; where a water component / aqueous phase would be declared.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | Water is a phase without a component: no mass exchange with CO2/CH4/N2/H2, no water vapour in gas. Making H2O a component requires waterCompIdx >= 0, numMisciblePhases 3 (or an aqueous side-model), per-phase EOS vs Henry selection, and deck input for Henry/salinity data. |