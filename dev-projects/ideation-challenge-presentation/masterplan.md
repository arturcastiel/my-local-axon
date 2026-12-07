# Masterplan — Ideation Challenge presentation

Title: **Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications**
(TNO Ideation Challenge 2026 · Artur Castiel Reis de Souza · Sławomir Szklarz)

## Phase graph (directed)

```
1-skeleton ──► 2-engine ──► 3-geometry ──► 4-framing ──► 5-workflows ──► 6-da-slot ──► 7-review-deliver
 (approve)     (v25 →        (library       (opening,      5a W1–W3        (Sławek's      (checker, stage
                source +      calls →        challenge,     5b W4–W6        reserved       images, eye
                packer)       models.js)     delivered,     5c W7–W9+NNC    section +      review, deliver
                                             libraries,     + limits        how-to)        vN to C:\…\delivered)
                                             chooser hub)
```

| Phase | Goal | Exit gate (owner) |
|---|---|---|
| **1-skeleton** | slide-by-slide skeleton, stage tables, design + data decisions | Artur approves skeleton |
| 2-engine | extract the v25 engine (Reveal, KaTeX, fonts, CSS, motion toggle, sync-render pattern) into an authoring source + single-file packer + checker | empty v25-look deck builds into one HTML |
| 3-geometry | exporter that runs the real library calls on the fieldbook synthetic grid (16×8×6, 50 m × 50 m × 15 m) and writes per-stage geometry + measured numbers to `models.js`; checks that the numbers equal the fieldbook pages | owner runs exporter; numbers match |
| 4-framing | opening, challenge, proposal, delivered map, libraries, corner-point words, chooser hub | v1 delivered for look-and-feel |
| 5-workflows | the nine workflow animations + NNC validation + limits + Part 1 scorecard, in three batches | each batch delivered as vN |
| 6-da-slot | Part 2 frame for Sławomir + an authoring guide (how to drop figures / write a slide) | Sławomir confirms slot |
| 7-review-deliver | checker green at every stage, stage images reviewed by eye, final delivery | Artur sign-off |

Each delivered version is its own file (`Ideation-Challenge-vN.html`); earlier versions stay untouched.
