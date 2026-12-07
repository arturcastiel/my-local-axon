# Decisions (ADRs) — 5-dip

- **ADR-501 Dip is COORD only, separate from the slide.** `dip.py` tilts pillars; ZCORN,
  ACTNUM and FAULTS are untouched, so the z-slide invariant (never COORD) still holds in
  slide.py. `dip_deck(slide=...)` composes them: dip (COORD) then slide (ZCORN).
- **ADR-502 Smooth neighbours by shear, not by solve.** The change of lean k is spread from
  the chain (inverse-square kernel) and weighted: a separating fault shears its whole hanging
  wall (w = 1: exact angle, zero volume change, inner faults ride along, as ADR-206), the
  footwall fades by cosine over max(π·reach, 2h) (strain ≲ 0.5); a fault with a tip fades on
  both sides (decay "auto" = max(L/2, π·reach, 2h)). decay=None on a tip raises.
- **ADR-503 Gate on the cells, widen before bisect.** Cells are checked where they lie (top,
  middle, base plan quads) — COORD ends may sit far from the cells, so the COORD-plane
  validity is reported only. On failure the fades double (≤ `widen`, warning) keeping the
  angle exact; only then raise (default) or bisect the change.
- **ADR-504 Several dips pin each other, locally.** Each fault's weight → 0 at other dipped
  faults' pillars (factor 1 − (1 − cos-fade(d_oth/footwall))·(1 − d_oth²/(d_own²+d_oth²))),
  1 beyond the footwall fade of them, so far faults keep each other's hanging wall rigid;
  passes repeat until the residual is 0 (graben 60°/75° both exact).
- **ADR-505 polish="auto" default in adapt_grid.** Barrier polish only when the morph leaves
  an active column below sj 0.05 and below half its old value; `polish="none"` = old output.
  Behaviour change, recorded in CHANGELOG.
- **ADR-506 FAULTS K range → Throw.layers.** slide_deck derives it per fault (hull, warning
  when it varies along a slid fault); full 1..NZ = no profile. Z-only faults raise.
