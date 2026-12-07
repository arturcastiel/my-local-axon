# [SKELETON] Monte Carlo EDFM/pEDFM for unstructured grids — Verification report for maintainers
> Companion to ADMIRE-Public/darsim#7 · branch `feature/monte-carlo-pedfm` (fork arturcastiel/darsim-admire)
> Audience: DARSim maintainers · Goal: give enough evidence to merge with confidence
> Status: SKELETON. Each section lists its intended content (→) and the source it will draw on [src].

---

## 0. TL;DR (½ page)
→ What the PR does in one paragraph. It adds an opt-in `EDFM_METHOD monte_carlo` and leaves the analytical method as the default, unchanged.
→ Three headline guarantees:
  1. Default behaviour is bit-for-bit identical (Test22: 22/22 VTK files match).
  2. MC agrees with analytical to the sampling error: area ≤ ~1 %, blocked faces identical, flow rel-L2 ~1e-5.
  3. MC is faster and bounded in memory. It is 3–15× faster than analytical, and the previous MC crashed out of memory on these meshes.
→ One summary figure: a 5-case grid of accuracy and speed.
→ Merge risk: low. 23 files, +1740/−13. Only 3 existing files are touched.
[src: PR body, evidence.md §2–4]

## 1. Context: what we had before
→ 1.1 History timeline (figure: timeline bar):
  e96e74f initial import with MC → 90023db Geometric/MC split → **c047a3c MC removed** (−1074 lines) → a736bc2 analytical FractureFactory.
→ 1.2 Why MC was removed. Known problems: the coplanar TODO, non-reproducibility, out-of-memory crashes, and pEDFM area mismatch.
→ 1.3 How the current analytical method works: per-pair convhulln and polygon clipping, and a 7³ voxel average distance.
  Its costs: `find_edfm_frac_rock` takes 11.5 s of the 13 s fracture stage on Test22, and distance error reaches 8 % on prisms.
→ 1.4 Why MC is still worth having: speed on large meshes, and an independent cross-check of the analytical method.
[src: 01-study.md "Upstream history", baseline-test22 profile]

## 2. What changed (high-level, step by step)
→ Narrative in 5 stages. Each stage is one paragraph plus a commit range, so a reviewer can walk the commits in order.
  | Stage | Commits | Idea |
  |---|---|---|
  | A. Restore | 1 (de15d76) | Bring back the c047a3c^ routines verbatim, giving a reviewable diff baseline |
  | B. Wire | 2 (45afb2e) | One dispatch in `FractureFactory`, settings plumbing, and a separate cache file |
  | C. Correctness fixes | 3–7, 11, 15 | The bugs in §3 |
  | D. Accuracy | 9, 10, 12 | Stratified sampling, exact distance for uncrossed cells, connector rule for pEDFM |
  | E. Memory/speed | 8, 13, 14 | Pruned point-in-cell search, streaming, batch_size |
→ Figure: architecture diagram of `FractureFactory`, showing the dispatch between the analytical and MC branches and the shared output contract.
[src: evidence.md §1, git log main..probe/mc-port]

## 3. What was wrong, and why it works now
→ One row per bug, as symptom → root cause → fix → proof (number before and after).
  | # | Symptom | Root cause | Fix | Proof |
  |---|---|---|---|---|
  | 1 | pEDFM projected area 13 % short | `is_in` row index used as a point id | Project the group's own points | 3070.9 → 3535.53 (= analytical) |
  | 2 | Spurious pEDFM area on coplanar fractures | Coplanar case unhandled (upstream TODO) | `(1 − Coplanar)` as in analytical | 2500 → 0, Jaccard 1 |
  | 3 | Up to 400 % error on a connection | Fracture cells leaving the domain got their full area | Clip area to the domain | 400 % → 11 % worst case; closure matches analytical |
  | 4 | Misaligned distances | Cell received no sample | Alignment fix | latent |
  | 5 | Non-reproducible results | Unseeded `rand` | `FRACTURE_RANDOM_SEED`, caller RNG restored | Identical reruns |
  | 6 | Crash on EDFM-only fractures | Alpha aggregation without pEDFM | Guard | Passes |
  | 7 | pEDFM L1 53–67 %, Jaccard ~0.5 | Nearest-face-per-axis rule | Upstream connector rule | 0.08–0.10 %, Jaccard 1 |
  | 8 | Out of memory (27–31 GB) | All-pairs point × cell arrays | Pruning, batches, streaming | 1.4 GB peak |
  | 9 | Crash at 512k cells | Single-cell batch indexing | Index fix | 512k run completes |
→ Short "why we trust it" paragraph. MC and analytical are independent methods, so agreement between them validates both.
[src: evidence.md §1, ADR-005]

## 4. Rules and conventions (the contract)
→ 4.1 Output contract. MC emits exactly `AFracRockEDFM{RockID,FracID,Area}` (two-sided), binary `AFracRockPEDFM.AlphaID`, and `DFracRock{f,1:2}`.
  Downstream code (`FindIntersectionPhysicalProperties`, translator, simulator) is untouched.
→ 4.2 Convention mapping table, old MC → new. Covers area one-sided vs two-sided, partial vs binary alpha, and ID names.
→ 4.3 pEDFM face selection is the connector rule, shared with `find_pdefm_frac_rock`. The `sampled` rule is internal only.
→ 4.4 Frac–frac connections stay analytical.
→ 4.5 New keywords and defaults: `EDFM_METHOD`, `FRACTURE_NUM_POINTS`, `…_AVERAGE_DISTANCE_REFINEMENT`, `FRACTURE_RANDOM_SEED`, `FRACTURE_BOUNDING_BOX` (legacy).
  Include guidance on choosing n.
→ 4.6 Cache rule: MC uses `fracture_process_monte_carlo.mat`, and the cache must be deleted after changes. Known upstream limitation.
→ 4.7 Scope: `UnstructuredGrid` only.
[src: PR body, ADR-003/005/006]

## 5. Test campaign: 5 examples
→ Same template per case:
  **Mesh** (figure: mesh plus fracture planes) · **Why this case** · **Setup** · **What was tested** · **Results** (table plus figure) · **Verdict**

### 5.1 Test22: hex 1 000 cells, 1 fracture at 135°, pEDFM
→ Why: the existing integration test, used as the regression anchor.
→ Tested: analytical default vs benchmark (22/22 VTK files); MC vs analytical connectivity (EDFM/pEDFM L1 0.32 %, Jaccard 1); full 10-day flow (pressure rel-L2 ≤ 6e-6, saturation ≤ 2.3e-5).
→ Figures: mesh and fracture; per-connection area scatter (MC vs analytical); pressure/saturation difference maps.

### 5.2 Test22 coplanar variant: fracture lies on cell faces
→ Why: the upstream "known bug" edge case.
→ Tested: spurious pEDFM area 2500 → 0; EDFM area 0.3 %; alpha Jaccard 1.
→ Figures: zoom on the coplanar faces, showing blocked faces before and after.

### 5.3 Prisms 6 180 cells, 12 fractures / 355 fracture cells (Examples/Fractures_pEDFM/Unstructured_Mesh)
→ Why: multiple fractures, fracture cells leaving the domain, and a check on distance accuracy.
→ Tested: area L1 0.23 % / 0.22 %, Jaccard 1. Distance error vs truth: MC 0.14 % mean, analytical voxel 1.9 % mean / 8 % max. Domain-leaving fix: worst connection 400 % → 11 %.
→ Speed: analytical ~23 s, old MC 65–80 s at 6.5 GB, new MC ~7 s at 1.4 GB.
→ Figures: mesh; error histogram; distance error MC vs analytical.

### 5.4 Tets 15 016 cells, 1 fracture / 200 fracture cells (Examples/Unstructured_CCS_3D)
→ Why: tetrahedral cells, many rock cells per fracture cell (k ≈ 8.6), and the memory stress case.
→ Tested: area L1 1.1 % / 0.86 %, Jaccard 1. Old MC ran out of memory at 31 GB; new MC takes ~5–7 s at 1.4 GB. Batch-size sweep.
→ Figures: mesh; peak memory vs batch size; error vs n (convergence slope).

### 5.5 Large scale: hex 512k cells, 24 fractures / 11 204 fracture cells (+ tet 639k, if finished)
→ Why: production-size scaling.
→ Tested: old MC ran out of memory at 27 GB; new MC takes 11.5 min at 1.7 GB. Analytical runs per fracture are [PENDING].
→ Figures: mesh overview; time and memory vs cell count across all 5 cases (log-log scaling plot).

## 6. Cross-cutting results
→ 6.1 Convergence: area and distance error vs `FRACTURE_NUM_POINTS` / refinement (slope ~ n⁻¹ for stratified sampling).
→ 6.2 Seed sensitivity: spread across seeds.
→ 6.3 Performance summary table and scaling figure.
→ 6.4 Reproducibility: same seed and batch size give bit-identical results.

## 7. How to merge, and the reviewer checklist
→ 7.1 Suggested review order: commit by commit (stage A as a pure restore, then each fix in isolation).
→ 7.2 Touched existing files: `FractureFactory.m` (+37/−?), `uns_scanfracture_data.m`, `defaultFracture.dat`. Everything else is new under `monte-carlo/`.
→ 7.3 Reviewer checklist:
  - [ ] Test22 default passes (command given)
  - [ ] MC on Test22 runs (deck snippet)
  - [ ] Compare script (`compareVTKFiles.m`)
→ 7.4 Proposed CI addition: an MC integration test with a fixed seed and a tolerance-based compare (not bit-for-bit).
→ 7.5 Open decisions for maintainers:
  - Keep or remove the `sampled` pEDFM rule
  - Default `FRACTURE_NUM_POINTS` (100 vs 50 vs auto)
  - Cache invalidation (separate PR?)

## 8. Limitations and follow-ups (not in this PR)
→ Cache invalidation; exact tetrahedral distance for both methods; spatial hash; `FRACTURE_NUM_POINTS auto`.
→ Upstream side issues: RockAlpha sizing, exact `== 0` centroid test, frac–frac requiring a full rectangular grid, gmshToMRST/VTK setup cost.

## Appendix
→ A. Full commit table (15 commits, with an evidence column)
→ B. Probe harness (`tools/probe_fracture.m`): metrics definitions (L1, Jaccard, rel-L2) and how to reproduce
→ C. Machine and noise disclaimer (MATLAB R2024a under WSL; ±30–100 % timing noise)
→ D. Raw tables (JSON/MAT paths)

---
### Figure list (to produce)
| ID | Figure | Data available? |
|---|---|---|
| F0 | 5-case summary grid | yes (evidence §2/§4) |
| F1 | History timeline | yes (git) |
| F2 | Architecture/dispatch diagram | yes (code) |
| F3–F7 | Mesh plus fracture render per case | needs a MATLAB/VTK render |
| F8 | Area scatter MC vs analytical (per case) | yes (probes/out MAT) |
| F9 | Test22 ΔP/ΔS maps | yes (runs/flow VTK) |
| F10 | Distance error MC vs analytical (prisms) | yes |
| F11 | Memory vs batch size (tets) | yes |
| F12 | Error vs n convergence | partial, needs a sweep |
| F13 | Scaling time/memory vs cells | partial, 512k/639k pending |
