# Plan — 2-redesign

Scope (ADR-011): design and specification only. All deliverables are in `~/projects/opm-website/design/`.

1. **Brand:**
   - faithful logo rebuild plus variations (original always shown first);
   - brand sheet;
   - sRGB correction.
2. **Content strategy:**
   - messaging, voice and tone;
   - homepage narrative with 5-second and first-click tests;
   - copy deck;
   - content audit (CSV + findings).
3. **Design system:**
   - `tokens.json` (DTCG) → `tokens.css` with a contrast gate;
   - `base.css` (primitives);
   - `components.css`;
   - pattern library page `/design/`.
4. **IA:**
   - navigation model;
   - 15 page types ↔ Hugo layouts;
   - tree-test plan;
   - wireframe annotations.
5. **Prototype:** static HTML/CSS for all 15 page types, plus partials synced by `tools/build_partials.py`. It is served locally and screenshotted in light, dark and mobile.
6. **Quality:**
   - axe at 0 violations;
   - budgets measured (testing plan);
   - moderated-task script.
7. **Handoff:** prototype → Hugo mapping (partials, layouts, shortcodes, render hooks, front matter, acceptance checklist).
8. **Close:** PROPOSAL corrections, ADRs, Artur's review → launch-scope decision → 3-foundations.

**Build strategy:** homepage first as the reference implementation. Then two parallel agents build the remaining page types against it, without touching shared files. Their new classes are promoted into `components.css` after review.
