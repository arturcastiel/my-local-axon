# V10 story skeleton — "Make the fault a parameter"

Companion to `skeleton-v10.md` (slide skeleton). 2026-11-24.
**Skeleton only — owner approval required before any v10 source or HTML. v9 stays current and frozen.**

## Logline

Fault positions in our models are uncertain. In a corner-point grid, though, the fault is
built into the mesh, so data cannot move it. We made fault geometry a set of parameters:
**position, dip and throw**. They write valid model files that the simulator reads exactly as
intended. That gives data assimilation (Part 2) something to update.

## Question and answer (the frame of the whole talk)

- **Opens (slide 2):** *What if the fault is not where our model puts it?*
- **Closes (last slide):** *Then we can move it — and test it.*

The question is kept from v7 (ADR-010). V10 makes it pay off: every act answers one part of it.

## Three threads that carry the story

| Thread | Seeded | Developed | Paid off |
|---|---|---|---|
| **The question** | Slide 2 | Re-asked in four one-line "beat" slides (8, 11, 16, 20) | Closing slide answers it |
| **Three parameters: Position · Dip · Throw** | Cover chips | Named as our answer (6); turned one at a time (12–14); combined (17–19) | Handed to Part 2: "which values fit the data?" (24) |
| **Workflow spine: Apply → Export → Simulate → Check** | Plan slide (7) | Small progress strip on every Part 1 slide (replaces section eyebrows) | Returns with four ticks on slide 23 |

Recurring numbers (one per act, so the audience remembers):

- **1.47× → 1.06×:** the staircase length versus the fitted fault.
- **0 corners outside the zone.**
- **10 / 10 contacts match Flow.**

## Arc

| Act | Slides | Time | The audience leaves the act knowing |
|---|---|---|---|
| **I · Why it is hard** | 1–7 | 0:00–5:20 | The fault is uncertain, but the mesh holds it still. Our answer: parameters, tested in four steps. |
| **II · Apply: turn the parameters** | 8–19 | 5:20–14:00 | (a) Keeping the mesh gives a staircase. (b) Moving the mesh sets position, dip and throw, locally if needed. (c) The same steps build fault networks. |
| **III · Export, simulate, check** | 20–23 | 14:00–17:50 | The written files and the simulator both receive the intended fault, within stated limits. |
| **IV · Handoff and close** | 24, 28 | 17:50–18:10, then the closing | Part 2 can now update the parameters from data. |

## Beat sheet

The spoken transition replaces every on-screen "Next: …" line from v9.
Headlines are the on-slide assertions; transitions go in the speaker notes.

| # | Audience question | Headline (what the slide says) | Spoken transition to the next slide |
|---|---|---|---|
| 1 | What is this about? | Updating fault position … (title) · *From a fault hypothesis to a model we can test.* | "Let's start with the problem." |
| 2 | Why should I care? | **What if the fault is not where our model puts it?** | "Data could tell us where it is. But first: how does a fault live inside a model?" |
| 3 | What is the model? | **A corner-point grid: cells hang on straight pillars.** | "Now put a fault into it." |
| 4 | Where is the fault? | **In the model, a fault is a set of named cell faces.** | "And when the layers are offset across it …" |
| 5 | Why does its geometry matter? | **Offset decides which layers touch across a fault.** Final line: *To move a fault, we must move it in the mesh — not on the map.* | "That is the obstacle this project tackled." |
| 6 | What did you propose? | **Our answer: make fault geometry a model parameter.** | "Here is how we test that idea, in four steps." |
| 7 | How will you show it? | **Four steps: apply, export, simulate, check.** | "Step one, apply. The simplest option first: don't touch the mesh." |
| 8 | — beat | **Can we move the fault without moving the mesh?** | — |
| 9 | Does that work? | **A trace picks cell faces; the mesh stays put.** | "Real faults dip …" |
| 10 | And at depth? | **A dipping fault needs faces at every depth.** | "But a staircase cannot slide." |
| 11 | — beat | **What if the staircase is not enough?** *Let the mesh follow the fault.* | — |
| 12 | Parameter 1? | **Position: fit the pillars to the fault.** (1.47× → 1.06×) | "Position fixed. Now its steepness." |
| 13 | Parameter 2? | **Dip: tilt the pillars to a prescribed angle.** | "Dip sets the slope; throw moves the layers." |
| 14 | Parameter 3? | **Throw: offset the layers across the fault.** | "Each edit acts on the whole grid — unless we confine it." |
| 15 | Can I limit the change? | **A zone keeps the change local.** (0 outside) | "One fault, one parameter at a time. Real faults need all three, and come in networks." |
| 16 | — beat | **Do the parameters work together?** | — |
| 17 | Dip and throw together? | **To offset a dipping fault, set its dip first.** | "Now two faults." |
| 18 | A network? | **Graben: two faults, the middle block drops.** | "And three that cross." |
| 19 | A harder network? | **Three crossing faults: six blocks, same three steps.** | "The pictures look right. But …" |
| 20 | — beat | **Did the model receive the fault we intended?** | — |
| 21 | Are the files right? | **Export writes new files; the original deck is only read.** | "Files are right. Does the simulator see the same contacts?" |
| 22 | Does the simulator agree? | **The simulator finds exactly the contacts we predicted.** (10 / 10) | "So, back to our four steps." |
| 23 | What was delivered? | **Apply, export, simulate, check: demonstrated.** | "We can now move a fault and test it. What we cannot yet say is *where it should be*. That is data assimilation." |
| 24 | Who answers *where*? | **Part 2 · Data assimilation** — *The fault is now a set of parameters. Which values fit the data?* | Hand over to Sławomir. |
| 28 | So what? | **What if the fault is not where our model puts it? Now we can move it — and test it.** | — |

## What changed in the story versus v9

1. **Problem before proposal.** The grid, fault and contact slides now explain *why the
   problem is hard* (Act I). In v9 they came as a primer *after* the summary.
2. **The workflow is the spine.** Apply/export/simulate/check moves from slide 26 to slide 7
   and organizes the talk. Slide 23 closes it.
3. **One vocabulary: three parameters.** Fit = **position**, tilt = **dip**, slide = **throw**.
   The zone is a confinement tool, not a parameter. Function names stay in notes and the appendix.
4. **The proof closes the loop.** V9's delivery audit (25) and workflow (26) merge into one
   "four steps demonstrated" slide, with its limits.
5. **Every transition is spoken.** No slide carries a "Next:" line.

## Claims boundary (unchanged; mostly spoken, not printed)

- Every number comes from the stored library cases, the fieldbook or paper v4.
  Intermediate motion is illustration (notes).
- The fixed-grid and moving-grid cases are separate labelled cases, not one continuous simulation.
- The Flow evidence is one small benchmark (6 × 2 × 4). It is not a field-model validation.
  ECLIPSE is untested. These two limits **stay visible** on slide 23.
- Part 2 content is Sławomir's. His three slots stay empty. Our handoff only *poses* his question.
- The challenge sketch is labelled **schematic**. CO₂/geothermal are motivation, not results.
