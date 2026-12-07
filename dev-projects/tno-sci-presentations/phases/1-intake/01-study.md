# Study — 1-intake

_Run: code-dev study · 2026-11-09 · base: `input/bases/Opm-LGR-2025.pptx` (sha256 f43cb1f2…0039, 16.5 MB, read-only)_

## Brief (Artur)
The base deck is **reference, not a spec**. It "does not need to be 1 to 1". The senior design seats must
**study it and design** a professional TNO scientific template:
PPTX `.potx` + example deck, and a Reveal.js deck (HTML/CSS/JS + MathJax + Plotly) in the same visual language.

## Inventory of the base
| Item | Finding |
|---|---|
| Size | 13.333 × 7.5 in (16:9, 12192000 × 6858000 EMU). Matches the Reveal canvas of 1280 × 720 at 96 px/in |
| Masters / layouts | 1 master, **1 layout** ("Title Slide"). All 16 slides use it and are positioned by hand with free text boxes |
| Theme | **Default "Office Theme"**: Calibri / Calibri Light, Office 2007 colours (4F81BD…). Not branded |
| Fonts in use | Bahnschrift / Bahnschrift Light / SemiLight (titles, tags), Calibri, Arial, Aptos (body, inconsistent). None embedded |
| Brand colours (measured from the assets) | TNO blue **#123EB7** (header rule, corner marks, footer bar, tags). Gradient stop #879DDA, also #002060 (navy) |
| OPM palette (measured from the logo) | purple **#460062**, ochre **#CD9022**, green **#47763A** |
| Ad-hoc colours | #FF0000 (emphasis, PROD wells; 49×), pure #00FF00 / #FFFF00 (Venn diagram), theme accent5 (INJ wells) |
| Brand furniture | TNO corner triangle top-left and bottom-right (image3.png/image4.svg); footer gradient bar + "TNO innovation for life" (image1/image2); full-width header rule (image5/image6); OPM logo top-right (image7, 4131 px); TNO black wordmark (image8/image9) |
| Section tag | Rounded "pill" of #123EB7, Bahnschrift 16 bold, at (0.68 in, 0.99 in). Acts as a kicker / section marker |
| Content | Title → Agenda (pills) → Overview → Team (Venn) → 3× visualization (EGRID/INIT) → 6× wells (grids 5×5 / 73 / 625 cells, pressure and saturation GIF animations) → Conclusions → closing (duplicate of the title) |
| Science objects | **No** equations (OMML), **no** charts, **no** tables. Grids drawn as 2450+ freeform shapes per slide (slides 9–10). 8 animated GIFs (1113×1029, 1500×600) |
| Notes / a11y | **No** speaker notes, **no** alt text (descr), titles are not in title placeholders, so the reading order is broken |
| Motion | Transition on slide 10, animations on slides 10, 12 and 14 |
| Leftovers | `[trash]/` folder in the zip, `changesInfos`, Portuguese shape names ("Retângulo de cantos arredondados") |

## What to keep (brand DNA)
1. TNO blue #123EB7 as the single brand anchor, plus the corner-triangle motif and the footer bar with the wordmark.
2. Co-branding: TNO is the host brand and a **partner logo slot** takes OPM (or SINTEF, etc.).
3. The kicker / section-tag idea, which tells the audience where they are in the talk.
4. A clean white canvas with a technical, DIN-like typeface feel (Bahnschrift).

## Gaps the template must fix
- Build a real theme (clrScheme / fontScheme) and a full layout set. Today there is one layout plus manual boxes.
- Put titles in title placeholders, plus alt text, reading order and notes (WCAG 2.2 AA / EN 301 549).
- Science support: equations, charts, captions and references, units, colour-blind-safe data colours (not FF0000 / 00FF00).
- Use one font strategy across PPTX and HTML. Bahnschrift is a Windows system font and not licensed for web embedding,
  so the web needs an OFL DIN-like substitute (candidate: **Barlow**). TNO's own Object Sans is commercial and not supplied.
- Use vector figures over thousands of freeforms; prefer video/MP4 or Plotly over GIF where it fits.

## Tooling found
python-pptx 1.0.2, lxml, Pillow · node 24 / npm · headless Chromium (Playwright and Puppeteer caches) · internet: yes ·
sudo: **no** (so no apt LibreOffice; candidate: LibreOffice AppImage, extracted) · Windows fonts reachable at `/mnt/c/Windows/Fonts`
(Bahnschrift, Calibri: local rendering only, never redistributed).

## Open decisions (go to G1 / G2)
- D1 Web font: Barlow (OFL) vs system-stack fallback to Bahnschrift.
- D2 Math output: MathJax SVG vs CHTML in Reveal; PPTX equations as native OMML vs SVG+alt.
- D3 Partner logo policy (OPM shown on all slides vs on the title only).
- D4 Real `input/data/` is empty, so example charts use **labelled synthetic** data plus the real cell counts (25 / 73 / 625).
