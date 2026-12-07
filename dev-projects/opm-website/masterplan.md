# Masterplan — OPM Website (opm-project.org v2)

Proposal: `~/projects/opm-website/docs/PROPOSAL.md` §14. Decided: Hugo · OPM nginx · redesign first.

## Phase graph (directed)

- **1-design** (done: proposal + ADR-001..011) → **2-redesign**
- **2-redesign** (active, in final review): IA validation (logs, card sort, tree test), content strategy, design system, wireframes, hi-fi mock-ups (24 page types), render kit, static HTML/CSS prototype, usability tests (not yet run; R-15) → fix launch scope → **3-foundations**. Exit items: `docs/OPEN-ITEMS.md` (milestone M1).
- **3-foundations** (planned): repo, content contract (schemas/vocab), Hugo skeleton, tokens + ui, CI gates, previews, nginx staging → **4-migration**
- **4-migration** (planned): WXR/REST export, converters, media manifest, `redirects.yaml` + nginx map + redirect suite, parity report, pipermail/apidoc freeze → **5-templates**
- **5-templates** (planned): implement the approved design, living-docs rewrite, `/design/` library, a11y → **6-data-modules**
- **6-data-modules** (planned): releases + manual hub, publications, evidence band + release grid, new-release tooling, data bot → **7-cutover**
- **7-cutover** (planned): freeze, delta, nginx switch, nightly probes, WordPress offline archive → **8-growth**
- **8-growth** (planned): Keyword Explorer, showcases, manual HTML, mailing-list successor, i18n

Phases are added by: code-dev phase new

- **2-redesign**  (predecessors: 1-design)
