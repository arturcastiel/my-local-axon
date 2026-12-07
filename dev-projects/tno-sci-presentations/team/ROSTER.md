# Team roster — tno-sci-presentations

All seats are **senior**. Councils are **advisory only**: Artur signs off every gate.
`challenger` (master) sits on every gate.
Evidence for new seats: `research/*.md` (deep search 2026-11-09: live job postings, ESCO / O*NET / SFIA 9, verified docs and versions).

## Seats

### New: promoted to catalog 2026-11-09 (see `seats/README.md`)

| Slug | Title | Domain | Grounding |
|---|---|---|---|
| presentation-designer | Senior Presentation Designer (Scientific & Technical Talks) | design | 6 postings (A&M, Vercel, BNY, AstraZeneca, Klick, Meharry); Alley, Duarte, Naegle 2021 |
| brand-identity-designer | Senior Brand Identity Designer / Brand Guardian | design | 4 postings (IONOS, Kickbase, Snorkel AI, NOISE Amsterdam); Wheeler; Frontify |
| ooxml-template-engineer | Senior PowerPoint / Office Open XML Template Engineer | software | 4 postings (Raymond James, Shield, Vercel, Guidehouse); ECMA-376; python-pptx issue history |
| revealjs-engineer | Senior Reveal.js / HTML-Presentation Front-End Engineer | software | maintainer profiles + reveal.js 6 source/issues (postings: follow-up) |
| scientific-typesetting-specialist | Senior Scientific Typesetting Specialist (LaTeX / MathJax / Office Math) | science | MathJax 4 docs/releases, BIPM SI Brochure, NIST SP 811 |
| accessibility-specialist | Senior Digital Accessibility Specialist (Documents & Web Slides) | design | 5 postings (Royal London, Solirius, Materna, Marsh, Kadaster); WCAG 2.2, EN 301 549 V4.1.1 |
| plotly-dataviz-specialist | Senior Scientific Data-Visualisation Specialist (Plotly) | science | Plotly/Kaleido docs + releases; Rougier 2014; Crameri 2020 |
| scientific-illustrator | Senior Scientific Illustrator *(bench)* | design | 2 postings (AstraZeneca, Meharry); gap found by research |

### Reused: catalog (`new-axon/axon/workspace/hr-team/catalog/professions/`)

visual-systems-designer · design-systems-architect · information-architect · ui-architect ·
data-visualization-engineer · technical-writer · research-statistician · challenger

## Gates: lead and council

| Gate | Lead | Council (reviewers) | Protocol |
|---|---|---|---|
| G1 1-intake | presentation-designer | brand-identity-designer, information-architect, research-statistician, challenger | debate |
| G2 2-design-system | visual-systems-designer | design-systems-architect, brand-identity-designer, accessibility-specialist, scientific-typesetting-specialist, challenger | consensus |
| G3 3-pptx-template | ooxml-template-engineer | presentation-designer, brand-identity-designer, accessibility-specialist, challenger | adversarial |
| G4 4-pptx-example | presentation-designer | research-statistician, plotly-dataviz-specialist, scientific-typesetting-specialist, technical-writer, challenger (+ scientific-illustrator on demand) | weighted-vote |
| G5 5-revealjs | revealjs-engineer | ui-architect, scientific-typesetting-specialist, plotly-dataviz-specialist, accessibility-specialist, visual-systems-designer, challenger | adversarial |
| Parity | visual-systems-designer | brand-identity-designer, challenger | debate |
| G6 6-process | technical-writer | information-architect, presentation-designer, design-systems-architect, challenger | consensus |

## Council commands (run from `/home/arturcastiel/projects/new-axon/axon`)

```
hr-team --roster brand-identity-designer,information-architect,research-statistician,challenger --protocol debate --task "G1 tno-sci-presentations: are the intake inventory and open decisions complete enough to start the design system?"
hr-team --roster design-systems-architect,brand-identity-designer,accessibility-specialist,scientific-typesetting-specialist,challenger --protocol consensus --task "G2: approve the DTCG token set as single source for PPTX theme, Reveal CSS, Plotly template and MathJax config"
hr-team --roster presentation-designer,brand-identity-designer,accessibility-specialist,challenger --protocol adversarial --task "G3: break the .potx layout/placeholder contract"
hr-team --roster research-statistician,plotly-dataviz-specialist,scientific-typesetting-specialist,technical-writer,challenger --protocol weighted-vote --task "G4: is the example scientific deck honest, legible and correct?"
hr-team --roster ui-architect,scientific-typesetting-specialist,plotly-dataviz-specialist,accessibility-specialist,visual-systems-designer,challenger --protocol adversarial --task "G5: break the offline Reveal.js deck (MathJax, Plotly, PDF export, a11y)"
hr-team --roster brand-identity-designer,challenger --protocol debate --task "Parity: list every visual drift between the PPTX and the Reveal.js deck"
hr-team --roster information-architect,presentation-designer,design-systems-architect,challenger --protocol consensus --task "G6: can a new TNO researcher follow the process guide end to end?"
```

> All 16 seats resolve in the catalog `_REGISTRY.md`, so every `--roster` above is valid. Not committed in new-axon yet.

## Open research follow-ups

- revealjs-engineer and plotly-dataviz-specialist: collect 3–6 real postings by hand. Scripted search was blocked.
- TNO brand values seen on tno.nl (Object Sans / FS Me, #002484 / #123eb7 / #3369ff / #f57118 …) are **unconfirmed**. They must be checked against the bases.
- Font licences (desktop, PPTX embedding, web) for the TNO typefaces: unverified.
- EN 301 549 V4.1.1 EU Official Journal citation and Dutch adoption: unverified.
