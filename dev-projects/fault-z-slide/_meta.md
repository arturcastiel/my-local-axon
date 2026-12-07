# Project: Fault Z-Slide (ZCORN throw)
slug:            fault-z-slide
schema-version:  v4
status:          active
legacy:          false
phase:           5-dip
workflow-step:   done (5-dip shipped; v0.5.0 release not yet asked)
branch:          main
codebase:        /mnt/c/projects/library-development/fault-projections
parent:          (none)
sub-projects:    []
created:         2026-10-26
updated:         2026-11-05

## Working Context
- Goal: slide existing faults by editing ZCORN only — corners move ALONG their pillars
  (vertical pillar ⇒ throw; stage-2 tilted pillar ⇒ true dip-slip). COORD + FAULTS invariant.
- Phases 0-spike, 1-prereqs, 2-core COMPLETE (2026-10-28). Released: cpg2python v0.4.0 (7d98aeb),
  fault-projections v0.2.0 (353b049), cpg-fault-fieldbook v0.3.0 (8f5a1ad). All repos main-only,
  no open PRs, no worktrees.
- Library API: `fault_projections.slide_grid/slide_deck/Throw` on `cpg2unstructured.zcorn_ops`.
- User action pending: set fieldbook secret FAULT_PROJECTIONS_TOKEN (read-only PAT) — CI red until then.
- Phase 3-pipeline COMPLETE (2026-10-28): fault-projections v0.3.0 (7222fc4, adapt_deck(slide=),
  validation incl. Norne, guide PDF), fieldbook v0.4.0 (4b09559, lesson 30, guards dropped).
- Phase 4-limits COMPLETE (2026-10-28): fault-projections v0.4.0 (247507e: top_trace two-stage,
  surface_top_trace, live_faces L-shape fix, slide PNG), fieldbook v0.5.0 (8b04e9d: lesson 30 C).
- Next candidates: see phases/4-limits/_meta.md "STILL OPEN".
- Phase 5-dip ACTIVE (user top priority): fault dip angle `Dip`/`dip_grid`/`dip_deck` (COORD
  only, smooth neighbour fade, cell gate) + the 4-limits STILL OPEN fixes; branch feat/fault-dip
  (fault-projections). SHIPPED 2026-11-05: fp PR #8 (75f6dd2) + #9 example (977c95c);
  fieldbook PR #4 (c3c2643, v0.6.0: lesson 31 cases A-J incl. honest Norne, learn + method
  pages). Open: fp v0.5.0 release, Norne-BC-type varying-dip algorithm, token secret.
  ALSO SHIPPED 2026-11-05: fp PR #10/#11 (48dd1ec: 3-D gate, fixed-rim default, fault zones
  fault_zone/zone=), fieldbook PR #5 (ba7960d: lessons 32 stress, 33 zones).
  See phases/5-dip/_meta.md.
