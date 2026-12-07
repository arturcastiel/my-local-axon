# Decisions (ADRs) — 1-study

## ADR-001 · 2026-11-20 · Autonomous test execution authorized
- Context: AXON code-dev rule = builds/tests are human tasks.
- Decision: owner explicitly instructed (2026-11-20) "test as much as possible … work autonomously". MATLAB runs of DARSim cases in scratch copies are authorized for this project.
- Scope: local MATLAB R2024a (Windows, via WSL) runs only; no pushes, no forks, no PRs without a scoped autonomous-mode grant.

## ADR-002 · 2026-11-20 · Port target = current upstream HEAD architecture
- Seam: FractureFactory → FracRockIntersection / FracFracIntersection (+ find_distance_*) — MC path opt-in via settings flag, analytical stays default.
- MC source baseline: upstream pre-removal tree c047a3c^ (Monte-Carlo/ folder) ≈ darsim-release case1 (find_pdefm_projections_area ≡ _speed, 2-line diff).

## ADR-003 · 2026-11-20 · User decisions (study iter 1 feedback)
- alpha = binary AlphaID (match new contract).
- keyword = reuse EDFM_METHOD (analytical|monte_carlo) + FRACTURE_NUM_POINTS / FRACTURE_BOUNDING_BOX / FRACTURE_AVERAGE_DISTANCE_REFINEMENT; **default = analytical** (current upstream).
- cache / PR = test everything locally first; PR afterwards. Fork name: arturcastiel/darsim-admire (create later, needs grant).
- Study extended: build local probe (two methods side by side), fix MC issues, organize proof, study memory management (RAM: vectorized MC batching/half-precision vs analytical).
- Interpretation logged: "study memory management" = DARSim fracture-stage RAM behaviour (inferred, inference-mode 3).

## ADR-004 · 2026-11-20 · Probe setup
- Local branch `probe/mc-port` in darsim-new (no push). Analytical caches built from frozen worktree `darsim-upstream` (origin/main) to avoid live-edit races (one cache run failed mid-edit → lesson).
- Probe harness (tools/probe_fracture.m) rebuilds only the frac-rock stage from cached meshes: per-connection Area/CI/alpha/distance deltas, timing, memory.

## ADR-005 · 2026-11-20 · pEDFM face selection = connector rule (user: "use the new version's rule if better")
- Evidence: MC areas + connector rule match analytical pEDFM to 0.1 % (Test22, prisms 12 fracs), alpha Jaccard 1. Artur's nearest-face-per-axis rule: L1 53–67 %, Jaccard 0.46–0.59, loses 17 % projected area on prisms.
- Sampled rule kept as internal Settings.pedfm_projection = "sampled" (to be removed or kept before PR — open).

## ADR-006 · 2026-11-20 · Sampling defaults
- Stratified sampling (area n×n, distance n³ strata); distance exact for cells not crossed by the plane.
- FRACTURE_AVERAGE_DISTANCE_REFINEMENT default 35 → 20 (better than old n=35 random, 10–15× faster).
- FRACTURE_NUM_POINTS default 100 kept for now (stratified n=50 already 0.2–0.3 % L1) — revisit after tets/memory runs.
