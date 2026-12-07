# Study — DARSim fractures — Monte Carlo pEDFM/EDFM port
Updated: 2026-11-20 · Iterations: 2 · AXON: 9/10 · User: (pending)

> Iteration 2 (probe): 15 commits on probe/mc-port → draft PR ADMIRE-Public/darsim#7 (fork arturcastiel/darsim-admire, branch feature/monte-carlo-pedfm). Evidence: phases/1-study/evidence.md. Speed study continuing on probe/mc-next (spatial hash, exact distance, auto sample count).

## Goal
Port arturcastiel's vectorized Monte Carlo (MC) EDFM/pEDFM frac-rock connectivity into the
current ADMIRE-Public/darsim architecture as an **opt-in alternative** to the analytical method
(analytical stays default). Then fix the known MC bugs, compare MC against analytical (connectivity
and flow results), profile both, and open a PR upstream from a fork.

## Priorities
1. Minimal invasiveness: additive `monte-carlo/` folder + dispatch in `FractureFactory` + settings plumbing (~3 existing files touched).
2. Exact output contract: MC must emit the same `AFracRockEDFM{RockID,FracID,Area}`, `AFracRockPEDFM{…,AlphaID}`, `DFracRock{f,1:2}` as analytical, so `FindIntersectionPhysicalProperties` and the translator stay untouched.
3. Fix MC bugs: coplanar fractures (upstream-documented), unseeded RNG, divide-by-zero distances, pEDFM projection overcount, debug print.
4. Verification: Test22 + 2 unstructured Examples, MC vs analytical (per-connection CI/area/alpha deltas, then P/S VTK deltas), convergence with sample count.
5. Performance: profile both paths; MC should beat analytical `find_edfm_frac_rock` (11.5 s on 1000 cells / 16 frac cells).

## Constraints
- Analytical default behaviour unchanged; Test22 must still pass bit-for-bit with default settings.
- Only `UnstructuredGrid` goes through `FractureFactory` (Cartesian/CornerPoint use the legacy generator → out of scope).
- No push to ADMIRE-Public; fork + PR only; git push/PR needs an autonomous-mode grant scoped to the fork.
- MATLAB R2024a (Windows) via WSL — runs are slow (Test22 ≈ 7 min wall incl. startup).

## Tech Stack
MATLAB R2024a (classdef, string literals, `convhulln`, MRST/meshcore bundled), Gmsh `.msh` meshes,
DARSim integration runner (`IntegrationTests/RunIntegrationTests.m`, VTK compare atol 1e-10 / rtol 1e-8).

## Key Concepts / Findings
### Repos (in /home/arturcastiel/projects/darsim-frac)
| Dir | What |
|---|---|
| darsim-new | ADMIRE-Public/darsim main @ cb918c4 (2026-11-15) — port target |
| darsim-release-case1 | worktree of arturcastiel/darsim-release `case1` (2024-07-23) — newest own MC version |
| darsim-release / darsim-private / darsim-blackoil / darsim-artur | older own copies (reference only) |

### Upstream history (darsim-new)
- e96e74f 2026-07-06 initial import (contained MC) · 90023db 2026-09-22 split Geometric vs Monte-Carlo
- **c047a3c 2026-10-27 "Removing the Monte Carlo method entirely"** (−1074 lines) — pre-removal MC selected by `settings.edfm_method == "monte_carlo"` from `EDFM_METHOD`, with `FRACTURE_NUM_POINTS`(500), `FRACTURE_BOUNDING_BOX`(1), `FRACTURE_AVERAGE_DISTANCE_REFINEMENT`(50), `parallel`, `half_precision`.
- a736bc2 2026-11-06 FractureFactory replaced by analytical classes (+ frac-frac pEDFM) · 1f144e6/cb918c4 Nov fixes.
- Upstream left this guard in MC pEDFM: *"known bug … fractures coplanar with rock mesh interfaces are not handled properly"*.
- Upstream MC files ≡ own case1 files (projection routine: 2-line diff; int-area: renames + Artur-method commented out).

### Seam (darsim-new HEAD)
`FractureFactory.m:72–100`: `FracRockIntersection` → `find_distance_frac_rock` → `FindIntersectionPhysicalProperties`.
MC replaces the first two behind `Settings.edfm_method` dispatch. Frac-frac stays analytical (MC never did frac-frac pEDFM).
Settings plumbing: `uns_scanfracture_data.m` (RockFracIntBlueprint) + `defaultFracture.dat` defaults.

### Convention mapping (old MC → new contract)
| Quantity | Old MC | New analytical |
|---|---|---|
| EDFM area | one-sided A, `CI = 2A/d` | `Area = 2A` (A if coplanar), `CI = Area/d` |
| pEDFM alpha | partial face-area reduction, faces >10 % blocked → 0 | binary `AlphaID` (alpha = 1) |
| <d> rock | MC sampling (`calculate_fracture_average_distance_MC`) | voxel midpoint grid (`find_distance_frac_rock`) |
| IDs | `vol_ind/frac_ind/face_ind` | `RockID/FracID/AlphaID` |

### MC port inventory
~921 lines (7 Monte-Carlo files + `calculate_fracture_average_distance_MC` + `generate_testpoint_parameters`) + helpers absent in HEAD:
is_in_vol3d, vectorize_inpolygon, identify_plane_crossed_volumes, in_between, in_planar_bounding_box,
create_3d_boundbox_alg2, create_avg_d_frac_structure, calculate_avg_frac_d, calculate_int_area_edfm.

### MC bug list (ranked)
1. HIGH — coplanar fracture/face not handled (upstream guard); needs `Coplanar` flag → area convention.
2. HIGH — `rand` unseeded → non-reproducible CI (`generate_testpoint_parameters.m:20–27`).
3. HIGH — zero-distance division in CI (`compute_physical_prop_pedfm.m:52–85`) and pEDFM <d> (`find_pdefm_projections_area_speed.m:145–150`).
4. HIGH — projected-area overcount when aggregating per-face across groups/fractures (`find_pdefm_projections_area_speed.m:116–120,170–177`).
5. MED — empty pEDFM concatenation when no projections (`find_rockmesh_fracmesh_pedfm_edfm_int_area.m:167–185`).
6. MED — alpha 10 % threshold semantics (case1 change) undocumented.
7. LOW — debug print `pedfm_geo.face_ind` (no semicolon) in case1 `compute_physical_prop_pedfm.m`.

### Baseline (upstream analytical, Test22: 1000 cells, 1 frac / 16 cells, pEDFM) — MATLAB R2024a
- PASS vs benchmark (22 VTK files, atol 1e-10).
- Wall 358 s; sim loop 258 s; linear solver 128 s.
- **FractureFactory 13.0 s → find_edfm_frac_rock 11.5 s** (per-pair convhulln + polygon clip) — fracture bottleneck.
- translateMeshCore/reorder_hex8_for_vtk 23.6 s (1000 calls) — non-fracture bottleneck; gmshToMRST md5sum 10 s.

### Upstream issues spotted (candidate side-PRs)
- `uns_scanfracture_data.m:66–86` caches `fracture_process.mat` next to the deck, never invalidated (ignores method, mesh, settings) → silently stale; MC/analytical comparisons must bypass it.
- `FindIntersectionPhysicalProperties.m:232–275` RockAlpha sized to inner faces but indexed with inner+bound faces.
- `find_pdefm_frac_rock.m:77–88` exact `== 0` centroid-on-plane test.
- `find_edfm_frac_frac.m:169–171` errors unless fracture mesh is a full rectangular grid.

## Open Questions
1. Alpha semantics for MC: binary (match new contract) vs keep partial reduction (needs consumer change → more invasive).
2. Keyword: reuse `EDFM_METHOD` (`analytical|monte_carlo`) + `FRACTURE_NUM_POINTS` etc. as before c047a3c?
3. Fix the fracture_process.mat cache in the same PR or a separate one?
4. PR target: fork ADMIRE-Public/darsim → arturcastiel/darsim-admire (name?) → PR to main.

## Architecture Snapshot
(Populated in Phase 2 after codebase analysis)

## Sources
- file: darsim-new FractureFactory, edfm-pedfm-routines/*, uns_scanfracture_data, simulation_factory, IntegrationTests
- file: darsim-release-case1 edfm-pedfm-routines/*, compute_physical_prop_pedfm, translate_newDarsim_to_oldDarsim
- git: darsim-new c047a3c / c047a3c^ / a736bc2
- run: runs/baseline-test22 (profile_analytical.txt)
