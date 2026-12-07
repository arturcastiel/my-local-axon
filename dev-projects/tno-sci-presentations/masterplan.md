# Masterplan — TNO Scientific Presentations — PPTX + Reveal.js template system

## Process flowchart (with specialist council gates)

```mermaid
flowchart TD
    IN_DATA[/"input/data — Artur"/] --> P1
    IN_BASES[/"input/bases — Artur"/] --> P1

    P1["1-intake<br/>lead: presentation-designer"] --> G1{"Gate 1 council<br/>brand · IA · stats · challenger"}
    G1 -- "gaps in bases" --> IN_BASES
    G1 -- "pass + Artur sign-off" --> P2

    P2["2-design-system<br/>lead: visual-systems-designer"] --> TOK[("design tokens<br/>DTCG JSON — single source")]
    TOK --> G2{"Gate 2 council<br/>systems · brand · a11y · typesetting · challenger"}
    G2 -- "contrast / brand fail" --> P2
    G2 -- "pass + Artur sign-off" --> P3
    G2 -- "pass + Artur sign-off" --> P5

    subgraph PPTX ["PPTX track"]
        P3["3-pptx-template<br/>lead: ooxml-template-engineer"] --> G3{"Gate 3 council<br/>presentation · brand · a11y · challenger"}
        G3 -- "pass" --> P4["4-pptx-example<br/>lead: presentation-designer"]
        P4 --> G4{"Gate 4 council<br/>stats · plotly · typesetting · writer · challenger"}
    end

    subgraph WEB ["Reveal.js track"]
        P5["5-revealjs<br/>lead: revealjs-engineer"] --> G5{"Gate 5 council<br/>ui · typesetting · plotly · a11y · visual · challenger"}
    end

    G3 -- "fix" --> P3
    G4 -- "fix" --> P4
    G5 -- "fix" --> P5

    G4 -- "pass" --> PAR{"Parity gate<br/>PPTX ↔ Reveal.js<br/>visual · brand · challenger"}
    G5 -- "pass" --> PAR
    PAR -- "drift → fix tokens" --> TOK
    PAR -- "pass + Artur sign-off" --> P6

    P6["6-process<br/>lead: technical-writer"] --> G6{"Gate 6 council<br/>IA · presentation · systems · challenger"}
    G6 -- "fix" --> P6
    G6 -- "pass" --> OUT[/"Deliverables:<br/>.potx · example .pptx · Reveal.js deck · process guide"/]
    OUT --> SIGN(("Artur final sign-off"))
```

## Phase graph (directed)

| Phase | Status | Output | Lead | Council reviewers (gate) |
|---|---|---|---|---|
| **1-intake** | active | study of data + bases; brand/content inventory; open decisions | presentation-designer | brand-identity-designer, information-architect, research-statistician, challenger |
| **2-design-system** | planned | `tokens/*.json` (DTCG) → PPTX theme XML, CSS vars, Plotly template, MathJax config | visual-systems-designer | design-systems-architect, brand-identity-designer, accessibility-specialist, scientific-typesetting-specialist, challenger |
| **3-pptx-template** | planned | `.potx` with masters, named layouts, stable placeholder idx | ooxml-template-engineer | presentation-designer, brand-identity-designer, accessibility-specialist, challenger |
| **4-pptx-example** | planned | example scientific `.pptx` (charts, equations, figures, notes) | presentation-designer | research-statistician, plotly-dataviz-specialist, scientific-typesetting-specialist, technical-writer, challenger |
| **5-revealjs** | planned | Reveal.js deck: HTML + CSS + JS + MathJax + Plotly.js (offline-capable) | revealjs-engineer | ui-architect, scientific-typesetting-specialist, plotly-dataviz-specialist, accessibility-specialist, visual-systems-designer, challenger |
| **Parity gate** | planned | side-by-side PPTX ↔ Reveal.js diff report | visual-systems-designer | brand-identity-designer, challenger |
| **6-process** | planned | end-to-end process guide (inputs → both outputs) | technical-writer | information-architect, presentation-designer, design-systems-architect, challenger |

Edges: 1-intake → 2-design-system → {3-pptx-template → 4-pptx-example, 5-revealjs} → Parity gate → 6-process.

## Team

Full roster, seat files and council commands: `team/ROSTER.md`. Project-local seats: `team/seats/*.md`.
Councils are **advisory only** — every gate needs Artur's sign-off. `challenger` sits on every gate.

Phases are added by: code-dev phase new
