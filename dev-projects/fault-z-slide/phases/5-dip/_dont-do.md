# Phase prohibitions — 5-dip

_(seeded 2026-11-05T09:29:38Z from _dont-do-seeds.md; un-tokenized bullets marked review: human)_

- Never modify COORD in the z-slide path — only ZCORN changes. Lateral motion is the
  xy-morph's job (fault-smo-mesh-adaptation).
  review: human
- Never change the fault face set — FAULTS must be byte-identical before/after a slide.
  review: human
- Never rewrite a whole deck — output goes through `grdecl_writer.write_grid_include`
  (INCLUDE file), same contract as adapt_deck.
  review: human
- Never put fault semantics (sides, profiles, FAULTS parsing) in cpg2python — it stays
  fault-agnostic (ZCORN ops + validity only), mirroring the existing D12 split.
  review: human
- Never vendor/fork cpg2unstructured; never edit the SUPERSEDED repos
  (`/mnt/c/projects/smo-faults`, `/mnt/c/projects/faults/fault-projection`).
  review: human
- Never merge spike code — spike branches are `spike/*`, marked NOT FOR MERGE.
  review: human
- Never merge a z-slide PR before cpg2python D1 is fixed (round-trip would be wrong).
  review: human
- Never commit `out/` or generated grid/deck/VTK/PNG artifacts.
  review: human
- Never let the dip path touch ZCORN, ACTNUM or FAULTS — Dip is COORD only; a throw stays
  the slide's job (ZCORN only).
  review: human
