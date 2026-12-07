# Evidence report — darsim-frac (MC port into ADMIRE darsim)

Updated: 2026-11-20 · branch `probe/mc-port` (local, darsim-new) · runs: MATLAB R2024a (Windows, via WSL)
All numbers from `/home/arturcastiel/projects/darsim-frac/probes/out/**` (JSON + MAT) and `runs/flow/**`.
Reference for areas = analytical polygon clipping (exact). Reference for distances = exact (cells not
crossed by the plane) / stratified n=60 (crossed cells).

## 1. Commits (local, author Artur Castiel)
| # | commit | what | evidence |
|---|--------|------|----------|
| 1 | de15d76 | restore MC routines verbatim from upstream c047a3c^ | — |
| 2 | 45afb2e | wire opt-in `EDFM_METHOD monte_carlo` (analytical default) | Test22 runs |
| 3 | 102b131 | fix pEDFM projected wrong points (`is_in` row vs point id) | Test22 pEDFM area 3070.9 → 3535.53 (= analytical) |
| 4 | a53de05 | fix coplanar fractures + group/face alignment + empty guard | coplanar case spurious area 2500 → 0, alpha J 1 |
| 5 | 707fd8c | fix distance misalignment (cell without samples) | — (latent) |
| 6 | 4657d85 | seeded RNG (`FRACTURE_RANDOM_SEED`), keyword isolation | reproducible runs |
| 7 | 09b7d74 | fix area of fracture cells leaving the domain | prisms worst conn 400 % → 11 %, closure = analytical |
| 8 | d6e8c70 | bounded-memory point-in-cell search (pair pruning) | bit-identical; tets no longer OOM |
| 9 | 151168d | distance: exact for uncrossed cells, stratified MC elsewhere | prisms 40–57 s/6.5 GB → 3.8 s, error 0.28 % → 0.14 % |
| 10 | 5dbd4d6 | stratified area sampling | L1 1.19 % → 0.10 % (n=100) |
| 11 | 4e96f50 | fix crash for EDFM-only fractures | EDFM-only runs pass |
| 12 | 67f229b | pEDFM projection faces = connector rule (upstream) | pEDFM L1 53–67 % → 0.08–0.10 %, alpha J 1 |
| 13 | 070ef52 | stream test points per batch of fracture cells | identical results |
| 14 | 178f7ff | `batch_size` setting (default 2.5e5) | tets peak 2.16 → 1.41 GB, faster |
| 15 | 10feca0 | fix single-cell batch indexing (found at 512k cells) | — |

## 2. Accuracy (new MC, n=50 stratified, connector pEDFM)
| case | cells | fracs / frac cells | EDFM area L1 | pEDFM area L1 | alpha Jaccard | distance (vs truth) |
|------|-------|--------------------|--------------|---------------|---------------|---------------------|
| Test22 hex, 135° | 1 000 | 1 / 16 | 0.32 % | 0.32 % | 1.00 | 0.03 % mean (n=20) |
| Test22 coplanar | 1 000 | 1 / 16 | 0.3 % | 0 / 0 | 1.00 | exact |
| prisms (example) | 6 180 | 12 / 355 | 0.23 % | 0.22 % | 1.00 | 0.14 % mean, 0.73 % max |
| tets CCS (example) | 15 016 | 1 / 200 | 1.1 % | 0.86 % | 1.00 | (analytical voxel ±3 %) |
Analytical distance (7³ voxels) itself: prisms 1.9 % mean / 8.0 % max vs truth.

## 3. Flow (Test22, 10 days, full simulation)
- Analytical default on `probe/mc-port` vs upstream benchmark: **22/22 VTK files match (atol 1e-10, rtol 1e-8)**.
- MC (n=50) vs analytical: pressure rel-L2 ≤ 2.7e-6 (rock), 5.7e-6 (fracture); saturation rel-L2 ≤ 2.3e-5, max |ΔS| 3.3e-6.

## 4. Speed / memory (fracture stage only; separate MATLAB processes; ±30–100 % machine noise)
| case | analytical | old MC | new MC (n=50) |
|------|-----------|--------|---------------|
| Test22 | ~2 s | ~6 s, +0.7 GB | ~0.5–1.6 s, +0.1 GB |
| prisms 6k / 12 fracs | 22.8 s | 65–80 s, peak 6.5 GB | 6–7.8 s, peak 1.4 GB |
| tets 15k | 72–120 s | **OOM (31 GB)** | 4.6–7 s, peak 1.36–1.4 GB |
| synthetic hex 8k / 6 fracs | 52.7 s | — | 4.4 s |
| synthetic tet 9k / 6 fracs | 46.5 s | — | 4.8 s |
| **hex 512k / 24 fracs / 11 204 frac cells** | (subset run pending) | **OOM (27 GB)** with bbox 1; bbox 4 running | (rerun pending after fix #15) |
| **tet 639k / 24 fracs / 13 568 frac cells** | pending | pending | pending |

## 5. Sampling knobs
- Area: stratified n=50 ≈ 0.2–0.3 % L1 when k (rock cells per frac cell) ≈ 2–5; tets (k ≈ 8.6) 1.1 % → n should scale with √k (sweet-spot study pending; `FRACTURE_NUM_POINTS auto` staged on `probe/mc-next`).
- Distance: n=20 default (0.14 % mean); exact tet-decomposition planned (no sampling).
- Batch size: smaller is leaner *and* faster (62.5k: 1.36 GB, 4.6 s vs 4M: 2.16 GB, 7.6 s on tets).
- Half precision: not recommended (0.5 m spacing at 1 km; emulated arithmetic) — measurement pending.

## 6. Upstream observations (candidate separate issues/PRs)
- `uns_scanfracture_data` cache `fracture_process.mat` never invalidated (ignores method/settings/mesh). MC now uses its own cache file.
- Analytical distance voxel rule n=7: up to 8 % error on prisms.
- Mesh pipeline: `gmshToMRST` md5 per cell and per-cell `reorder_hex8_for_vtk` dominate setup for large meshes.
- `RockAlpha` sized to inner faces but indexed with inner+bound faces.
