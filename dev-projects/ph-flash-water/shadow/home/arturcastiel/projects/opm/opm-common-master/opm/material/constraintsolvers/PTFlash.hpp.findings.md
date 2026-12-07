# SHADOW: /home/arturcastiel/projects/opm/opm-common-master/opm/material/constraintsolvers/PTFlash.hpp
source-path: /home/arturcastiel/projects/opm/opm-common-master/opm/material/constraintsolvers/PTFlash.hpp
shadow-created: 2026-11-25
shadow-updated: 2026-11-25
git-hash: 4ed35c36b7042c71318c47108b1c3d4c4e198866cbfb40d7590faa532185b815

## Summary
Isothermal compositional flash, template <Scalar, FluidSystem, isThermal>. Michelsen tangent-plane stability (liquid- and vapour-like trials), Rachford-Rice (RachfordRice.hpp), successive substitution and/or Newton on the composition; Li pseudo-critical single-phase labelling; heavier phase kept in the oil slot.

## Key Structures
solve(fluid_state, twoPhaseMethod, flash_tolerance, eos_type, verbosity) -> bool; flashScalar_ -> ScalarFlashResult{single_phase, optional NewtonJacobian}; phaseStabilityTest_; checkStability_; flash_2ph; newtonComposition_; successiveSubstitutionComposition_; updateDerivatives_ (derivatives reconstructed from the converged Newton Jacobian).

## Dependencies
RachfordRice.hpp, CubicEOS via FluidSystem, CompositionalConfig::EOSType, DenseAd Evaluation.

## Architecture Role
The P-T flash called per cell by the compositional model and inside every PHFlash trial. Two miscible phases only: numMisciblePhases = 2 (oil, gas); numEq = 2 + 2*numMiscibleComponents.

## Findings Log
| date | context | finding |
|------|---------|---------|

| 2026-11-25 |  | Water never enters: phases oil/gas only; waterPhaseIdx exists but is not flashed. Adding an aqueous phase needs (a) a third phase in RR/stability, or (b) a separate aqueous K-value path (Henry) feeding a 3-phase RR. Derivative reconstruction depends on the 2-phase Newton Jacobian layout - a 3-phase version changes numFlashUnknowns. |