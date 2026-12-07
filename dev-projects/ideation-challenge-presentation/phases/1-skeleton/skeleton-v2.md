# Skeleton v2 — workflow-oriented, concise (18 slides)

Owner feedback on v1 (39 slides): structure not good; orient through the workflows; each slide animates the grid, the fault and the projection being found; far more concise.
All animations run on the fieldbook synthetic grid (16 × 8 × 6 cells, 50 m × 50 m × 15 m, top 2000 m), using the authored inputs of `tools/figures/workflows.py`. All numbers are from the fieldbook pages.

| # | Slide | Animation (→ = one step) | Result on screen |
|---|---|---|---|
| 1 | Title | static | title · Artur Castiel Reis de Souza, Sławomir Szklarz · TNO Ideation Challenge 2026 |
| 2 | What we proposed, what we deliver | D1 / D2 / D3 cards → each flips from proposed to delivered | D1 → libraries + 9 workflows (Part 1) · D2 → ES-MDA (Part 2) · D3 → manuscript v4 |
| 3 | Three libraries, nine workflows | decision tree grows: grid + fault → "change the grid?" no → 1, 2, 7 → yes, "what moves?" → 3, 4, 5, 6, 9 → a deck → 8; each box links to its slide | cpg2unstructured 0.4.0 → fault-projections 0.4.0 → cpg-fault-fieldbook |
| 4 | W1 Stair-step projection | plan grid → trace (170,70)→(610,330) drawn → 15 faces light one by one → three shifted traces, the staircase jumps | 15 faces · 750 m for a 511 m trace (1.47×) · no corner moves |
| 5 | W2 Full 3D projection | section J=4 → 45° plane → top trace only: 8 vertical faces at x=300 → 3D: staircase follows the dip | 48 X + 16 Z faces · grid unchanged · cannot be slid → W9 |
| 6 | W3 Deformation | plan: staircase → target pillars → pillars glide onto the trace → faces regenerated → section: pillars tilt into a dipping plane | ≤29 m in plan · 15 faces · 0 m depth change · ≤72 m tilt |
| 7 | W4 Fault slide | section, fault x=400 → east block drops 20 m → opened faces glow | 8 faces opened, 0 unexpected · COORD identical |
| 8 | W5 Slide + pillar shift | A: pillars fit a 60° plane → slide 15 m · B: dip to 60° → slide 15 m · OPM Flow check | A: 0 unexpected, vol ≤2.05 % · B: 60.0°, vol ≤21.7 % / ≤11.1 % · NNCs correct (OPM Flow 2025.10; A fits 63.9–67.7°; ECLIPSE not run) |
| 9 | W6 Set a dip angle | vertical fault → tilts to 60° (hanging wall rigid, footwall fades) → with decay=150 m | 60.0° · vol ≤21.65 % · 15° refused, 30° passes · bisect: 45° for 35° |
| 10 | W7 Fault zones | fault x=400 → ±100 m band lights → dip whole domain → dip inside zone | 96 + 96 cells · 480/768 move → 192 move, 0 outside |
| 11 | W8 A field deck, end to end | deck on disk → read FAULTS → apply 3–7/9 → separate INCLUDE files → into the simulator · Norne zones figure | Norne: E_01 5 m, BC 3 m, 8 faces · E_01 60.000000° · 61 faults, 0 of 108,203 cells outside move |
| 12 | W9 Slide a 3D surface | vertical wall slides 10 m → blind wall tapers → 45° plane refused → route A / B succeed → horizontal refused | 48 X, 10 m · 24 faces, 10/7.5/2.5/0 m · A 45.1°, B 45.0° (≤15 m off), 15 m · 64 Z, refused |
| 13 | Part 1: delivered, open, limits | static | delivered: 3 libraries, 9 workflows, 33 lessons, NNC check · open: fault-projections 0.5.0, FAULTDIM fix, ECLIPSE · hard limits: dipping staircase, horizontal fault |
| 14 | Part 2 · Data assimilation (Sławomir) | divider | — |
| 15–17 | Reserved for Sławomir | empty | — |
| 18 | Closing | static | thanks · contacts · repos |
