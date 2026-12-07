# Feature-first storyboard — draft for the next deck version

## Owner direction

Reorganize the presentation around what the library operations do, then show
how those operations combine into workflows. Keep the existing animations and
leave the data-assimilation section open for Sławomir. The delivered v3 stays
untouched.

## Story principle

Teach the audience a small set of verbs before showing complete recipes:

1. **Project** a fault onto a fixed grid.
2. **Mark** a zone around a fault.
3. **Fit** grid pillars to a fault.
4. **Tilt** pillars to set dip.
5. **Slide** depths to apply throw.
6. **Integrate and check** the result in a field deck and simulator.

This is a capability story, not a catalog of every Python symbol. Keep each
animation's computed endpoints and existing scientific claims; the animations
between computed states remain illustrations.

## Proposed running order

### Opening — the problem and the grid

1. **Title** — retain the v3 cover.
2. **What was promised** — retain the proposal-to-deliverable animation; tee up
   the distinction between changing the fault and updating it from data.
3. **The grid** — retain the animated 3D grid/fault vocabulary.
4. **A fault in, files out** — retain the animated input/output explanation.
5. **Capability map** — refit the existing static summary as a map of the six
   verbs above, showing each operation's input and output.

### Part 1A — describe the fault without changing the mesh

6. **Project a map trace** — reuse workflow 1's staircase animation; make clear
   that the grid stays fixed. The output is a list of fault faces, not moved
   corners.
7. **Project a 3D surface** — reuse workflow 2's plane-to-faces animation;
   distinguish it from using only the top trace. Mesh geometry stays unchanged.
8. **Mark a fault zone** — reuse workflow 7's zone animation to show the
   selected cells. Computing or writing the zone does not change the mesh.
   Its existing tilt comparison previews a later use: the dip operation,
   not the zone itself, moves the corners.

### Part 1B — change the mesh geometry, keeping the same cells

9. **Fit pillars to a fault** — reuse the adaptation portion of workflow 3.
   Pillar coordinates change to follow the target geometry.
10. **Set the dip** — reuse workflow 6's tilt, decay, and validity animation.
    Pillar coordinates change to impose an angle.
11. **Apply throw** — reuse workflow 4's depth-slide animation and opened-face
    check. Corner depths change along the pillars; pillar coordinates stay.

Keep the function explanations compact: what goes in, what changes, what is
written, and one important limit. Give each slide a persistent badge:
**mesh unchanged**, **pillars change**, or **corner depths change**. These
refer to geometry, not unchanged flow behaviour: projecting a fault can change
flow barriers without moving a corner. Keeping the same cells also does not
guarantee unchanged contacts across a fault after sliding.

### Part 1C — combine the capabilities

12. **Nine-workflow chooser** — move the existing animated chooser here. It
    becomes the bridge from the capability atlas to complete recipes; keep its
    animation and make the transition explain that the following examples
    combine the operations just shown.
13. **Dip and slide: two routes** — reuse workflow 5 to compare fit-then-slide
    with tilt-then-slide.
14. **Slide a 3D surface** — reuse workflow 9 to show when direct sliding works,
    when it is refused, and the two valid combined routes.
15–18. **Four composed fault networks** — retain the existing animated
    graben, T-junction, relay-ramp, and crossing examples. Make the shared chain
    explicit: fit pillars → set dip → apply throw (workflows 3 → 6 → 4).
### Part 1D — integrate, validate, and state the limits

19. **Use the operations on a field deck** — reuse workflow 8; emphasize that
    the input deck is read, new files are written, and the deck itself is not
    rewritten. Whether the output mesh changes depends on the selected
    operation; file integration is not a third kind of mesh transformation.
20. **Check the result in a simulator** — retain the NNC/flow-check animation
    as validation, not as another library capability.

21. **Delivered, open, and limits** — retain the v3 promise/delivery animation,
    placed after the audience has seen the examples.

### Part 2 — data assimilation (Sławomir)

22. **Part 2 divider** — retain the existing handoff to Sławomir.
23–25. **Reserved Part 2 slides** — keep generic empty frames. Do not write
    data-assimilation methods, results, or conclusions on Sławomir's behalf.
26. **Closing** — retain the existing close.

## Reuse and transition rules

- Reorder/reframe existing animated material; do not redraw it as static
  diagrams or duplicate the same full animation in both halves. In particular,
  keep the nine-workflow chooser animation and move it after the capability
  demos.
- The capability map and section dividers explain the new logic; workflow
  numbers remain secondary cross-references.
- Organize individual functions into mesh-unchanged and mesh-changing groups,
  then show combinations, integration, and validation. Workflow numbers stay
  secondary. Reserve the label Part 2 exclusively for data assimilation.
- Keep each composed example's measured values tied to its existing data and
  source notes.
- Treat this as a storyboard proposal. Do not build, export, or run the deck
  checker; those are owner-run actions under the phase prohibitions.
