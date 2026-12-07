# V6 skeleton review — AXON HR council

2026-11-19 · **Advisory only; human review required.**

**Recommendation: candidate D, the refined proposal-to-proof skeleton.**
Four of four final seats chose D and independently awarded **10/10 on the locked
skeleton-readiness rubric**. This is not human HR approval, measured audience
comprehension, visual QA, a rehearsal result or scientific validation.
**No v6 deck was built. V5 remains the current presentation.**

## What was compared

| Candidate | Story | Trade-off |
|---|---|---|
| A | Project verdict → demonstrations → proof | Best initial project-result spine; opening copy and claim gates needed work. |
| B | Follow COORD/ZCORN/FAULTS into the simulator | Strong interface teaching, but risks becoming a file-format tutorial. |
| C | Follow a fault hypothesis into a tested model | Intuitive journey, but risks conflating distinct demonstration and validation cases. |
| D | Refined A, with B's precise contract and C's explicit case transitions | Recommended; keeps the project argument, capability-first teaching and stronger evidence boundaries. |

## Actual independent scores

Scores below sum R1–R10, with each criterion 0 / 0.5 / 1. The rubric was locked
before the first reviews and not changed between rounds.

| Round / candidate | Presentation design | Reservoir simulation | Project management | Challenger | Mean /10 |
|---|---:|---:|---:|---:|---:|
| 1 / A | 8 | 8.5 | 9 | 9 | 8.63 |
| 1 / B | 7.5 | 8 | 8 | 8 | 7.88 |
| 1 / C | 7 | 8 | 8.5 | 7 | 7.63 |
| 2 / D | **10** | **10** | **10** | **10** | **10** |

Round 1 votes: A 4, B 0, C 0. Three seats recorded substantive repair needs
despite preferring A; these were not erased by the unanimous option choice.
Round 2 votes: D 4, A/B/C 0. No final seat reported a remaining structural defect.
All four retained empirical risks and evidence that could change their advice.

Do not confuse readiness with the protocol's 0–9 comparison scores or confidence.
The final mean comparison score for D is 9/9; deterministic confidence-weighted
voting selects D with aggregate declared confidence 0.89. This is not a measured
89% chance of talk success. Equal initial seat weights; no calibration history.

## How the criticism changed the skeleton

| First-round concern | Repair in D |
|---|---|
| Summary promised but not actually written | Slide 3 now contains three exact, distinct takeaway sentences. |
| Original proposal provenance too implicit | Slide 2 explicitly labels the D1/D2/D3 mapping as a paraphrase; missing original PPTX disclosed visibly. |
| Delivered scope/status too easy to overread | Promise → artifact → evidence → status table; D2 reserved, D3 draft manuscript, additional scope separately labelled. |
| Ambiguous “RUNSPEC/GRID/EDIT wiring” | Checked the actual benchmark generator: FAULTDIM in RUNSPEC; separate grid/FAULTS includes and MULTFLT in GRID. Extract labelled non-runnable and benchmark-specific. |
| One apparent continuous validated case | Figure-level case labels; separate written-file, Norne and 48-cell Flow slides. |
| Contact counts could stand in for proof | Distinct pair, area, independent two-point T and water-balance checks, with bounded claims and no explicit-NNC-input confusion. |
| Early framing and pacing risk | Exact cue times; 22:45 content + 2:15 buffer within provisional 25:00; 14:30 short route + 0:30 buffer. First scientific animation 3:05, first fault demo 4:10 on standard route. |
| Open issues lacked owners and pass conditions | Proposed/unassigned owner ledger; source/release/writer/ECLIPSE/DA/rehearsal/build gates fail closed. |
| Reorganization could discard useful animations | Main/appendix reuse map preserves every v5 scene; endpoints unchanged, DA divider plus three empty frames retained. |

## Remaining risks — not “closed” by 10/10

- The audience and speaking slots are assumptions. Both routes require rehearsal;
  neither comprehension nor pacing has been measured.
- The original PPTX was not relocated. The traceable proposal paraphrase remains
  labelled as such unless the owner supplies/checks the primary source.
- Norne is geometry/file evidence; Flow is a separate bounded 48-active-cell
  benchmark. Commercial ECLIPSE execution remains untested.
- Release status needs rechecking; the teaching writer issue is not claimed fixed.
  Its patch owner and a licensed ECLIPSE validation owner are unassigned.
- Part 2 belongs to Sławomir; manuscript existence does not imply publication.
- Independent roles do not establish independently verified model diversity.
  The concrete models were not exposed; harness defaults were used.

## Method and persistence

Authoritative HR checkout: `/home/arturcastiel/projects/new-axon/axon`.
Call ID: `2026-11-19T135038Z-evaluate-63b597e5`.
Medium council: four catalog roles, mandatory challenger, two sealed rounds,
weighted-vote, equal weights, full audit.

Eight actual host subagent reviews produced eight persisted ballots. First-round
seats did not see each other's outputs. Second-round seats received fresh role
instructions, the original alternatives, a neutral arguments/repairs summary and
D, but no other seat's ballot, score, confidence or vote count. Option order varied
by seat. No fixture/stub council output was used.

The deterministic AXON helpers computed both rounds' metrics, sealed the
aggregation, passed `verify-surfaceable`, and wrote a full audit bundle. Forward,
reversed and a seeded shuffled aggregation all select D. This tests aggregation
order, not the absence of cognitive bias. No independent fan-out receipt or
external model/provenance attestation is claimed.

Canonical project files under `phases/1-skeleton/`:

- `skeleton-v6-alternatives.md`: initial options, evidence contract, locked rubric.
- `skeleton-v6-recommended.md`: D, full slide map, exact opening, short route and gates.
- `v6-hr/round1-*.json`, `v6-hr/round2-*.json`: eight authentic seat ballots.
- `v6-hr/round2-brief.md`: neutral revision/argument summary.

Full private audit:
`/mnt/c/projects/axon/my-axon/hr-team/councils/2026-11-19T135038Z-evaluate-63b597e5/`
contains decision, manifest with sealed verdict and source hashes, full transcript,
events and verified SHA-256 checksums.

Validation completed: eight ballot schemas/ranges/rubric lengths, exact score sums,
real helper surface gate, audit-file hashes, frozen v4 HTML and shared v5
data/exporter fingerprints, and absence of v6 source/HTML. No browser check was
needed or claimed for this documentation-only round.

**Next gate: owner skeleton approval, not automatic implementation.**
