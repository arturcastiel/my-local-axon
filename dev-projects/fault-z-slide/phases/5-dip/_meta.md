# Phase: 5-dip
schema-version: v4
status:         active
workflow-step:  done (shipped; release not yet asked)
branch:         main (all repos)
current-pr:     (none) — merged: fault-projections #8 (75f6dd2), #9 (977c95c); fieldbook #4 (c3c2643)
created:        2026-11-05

## Working Context
- Goal (user, top priority): set a fault's dip ANGLE — after the fault is defined, tilt the top
  and bottom COORD of its pillars to a given angle, like `Throw(P, 16.0, hanging_side=EAST,
  decay=None)`; adjacent pillars must be modified smoothly so no cell degenerates. Plus "deep
  think and fix the rest" of 4-limits STILL OPEN. User grant: "you can do whatever you want,
  test prove".
- DONE (uncommitted on feat/fault-dip, fault-projections):
  - `fault_projections/dip.py`: `Dip(fault, angle=60|(s,angle) table|per-pillar, hanging_side,
    pivot="middle"|"top"|"bottom"|depth, decay="auto", footwall="auto", smoothing)`,
    `dip_grid`, `dip_deck(slide=...)`, `DipResult` (realized_dip, report), `DipCheck`.
    Lean per unit depth s → s' = (s·t)t + cotθ·n (strike t smoothed, n toward hanging wall);
    corner at depth z moves w(z − z0)k. Rigid mode (separating fault): HW w = 1 (volume exact),
    FW cosine fade over π·reach. Decay mode (tip): fade both sides. Several dips: weight pinned
    to 0 at other dipped faults (w *= d_oth²/(d_own²+d_oth²)), passes until residual 0. Gate:
    top/mid/base plan quads of active cells (fold, scaled Jacobian < 0.05 and worse, edge
    < 10 %), re-processing; fades widened ×2 up to `widen` times, then raise|bisect|ignore.
  - Verified: exact angle (1e-9) rigid/tip/staircase/curved/graben, HW volume 1e-16 with and
    without a following Throw, pivots, 90° keeps along-strike lean, 60×60×20 in ~6 s.
  - Rest of STILL OPEN: `Throw.layers` + `slide_deck` reads FAULTS K range (blind faults,
    welded uncut layers, cosine to tip horizons), `realized_throw(horizon=)`, Z-only fault
    error; `surface_top_trace` orders by MST diameter (270° arc ok); `polish="auto"` default in
    adapt (lesson 30 C sj 3.7e-4 → 0.277), `AdaptResult.min_jacobian`.
  - Tests: new tests/test_dip.py (15) + slide/adapt additions; 303 passed (2 test_viz 3-D
    failures are local matplotlib Axes3D, same on main); ruff + mypy clean.
- Code review (2 findings) fixed: pin is now local (cosine over the footwall fade around the
  other fault) so a far fault keeps the hanging wall rigid; blind-fault report/PNG read the
  throw at `peak_horizon`. 304 passed; ruff + mypy clean.
- MERGED: PR #8 (467c2a5 → main 75f6dd2), CI green 3.10–3.12 + ruff/mypy. Branch feat/fault-dip
  kept on origin (branch-delete is not delegable).
- DOCS SHIPPED (user: "properly documented, several examples, honest to check"):
  - fieldbook PR #4 → c3c2643 (v0.6.0; lock fp 75f6dd2): examples/31_fault_dip.py cases A-J
    (rigid 60° hand check, why neighbours move, pivots, tip 55°, angle table, staircase 65°,
    graben 60/70, gate widen/bisect, dip_deck+slide, Norne E_01 60° PASS / BC 70° middle pivot
    DipError / pivot top PASS ×4); docs/learn/fault-dip.md, docs/functions/fault-dip.md,
    fault-slide/adapt-grid/limits/coverage updates, 4 figures. 47 passed, mkdocs strict OK.
  - fault-projections PR #9 → 977c95c: examples/dip_fault.py (self-checking) + smoke test,
    README limits, CHANGELOG. CI green.
- NEXT (not yet asked): release fp v0.5.0; Norne-BC-type faults (present dip 37..84°) fail at
  the middle pivot — candidate fixes: along-strike smoothing of k, nearest-chain spread, rigid
  HW only when k ~ constant.
- STILL OPEN: k-direction (Z) faults are rejected with a clear error, not modelled;
  skew-pillar volume drift (by design); FAULT_PROJECTIONS_TOKEN (user).
- STRESS + ZONES SHIPPED (2026-11-05, user: 15+ stress cases, BEFORE/AFTER pictures, -D/+D zones):
  - fault-projections PR #10 → b4a9f04 (quality.py 3-D hex gate, slide min_jacobian, Shepard →
    local linear spread, S-trace slide tear fix, T-junction damping fix, slide-aware dip
    widening, zone.py fault_zone/FaultZone/write_zone, zone= on dip/slide, fixed-rim
    boundary default with roller rim pillars, exact twisted-face distance, tie rule).
    CI ruff+mypy was red after merge (zone.py:379); fixed by PR #11 → 48dd1ec, all green.
  - fieldbook PR #5 → ba7960d: lesson 32 (22 stress cases A-V, independent checker, fuzz
    90 accepted / 11 refused / 4 conservative / 0 disagree), lesson 33 (zones A-K, Norne K),
    lesson 31 re-run (65° middle pivot on BC now FAILS under the stricter gate; pivot=top
    passes); pages learn/fault-dip-stress, learn/fault-zone, functions/fault-zone; 33
    BEFORE/AFTER PNGs; lock + CI workflow pin 48dd1ec (workflow was stale at 247507e).
    49 passed, mkdocs strict OK, docs --check OK; CI red only for FAULT_PROJECTIONS_TOKEN.
