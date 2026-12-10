# Implementation Log — Water in the compositional flash (Henry's law + fugacity) for OPM

## SESSION START — 2026-11-25T10:23:11Z
project:        ph-flash-water
phase:          1-study
workflow-step:  build
branch:         main

## Entries

## 2026-11-25 — project created (code-dev new)
- Owner: use the PH-Flash deck (v34 and its iterations) as the basis for a new project describing how to add water
  to the flash — Henry's law, maybe fugacity — study the literature hard, describe every step, answer every
  question; the basis for the later OPM implementation.
- Scope confirmed (form): all five deliverables; physics = Henry's law gas solubility, water fugacity in gas/oil,
  three-phase stability + split, salinity (Setschenow/brine), thermal (water + dissolution enthalpy in P–H flash),
  comparison with SW-EOS and γ–φ; components CO2, CH4, N2, H2; codebase /home/arturcastiel/projects/ph-flash-water;
  fresh opm-common clone yes; basis = "the more complete version" → v34 (word count 11,990 vs 11,986/11,965 for
  v35/v36; v35–v36 only neutralise attribution).
- Codebase scaffolded (git main, c7be5bc): basis/ (v30–v36 read-only + SHA256SUMS), lit/, method/, proto/, spec/, deck/, ref/.
- opm-common master cloned read-only: /home/arturcastiel/projects/opm/opm-common-master (30fa09d, 2026-11-25).
- Literature threads launched (research agents): Henry/φ–H; SW-EOS + γ–φ + E300 GASWAT/CO2STORE; three-phase
  flash with water; thermal consistency + validation data.

## 2026-11-25 — study material in; 01-study.md written (gate pending)
- OPM reference studied (opm-common 30fa09d): no water in the compositional flash (`waterCompIdx = -1`,
  `numMisciblePhases = 2`, PTFlash.hpp:755 "todo: take care of water!"); black-oil water pieces (HenryIapws,
  Brine_CO2, Brine_H2, H2O IF97). Shadow index: 8 files. Codebase notes: ref/opm-reference.md, ref/basis-v34-outline.md.
- Four literature reports saved (codebase lit/raw/01–04) + synthesis lit/README.md (commit on main).
- Verified in code: `HenryIapws.hpp` returns K_D·p_sat (not k_H); Michaelides a00 −9633.6 in Brine.hpp:169 and
  BrineDynamic.hpp:207 vs +9633.6 in BrineCo2Pvt.hpp:869, BrineH2Pvt.hpp:630, BrineCO2FluidSystem.hpp:593.
- Closest published template: hybrid-EoS flash (Wapperom, Heringer, Nichita & Voskov 2026, DARTS).
- 01-study.md: goal, 5 priorities, constraints, 12 open questions; AXON 8/10; user rating pending.

## 2026-11-25 — phase 1 gate passed; phase 2-literature opened
- Artur 10/10 (AXON 8/10). Owner: "also check DARTS to see how they do" → added as priority 6 and as step 1 of
  phase 2. PDFs: Artur will try to download; DOI list written (codebase lit/pdf/DOI-LIST.md, 29 DOIs, all checked
  against Crossref; 12 priority A, 17 B; 4 open access).
- Deviation recorded: next phase is 2-literature (masterplan), not the program default 2-plan.

## 2026-11-25 — phase 2: DARTS code study done
- open-DARTS darts-flash cloned read-only (/home/arturcastiel/projects/darts/darts-flash @ 328dc49, Apache-2.0;
  the main open-darts repo has no flash). Two explore passes; synthesis codebase lit/darts.md (commit on main).
- How DARTS does it: one EoS per phase slot (AQ restricted to x_H2O ∈ [0.6, 1]); Jager water + Ziabakhsh gases;
  RR convex transforms (2 phases) / convex-Q negative-flash minimisation (>2); analytic implicit derivatives;
  P–H transitions as a lever-rule mixture with T pinned; aqueous H from ∂lnφ/∂T on the ideal-gas datum.
- Hand-checked: H2O–gas kij CO2 0.19014, N2 0.32547, C1 0.47893, no H2 (→0), no source; H2 λ/ξ copied from N2;
  water-volume correlation frozen at 50 °C (ziabakhsh.cpp:247).
- Open-access PDFs (Wapperom 2026 etc.) are blocked here by HAL's bot challenge → Artur downloads all from DOI-LIST.md.

## 2026-11-25 — phase 2: Wang et al. 2026 read (first primary text)
- PDF supplied by Artur (/mnt/c/henry/) → codebase lit/pdf/wang-2026.pdf (PDFs gitignored); note lit/papers/wang-2026.md;
  check script lit/checks/wang2026_kcheck.py (commit 483ed0b on main).
- Reproduced the paper's K at 343.15 K / 17 MPa within 0.7 % (CO2 51.7/52, H2 199/198, CH4 438/440, N2 442/442):
  Tables 1–3 read as actual = printed × column factor (b(CO2) = 1.79e-3, not 1.79e3).
- Eq. 12 printed as ln, but Table 5 coefficients behave as log10 (vs Duan–Sun CO2 and Li 2018 H2); open — reproduce
  Fig. 7/Table 11 in proto or ask the authors. Eq. 14 (brine water activity) reads correctly.
- Pitfall found: Chou psat below IAPWS psat → first Poynting node on the vapour branch → K 3.9× high.
- H2–water k_ij 0.45 (fills the DARTS gap); DARTS N2 0.325 is the outlier against 0.48/0.4778.
- Henry fits for H2/N2 stop at 353/348 K → for the thermal range prefer IAPWS G7-04 k_H; Wang's other pieces are separable.

## 2026-11-25 — Wang Eq. 12 settled; water deck v01 delivered (deviation: deck during phase 2)
- Table 13 reproduced (CO2 in mixed brine): 0.538 mol/kg with log10 vs paper 0.53, exp. 0.55; ln gives 0.817 →
  Eq. 12 coefficients are log10 (issue 1 resolved). New issue 8: Eq. 14 summed per ion fails for mixed brines
  (ln a_w = −1213 for the Table 13 brine; single salts fine). Commit dbd2255.
- Deck v01 (owner request: continuation of the PH-Flash presentation, animations, Henry's law, brine): 34 slides,
  12 animations, 5 parts (why water · Henry's law · brine · flash with water · checks/next). Runtime/theme/fonts
  reused read-only from basis v34 (SHA-checked). All numbers from deck/data/gen_deck_data.py (Wang tables,
  IAPWS G7-04 [check value −1.7508 reproduced], IAPWS-95, PR). Heat of solution CO2 −19.06 → +5.26 kJ/mol
  (25 → 200 °C) agrees with raw/04. Mixing-cell chromatography: outlet CH4/N2 first, H2 peak, then CO2.
- Checks: 77 stages rendered, no page errors/overflow; 43 animated transitions played with motion on.
- Delivered: C:\manipulation\ph-flash-water\PH-Flash-Water-v01.html. Commit 4d26454 (codebase main).

## 2026-11-25 — study guide v01 delivered (deviation: method-type document during phase 2)
- method/study-guide.md + out PDF (46 pp., A4, deck fonts/KaTeX): Part I concepts (fugacity conventions; water phase
  factor by factor; PR side + water k_ij; K-values; gas–water flash; explicit water stability [derived, tm = 1 − ΣW];
  three-phase RR on convex Q; brine in the flash; energy: van 't Hoff, datum shift 2547.98 kJ/kg, φ_s, saturation-path
  term, boiling jump + lever rule); Part II OPM mapping (verified file/line facts incl. checkStability_ calling CubicEOS
  directly, MixtureEnthalpy closed-form residual, Co2BrineFluidSystem as template), 11-step implementation order with
  dependencies (Track A aquifer storage / Track B oil), test catalogue (pinned numbers), traps checklist, decisions D1–D12.
- New computed numbers (guide_numbers.py): IAPWS G7-04 at 300 K (H2 1.9702, CH4 1.4034, N2 2.1716; CO2 −1.7508 =
  guideline), φ_s IAPWS-95 (0.993 at 70 °C, 0.918 at 200 °C → decision to keep φ_s), stability cases, satPath term.
- Delivered C:\manipulation\ph-flash-water\PH-Flash-Water-study-guide-v01.{pdf,html}. Commit ea7066f.

## 2026-11-25 — study guide v02 (wide edition) for the owner's 3440×1440 monitor
- Monitor read from Windows (PowerShell): DISPLAY1 3440×1440, 96 DPI (100 %), Intel Iris Xe.
- method/out/study-guide-v02-wide.html (7.1 MB, offline): ≥3000 px four zones — contents (scroll tracking, read/active
  marks) | text 1000 px | deck slide of the section being read (77 stages, WebP 1600×900, steppable with [ ], slide
  tabs , . ; L = live deck iframe via #/id/fragment, P = pin) | check yourself (answers hidden, A = all) over the
  notation table. 2200–2999 px: three zones (panel under the slide); below: two/one.
- Tested 3440×1300, 2560×1300, 1920×1000: no page errors, no horizontal overflow, live hash #/boiling/2 works.
- Fix: appendix C answers Q2/Q5/Q11 rendered lists inline (pandoc needs a blank line) → rebuilt v01; delivered as
  PH-Flash-Water-study-guide-v01.1.pdf (v01.pdf locked open on Windows). Commit 8b8445e.

## 2026-11-25 — study guide v03 + deck v02: OPM ledger, DARTS, P–T framing, Henry vs EoS, flash before/now
- Owner requests: DARTS section; water serves the P–T flash too; generality for mixtures; a formula for every
  parameter incl. density; "In OPM" per concept (stability etc., checked in code); per equation: exists in OPM /
  to implement / missing in the deck; "can I say Henry's law is like an EoS?"; how to compute stability, the
  liquid–vapour split and the phase compositions, compared with the earlier (v34) presentation.
- ref/opm-water-inventory.md (verified file:line inventory, opm-common 30fa09d). if97_opm.py: IF97 regions 1, 2°, 4
  parsed from OPM headers, exact against iapws and IF97 check values.
- Guide v03: 2.4 (Henry's law is the water phase's fugacity model, not an EoS; consistent via ∂/∂p → v̄, ∂/∂T → h̄),
  3.2–3.4 IF97 + f_w^L, 3.8 generality, PR equations, 6.6/6.7 flash before/now with computed walk (Wilson K 4.6–145×
  too small, g(0) = −0.896 → no split; Henry start, live K, 8 SSI iterations to 1e−10; live vs frozen K −5.3 %
  water, +7.2 % H₂), 11 formula sheet, 12.2 equation ledger (38 rows: OPM has 15, partly 9, new 13, 1 test value;
  deck v02 shows 34), 18 DARTS, appendix A.5 all ions / A.7 IF97 / A.8 ComponentCp, Q19–Q24.
- Deck v02 (42 slides, 15 animations): phase-model, flash-steps, stability-water, live-k + backups b-water, b-pr,
  b-flash, b-props. check.mjs: 99 states, no errors (remaining warnings: KaTeX √ paths, closing title as v01).
- Wide test v03: 3440/2560/1920 no errors, no overflow; new sections map to slides 13, 22, 24 and Q23/Q24.
- Delivered C:\manipulation\ph-flash-water\PH-Flash-Water-v02.html, PH-Flash-Water-study-guide-v03.pdf,
  PH-Flash-Water-study-guide-v03-wide.html. Commit 3aa0e0c.
- Found in OPM (to report, not fixed): Brine.hpp:374–383 viscosity sets T_C = 275 °C when T ≤ 275 K; salinity is a
  static mass fraction; Michaelides a00 sign differs between Brine.hpp and BrineCo2Pvt.hpp.

## 2026-11-25 — study guide v03.1: section 11.10 (property sources and salt)
- Owner asked whether the answers on "other properties of the water mixture" and "do they consider salt" are in the
  guide: the facts were spread over 2.4, 3.5–3.6, 9–11, not summarised. Added 11.10 (model derivatives vs
  correlations; salt entry and limit per property; two salt descriptions; fixed salinity; OPM SALINITY) and Q25.
- Delivered PH-Flash-Water-study-guide-v03.1.pdf and -v03.1-wide.html. Commit as logged in git.

## 2026-11-25 — guide v04 + deck v03: alternatives for every formula; names and acronyms
- Owner: "IAPWS G7-04 is one variation of Henry's formula, other is Wang…; IAPWS, Wagner–Pruß; explain the
  acronyms" → "this for everything".
- Verified: IAPWS document codes (iapws.org: R6-95(2018), R7-97(2012), SR1-86(1992), G7-04, R12-08); Crossref:
  Saul & Wagner 1987, Wagner & Pruß 1993, Harvey 1996, Span & Wagner 1996, LBC 1964; OPM code: HenryIapws Eq. 5
  form (E/T·Λ(τ), 273.16 K), EOSType PR/PRCORR/RK/SRK, Garcia V_φ and Ezrokhi (DENAQA/VISCAQA) in BrineCo2Pvt,
  IAPWS 2008 viscosity in H2O, Spycher K0 sets in Brine_CO2.
- Computed (gen_deck_data.py::variants): H at 25/70 °C by 7 formulas — at 70 °C van 't Hoff +12…+27 %,
  DARTS H₂ (Akinfiev–Diamond) −11 %, OPM K_D·p_s within 1.3 %; p_s four formulas within 0.14 %; ρ_w constant
  18.1 cm³/mol +1.0 %; f_w^L variants within 0.6 %.
- Guide v04 (85 pp.): 3.1 four "Henry's constants" + 10 formulas + comparison; "Other formulas in use" boxes in
  3.2–3.6, 4, 7.4, 8.2, 10.6, 11.7; appendix F (all choices), G (names/acronyms/keywords); Q26–Q28.
- Deck v03 (45 slides): b-henry-forms, b-choices, b-names. check.mjs 102 states, no errors.
- Delivered PH-Flash-Water-v03.html, PH-Flash-Water-study-guide-v04.pdf, -v04-wide.html.

## 2026-11-25 — guide v04.1 + deck v03.1: links and checks, K slide as arithmetic, PR vs Henry, water in every phase, Eq. 9
- Owner: links to IAPWS G7-04 "and everywhere we need"; more didactic; "I understand better with the equations";
  the K slide (52, 198, 440, 442) "cannot be understood at all"; what Peng–Robinson gives and how it relates to
  Henry; is water a component of gas and oil; explain Eq. 9 term by term.
- Downloaded IAPWS PDFs (G7-04, IF97, IAPWS-95, SR1-86, R12-08) to lit/pdf/iapws/ (gitignored, .gitignore extended).
  lit/checks/iapws_check.py: G7-04 Tables 6–7 (Eq. 3 and Eq. 5, 4 gases × 4 T) and IF97 Tables 5 and 35 read
  from the PDFs — all match (iapws_check.out). G7-04 text confirms Eq. 5 uses E/T (T in K) and f(τ) = ρ'/ρc − 1.
- All DOIs resolved at doi.org; references grouped (IAPWS, papers, code) and linked; 103 external links in the
  wide guide (open in a new tab), 112 link annotations in the PDF.
- Computed: PR liquid water at 70 °C/17 MPa ρ 824.0 vs IF97 985.1 (−16.4 %), f −5.9 %; water in n-C10 (OPM
  constants) 0.23–0.77 mol % for k_ij 0.5–0.3 vs 0.99 % in a CO2 gas; Eq. 9 terms for CO2 21.95 − 0.25 + 3.30 +
  10.54 = 35.54 cm³/mol.
- Deck k-build rebuilt as an equation table (H ÷ p × Poy ÷ φ = K, column per step), a K scale (stays in water /
  goes to gas) and the Wang p. 13 comparison in words; checks slide and references (DOI links) updated.
- Delivered PH-Flash-Water-v03.1.html, PH-Flash-Water-study-guide-v04.1.pdf, -v04.1-wide.html.

## 2026-11-25 — guide v05 pilot: didactic redesign of chapter 3.1–3.3
- Owner: tables without "how it was done"; symbols (T_R) not explained at the equation; "always give a numerical
  example on how to calculate things"; "the organization of this study is degrading … think deeply how to be more
  didactic".
- Redesign: one running example (Cell A: 343.15 K, 17 MPa, CO₂-rich gas over water); six-step template per quantity
  (why, equation, where-block with every symbol and unit, by hand for Cell A, check, in OPM); "how this table is
  made" under every table; alternatives moved to appendix F (F.1–F.3) with one worked by hand.
- Pilot applied to 3.1–3.3 (Eq. 3 term by term, four-gas table, x_CO₂ = f/(H·Poy) = 0.01916; Wang Eq. 7 by hand;
  IF97 region 4 and Wagner–Pruß by hand; Poynting constant-volume 1.2354 vs integrated 1.2377; van 't Hoff by hand
  439.0 MPa). All numbers from guide_numbers.py (cellA). Delivered PH-Flash-Water-study-guide-v05-pilot.pdf/-wide.html.
- Pending owner decision: apply the template to the rest of the guide.

## 2026-11-25 — guide v05 and deck v04: the template applied everywhere
- Owner approved: all chapters (Part I and II), Cell A = the deck's split cell (+1 mol/kg NaCl for brine), deck by-hand
  slides. STYLE.md written; five agents converted ch. 1–2/3.4–3.8, 4–5, 6–9, 10–11, 12–18 in parallel (numbers/ch*.py).
- Guide v05: 173 pages, 106 where-blocks, every table with "how this table is made", alternatives in F.1–F.10 each
  worked by hand. F.0 points to section and F section. Appendix B lists the number modules; Ω_a/Ω_b note [decision]
  (OPM exact in ch. 4–5, 12–18; rounded PR76 in deck-derived ch. 6–11; ln φ differs < 1e-4).
- Fixes at integration: v̄∞ "at p_s" was evaluated at 0.1 MPa (now p_s); IF97 M_w = 18.01518 g/mol as OPM
  Common.hpp:59; DARTS Akinfiev–Diamond H₂ now darts-flash 328dc49 (η 0.352215, τ −3.96093, β 5.13862, Γ −1.93605e-4/bar,
  Γp term) → H₂ −2.5 % vs G7-04 (was −11.0 % with open-DARTS E1 values); DARTS water volume: pressure coefficients at
  50 °C at every T (not "frozen above 50 °C"), also in lit/darts.md; Q5/Q6 placeholders; SimpleCO2.hpp:117.
- Deck v04: 59 slides; symbol lists on main equation slides; 14 by-hand backup slides (46–59) fed by WaterData.guide.
- Delivered: PH-Flash-Water-study-guide-v05.pdf, -v05-wide.html, PH-Flash-Water-v04.html. Commit d98fcad.
- Open (from agents): Eq. 14 osmotic coefficients look odd (0.744 at 25 °C, 1.033 at 70 °C) vs real NaCl data —
  reference values were from memory; Spycher K°_w coefficients from OPM code, primary table not re-read; water–n-C₁₀
  k_ij 0.5 and n-C₁₀ k_ij 0 are our choices; with live K at 17 MPa Cell A + 1 % n-C₁₀ has no three-phase state (gas and
  oil merge; ch. 8 uses frozen K, three phases appear at 8 MPa); volume shift does not cancel in K (s_i·B_i), which
  shift Wang assumed unknown; water salt-enthalpy term +93 J/mol unchecked; H₂ salt term Li vs Wang differ ×10.

## 2026-11-25 — guide v05.1: two-phase scope, several gases at once, pros and cons
- Owner: "OPM does not have three phase; remove this explanation, not a target now; we need Henry's law for two
  phase". **[decision]** Scope = two-phase gas–water flash. Removed chapter 8 (three phases) and every three-phase
  part (7.4, energy balance, formula sheet, F.0/F.8, Part II step 8, test 8a, trap, D12, DARTS copy row, Q13/Q18
  rewritten, glossary AFWF, uncited refs Lapene/Okuno/Michelsen 1994/Pan trust region). Renumbered chapters 9–18 →
  8–17 (single-pass token converter, cross-refs validated), steps 9–11 → 8–10, tests 9x/10x → 8x/9x, ledger rows
  27–38 → 26–37 (37 equations: 15 exist, 9 partly, 12 new, 1 test value).
- Owner: "explain several gases dissolving, with an example; Henry's law, salinity, density". New 3.9: Cell A's four
  gases by hand in pure water and 1 mol/kg NaCl, coupling table (independent in water, coupled in gas through φ and
  the split; φ_H₂ = 2.57 → 2.57× more H₂ than ideal), brine split shows −2 % on minor gases via V +2.9 %, density
  993.9 (pure) and 1029.5 kg/m³ (brine, per kg water). numbers/multigas.py; Q30; deck h-multi.
- Owner: "pros and cons of Søreide, Spycher–Pruess and PR + Henry to justify". Chapter 1 table (lit/raw/02 §5–6,
  Wang Tables 9–11; different data sets flagged) + four reasons + what we accept; deck backup b-three-ways.
- Delivered: PH-Flash-Water-study-guide-v05.1.pdf (170 p), -v05.1-wide.html, PH-Flash-Water-v04.html (59 slides).
  Commit 8811d58.

## 2026-11-25 — k_H rename; v06 didactic pilot (guide ch. 1–3.1, deck v05)
- Owner: "Henry's constant confuses me with enthalpy". **[decision]** Henry's constant = k_H (IAPWS symbol)
  everywhere (guide, deck, glossary); H/h stay enthalpy; DARTS's k^AD_H, Torín-Ollarves's k_H^m.
- Owner: "still quite bad; search skills online; make it didactic; max effort; write for humans who build knowledge;
  analogies from my two-phase PR flash and my P–H flash; definitions reachable when presented and later; no acronyms".
  Installed skills didactician, make-lecture-kit, doc-coauthoring, technical-writing, debloat. STYLE.md v06.
- Pilot: front "How to read this guide"; ch. 1 (your flash → water breaks it → one change φ^aq → Cell A → map 1.5);
  ch. 2 (equal fugacity, three references with γ^R ≈ 52 and γ* = 1.00, k_H = p_s φ^{L,∞}, dilute independence, not
  an EoS, why this model); ch. 3 head + 3.1 (4-step k_H example, 300 K check). Glossary hover definitions, symbols
  side panel (wide), shared figures (figs/make_figs.py), new appendices F.11, H (check values), I (sources/notation).
- Two fresh-reader passes (agent as Artur) + pedagogy review; fixes: one model on pilot pages (IAPWS k_H 381.6, IF97
  f_w^L 0.03456, frozen PR gas, k_ij water–CO₂ 0.18 stated; K_w 0.00992 vs split's 0.00997 explained), Poy in the
  Henry reference row, γ^H → γ*, every display chain reproducible from printed values, map moved to 1.5.
- Deck v05: 62 slides; new you-built, one-change (k-ratio figure), map; README/SKELETON updated.
- Delivered: PH-Flash-Water-study-guide-v06-pilot.pdf (169 p), -v06-pilot-wide.html, PH-Flash-Water-v05.html.
  Commit 899963f.
- Open for rollout: canonical Cell A dataset (split rerun with the guide's model); renumber questions in story order;
  rewrite 3.2–17 in the v06 shape; appendix G from glossary.json; deck main arc (~16 slides).

## 2026-11-26 — v06 rollout: whole guide and deck on the approved pilot's shape
- Owner approved the pilot; chose one canonical Cell A dataset and question renumbering. Asked: how several gases
  dissolve at once and vice versa; how the water phase affects Peng–Robinson; how the water-phase density is computed.
- **[decision] One model for every Cell A number** (`numbers/canon.py`, `guide.canon`): IAPWS G7-04 k_H, Wang
  Poynting volumes, IF97 f_w^L, Wang γ/a_w, Peng–Robinson at the gas composition (live). `model.k_parts(model=
  "guide"|"wang")`; Wang's own correlations only for paper checks (`kbuild.wang`, `table13`). Cell A pure: V 0.08372,
  x_CO₂ 0.01851, y_w 0.92 %, K_CO₂ 51.65, K_w 0.00939, gas 507.6, water phase 993.9 kg/m³; brine 1029.5 kg/m³.
- Six agents rewrote ch. 3.2–17, F, new H.3–H.6 and the deck (20-slide main arc + backups); new §3.10 (water-phase
  density from v̄^∞), §4.1 (Peng–Robinson sees only the gas), §5.1 (what 52/198/440/442 are), §6.1 (Henry start K vs
  Wilson; flash order start K → split → stability only if one phase), §8.1–8.3, §9 on the enthalpy identity.
- Tooling: glossary.d merge + generated appendix G table; deck-map.json → appendix D and the wide slide column;
  renumber_questions.py (89 questions in story order); bare "Check yourself" numbers expanded from appendix C.
- Three fresh-reader reviews (ch. 3–5, 6–10, deck) → fixes: φ^V direction for H₂'s K (4.6), stability order made
  explicit, §3.3 slimmed, research notes moved to ch. 16, symbol clashes (Sechenov h → s; trial sum ΣW; energy
  residual r_H; Peng–Robinson slope ψ), source-tagged equation numbers, last-digit chains.
- Open: salt enthalpy slopes; Michaelides a₀₀ sign; Wapperom check of the explicit water trial; Plyasunov (2000)
  unread; v̄^∞ in brine = pure-water value [decision].
- Deck review fixes: Cell A on slide 5, charts labelled "CO₂ + water only"/"frozen", guide K on slide 11, P–H
  result of Cell A on slide 17, subscripts in charts, acronyms written out.
- Delivered: PH-Flash-Water-study-guide-v06.pdf (189 p), -v06-wide.html, PH-Flash-Water-v06.html (59 slides: 20 main +
  backups). Commit 8cbcbcb.

## 2026-11-26 — v06.1: chapter 18, the whole flash on one cell
- Owner: "still disorganized; append a section with CO₂, methane and maybe H₂, gas + water, explain everything".
  New Part III / chapter 18 (Cell B: water 0.85, CO₂ 0.08, CH₄ 0.05, H₂ 0.02; 70 °C, 17 MPa): 18.1–18.12 in
  computation order with a flow figure, each step with equation, by-hand numbers and "Explained in". Results: 9
  iterations, V 0.14062, start→live K water −54 %, H₂ +86 %; y_w 0.45 % (half of Cell A: φ_w^V 0.447 vs 0.217);
  gas 214.8, water phase 989.0 kg/m³, S_g 0.537; H −34.602 kJ/mol; brine x_CH₄ −21.8 %. numbers/cellb.py, H.7, Q90–Q94.
- Delivered PH-Flash-Water-study-guide-v06.1.pdf (209 p) and -v06.1-wide.html. Commit 402b132.

## 2026-12-03T15:35:53+00:00 — resumed
- Owner reopened the project: "explains Henry's law, making into a presentation". State: study guide v06.1 (209 p,
  ch. 18 Cell B), deck v06 (59 slides: 20 main + backups); codebase clean at 402b132. Awaiting the owner's choice of scope.

## 2026-12-04T07:22:05+00:00 — Water–gas EQ deck v01 (new presentation on Khoshnevis's slides)
- Owner: a new presentation (not a guide chapter) built on N. Khoshnevis's "Water Gas Equilibrium" slides (GEM/WinProp,
  E300 GASWAT) as the core, in the v06 style, for OPM developers; download every cited paper; map how to build it; fill
  the gaps and explain each part of the implementation.
- Papers: 6 obtained legally (Saul–Wagner 1987, Kestin 1981, Bakker 2003, Duan–Sun 2003, Duan 2007, Fernández-Prini 2003);
  13 paywalled listed with Crossref-verified DOIs for the owner (DOI-LIST.md section); books and manuals recorded.
  Download agent died on a network timeout; finished directly.
- Verified: Saul–Wagner coefficients; Rowe–Chou via Kestin (slide misprint 1022783 → 102.2783); Bakker B8b/B8c and T bases;
  log10 (Duan–Sun) not Bakker's printed ln; Harvey's form = G7-04 Eq. 15 (T_c 647.096). By magnitude: Lyckman 0.095, N₂
  k_salt is ln, H₂S v̄ broken, CH₄ v̄ in °C.
- numbers/gem.py → gem.json: Cell A route H (Harvey) x_CO₂ +2.1 %, y_w −6.9 % vs guide; route L +10.5 %; slot-by-slot.
- deck-gem/ (Water-Gas-EQ-v01.html, 2.3 MB): 32 main + 6 backup slides; 9 parts; SOURCE/GAP/IN OPM marks; 8 animated
  charts; render check: no errors, no overflow except KaTeX brace paths. spec/gem-route-build-map.md (build order).
  Commit b6c1fb9. Delivered C:\manipulation\ph-flash-water\Water-Gas-EQ-v01.html.

## 2026-12-04T10:04:13+00:00 — download all papers
- Publishers block scripted downloads (Cloudflare, even on TNO/SURF); HAL behind Anubis. Not bypassed.
- Unpaywall on all 34 remaining DOIs (DOI parser fixed for DOIs with parentheses): obtained spycher-pruess-2010
  (eScholarship) and torin-ollarves-trusler-2021 (Spiral, accepted manuscript); moncorge-2022 found in Downloads.
  Now 9 papers in lit/pdf (+ wang-2026, iapws/).
- 30 paywalled + Cramer 1982: lit/pdf/papers-to-download.html (also C:\manipulation\ph-flash-water\; opened in the
  owner's browser) and lit/pdf/import_downloads.py (matches title phrase + first author on page 1; a looser first
  version gave 4 false matches, removed). Commit c669565.

## SESSION RESUME — 2026-12-07T08:58:59.238427Z
project:         ph-flash-water
phase:           2-literature
workflow-step:   build
branch:          main  (git: main  ✓)
shadow:          fresh:8 stale:0 branch-stale:0
reviewer:        no PR in review
prohibitions:    8 active (0 promoted)


## 2026-12-07 — Guide v01: water and brine in OPM's P–T and P–H flash (GEM route)
- Owner: a highly didactic, straightforward guide with context on how to add Henry's law and the other laws of the
  water–gas equilibrium slides (Khoshnevis, Dec 2026) so water/brine is computed by OPM's P–T and P–H flash — EOS,
  stability test, fugacity laws, changing Peng–Robinson, density models, everything — against OPM master, and how to
  take it there.
- OPM master study (network, read-only): opm-common 62b2bce, opm-simulators d50cbdc. Since 30fa09d: EOS regions,
  PHFlash Newton stages, stability tolerance 1e-8, water TODO at PTFlash.hpp:749-750; simulator thermal laws in #if 0;
  FlashIndices energy/water index collision.
- Kestin, Khalifa & Correia (1981) pp. 72–73 read from page images: viscosity Eqs. 1–10 and Rowe–Chou NaCl terms [verified].
- Delivered guide-gem/ (61,849 words): front + two-page quick path, Parts I–V (26 chapters), appendices A–E;
  Water-in-OPM-Flash-Guide-v01.md assembled; README with decisions and open items. Two fresh-reader reviews (Cell A
  rebuilt from the text to 4–6 digits), one revision round, two editor passes.
- Decisions: default set G7-04 / Wang v̄ / Bakker CO₂ salting (Wang's CO₂ value flagged) / IF97 / a_w = 1 / Batzle–Wang;
  unshifted gas φ meets the water phase; incompressible extension below p_s; salinity fixed per flash call; one-pass
  water trial; insoluble components stay out; one-constant enthalpy datum shift. Pull-request plan C1–C17, S1–S4.
- Found: slide 15 start exponent misprint (problem 9) and six smaller slips; HenryIapws.hpp = G7-04 Eq. 5 × p_s; Wang
  a_w implies osmotic coefficient 1.033 at 70 °C [open]; build map §3.4 −28 vs gem.json −20.3.
- Not committed (no grant): owner scripts in ~/axon-owner-actions/ph-flash-water-2026-12-07/ (01 papers, 02 preview,
  03 commit, 04 optional trailer fix).

## 2026-12-07 — Guide v01 rev 1: slides default, implementation guide, two-phase v1, OPM refs audited
- Owner decisions (revision plan §6–§8): the slides' correlations are the default set (study guide's set = the
  alternative, GASWAT = the E300 alternative); "not a paper — a guide to fill the gaps", didactic about the algorithms,
  both directions explicit; Negar's slides as the backbone ("From the slides" on every section); the owner's list
  answered explicitly (PR changes, densities, viscosities, salinity, everything in between); v1 = gas + water/brine only.
- Combined pass by W1/W2/W3, then front/back editor (new 00c: "Follow the slides", "Your list, answered"), body
  consistency editor, and an audit of every OPM reference on the pins (485 refs: 479 OK, 4 shifted, 2 changed, 15
  claim-level findings; 32 corrections applied exactly once). Writers had used stale local clones (opm-common 30fa09d,
  opm-simulators ab07058); all lines now master's. Found: five more Wilson-K callers for the start-K hook (opmflash
  makeState, FlowProblemComp::initial, CompWell_impl, CompWellPrimaryVariables_impl, co2ptflashproblem); PHFlash stage 1
  already calls FluidSystem::fugacityCoefficient (fifth AD type); well equations N + has_water; flowexp_comp3_2p built
  by default. opm-common master moved to 9a0ce2e (3 commits, no cited file); opm-simulators unchanged.
- New sections: 3.4 how Peng–Robinson changes; 7.5 where salinity enters (molality ↔ mass fraction); 13.7 two-phase
  box (second liquid detected and reported); 19.6–19.8 PR/properties/salinity in code; 20.4 second-liquid report.
  PR plan re-sequenced: v1 (M1) = C1–C11 + S1–S2; after v1 S3, C12–C14 (options); later C15–C17 + S4 (three phases).
- Papers: legal fetcher found only Cramer (1982) (NTIS NTRL PB83111443, public domain) → lit/pdf/cramer-1982.pdf;
  13 journal papers have no legal open copy. Cramer read from page images: Eq. 12 log₁₀ Setschenow form; Eq. 8
  ion-counting mole fraction (flash uses salt-free x as GEM: basis pitfall in 7.5, correction [open]); Table 13 brackets
  Bakker's Cell A k_salt (CO₂ 0.08977, CH₄ 0.11669). Owner lists + DOI-LIST updated (31 of 33 missing).
- Fixed in project notes: CO₂ v̄ fit with T in °C gives −20.3 (gem.json vbarCO2C), not −28 (build map, route checks).
- Delivered: guide-gem/Water-in-OPM-Flash-Guide-v01.md (76,069 words; 26 chapters, 5 parts, appendices A–E; checks
  pass) + Windows copy C:\manipulation\ph-flash-water\; README rewritten (decisions, scope, open items, changelog).
- Not committed (no grant): 03-commit-guide.sh now makes two commits (guide; lit/notes), AXON trailer only.

## 2026-12-07 — HTML editions and the topics page
- Owner: an HTML version, then a concise topics version ("you do this, you use that", didactic) with links into it.
- guide-gem/tools/: ids.lua (anchors #s13.7, #ch19, #sA.9, #partV, #appB), post.py (1,537 auto cross-reference links,
  searchable collapsible sidebar, link check), topics_links.py ([[13.7]] syntax), guide.css/js, build-html.sh (--win).
- out/Water-in-OPM-Flash-Guide-v01.html (0 broken links; false-positive audit of auto-links clean; Playwright shots ok).
- Water-in-OPM-Flash-Topics-v01.md (5,970 words, 21 topics, 129 links, all resolve; 144 numbers all verbatim in the
  guide) → out/Water-in-OPM-Flash-Topics-v01.html. Both copied to C:\manipulation\ph-flash-water.
- Guide fix: 3.2 pitfall "water k_ij never change the dissolved gas" → "barely move (+0.08 %)" (also in topics).
- Deck requested (≤ 20 slides, OPM only, equations): brief tno-team / Reveal / theme C; builder running in
  tno-presentations (dist/Water-OPM-Grid-v1).
- Deck done (2026-12-07): tno-presentations dist/Water-OPM-Grid-v1/ (+ .zip), theme C, Reveal.js offline, 20 slides
  (equation layout for the governing equations; equations pre-rendered SVG with the theme's MathJax 4.1.3/STIX2).
  Fit check clean (132 boxes), no JS errors, no network; 132 numbers all verbatim in the guide; all 20 slides
  screenshot-checked. Source content/water-opm-v1/ (slides.py, build.py, render_math.mjs, check_deck.py).
  Copy: C:\manipulation\ph-flash-water\Water-OPM-Grid-v1\index.html. Limitation: Chromium only (no PowerPoint check).

## 2026-12-08 — Eleven slide references obtained, moved and catalogued
- Owner downloaded via TNO access (Downloads\papers-08-12-26): lyckman-1965, soave-1972, suleimenov-krupp-1994,
  soreide-whitson-1992, perez-heidemann-2006, jossi-1962, li-nghiem-1986, peng-robinson-1976, heidemann-prausnitz-1977,
  rettich-1981, rowe-chou-1970. Moved to lit/pdf/<key>.pdf: SHA-256 equal to the originals, first pages checked
  (6 by import_downloads.py, 5 by the DOI in the file name). 10 originals deleted; je60044a016.pdf locked by a
  viewer (project copy verified); the zip in Downloads left untouched.
- Catalogue: lit/pdf/CATALOG.md (make_catalog.py; Crossref metadata in crossref.json; 2 Crossref title errors
  corrected): 22 papers held, 5 IAPWS releases, 20 of 33 wanted still missing (★ harvey-1996). DOI-LIST.md statuses
  + round note; import-log.json refreshed; owner lists marked (11 rows each; a mis-tag on Harvey's row reverted).
- Next (offer): read the eleven to close the [open] items (N₂ log base, H₂S unit, Lyckman constant, Li–Nghiem p_ref,
  Rowe–Chou w factor, Søreide–Whitson check, Jossi–Stiel–Thodos equations), then update guide/topics/deck.
- 2026-12-08 owner: "'its water phase trades nothing' — be precise". Replaced the trade metaphor everywhere with the
  physical fact (water phase has no components, waterCompIdx = −1; PTFlash splits oil–gas only; x_CO₂ = 0 in water,
  y_w = 0 from the water phase; H₂O in the gas only as a cubic component, 18.3): guide ch. 1 and 20 titles, 18.2
  title, front matter (3 places + contents), 19.1 wording, topics page, README. Re-assembled (76,098 words), HTML
  rebuilt (0 broken links), Windows copies updated. Deck: v2.1 gets slide 5/7 titles + a metaphor sweep (builder).
- 2026-12-08 deck v3 delivered (tno-presentations dist/Water-OPM-Grid-v3 + zip; C:\manipulation\ph-flash-water\Water-OPM-Grid-v3):
  30 content slides + 5 dividers, organised by GAS side / AQ side, NOW / MODIFY / ADD tags, direction colours
  (teal gas→water, vermilion water→gas), the owner's seven questions on slide 2 with links (recap answers them),
  today-in-equations (slide 4), stays/modify/add overview (5), A/B/C table (11), CO₂ worked example (12), coefficient
  tables (17–19), today→modified in expressions (26–28), 9 flowcharts; guide + topics HTML bundled, 138 guide links +
  67 internal links resolve. Checks: 48 setups zero overflow (independently confirmed in 3 Chromium setups),
  symbols defined per slide, provenance (numbers verbatim, Negar-only correlations with slide numbers, no code in the
  expressions part). Owner steers today: precise wording (no "trades"), m defined, per-gas A/B/C, Negar's correlations,
  both directions highlighted, side organisation, now/modify/add, ≤30 slides.
- 2026-12-08 deck v3.1 delivered (dist/Water-OPM-Grid-v3.1 + zip; C:\manipulation\ph-flash-water\Water-OPM-Grid-v3.1):
  33 content + 5 dividers. Henry's law / Raoult's law named on the AQ side (authors + Negar slides); notation slide
  (103 symbols, one meaning each, guide D.2); 45 equations numbered (1)–(45) deck-wide, each with a local title;
  "Constitutive models" of gas and water phase; salinity in violet + SALT badge + "enters four places, never RR" map;
  CO₂ + CH₄ + H₂ at once (equations 32–37) + side-by-side Cell A numbers. Checks: 48 setups 0 problems (independently
  re-confirmed in 3 Chromium setups), fit/stress, symbols, notation, links, provenance; screenshots looked at.
- 2026-12-08 comparison document: guide-gem/compare/Water-Models-OPM-DARTS-Jutul-v01.md (7,207 words; G1–G7, A1–A12,
  F1–F6; proposal vs DARTS (darts-flash 328dc49, open-darts a4689b7) vs Jutul (JutulDarcy.jl 178b59b,
  MultiComponentFlash.jl f283b49, GeoEnergyIO.jl 69658b5), code quotes matched at pinned commits) + HTML (build-html.sh
  extended; Windows copy). F5 made precise (OPM three stages; lever rule optional C14). Parameter answers: CO₂–CH₄ k_ij
  unsourced in both codes (DARTS 0.0936 uncited; Jutul 0) → keep 0; V_c from Jossi 1962 Table 1 ρ_c (0.467/0.32/0.162)
  agrees with CoolProp (Jutul) within 0.6 %. Deck: v3.2 being finished by deck-finisher (old builder cancelled) + the
  DARTS/Jutul slide.
- 2026-12-08 papers-verifier: 11 papers read (files/papers-verify.md, page-image checked). Settled: N₂ salting-out is ln
  (Pérez–Heidemann Eqs. 8/18); H₂S °C, log₁₀, true ionic strength (Suleimenov–Krupp); Lyckman 0.095 (H–P and L–N Eq. 19);
  Li–Nghiem H* at p_ref = 0 with Lyckman v̄ (Eq. 17), CO₂ k_ij misprint, no H₂S row; Rowe–Chou −½·x·P²·H (Eq. 6);
  Søreide–Whitson water T_c 647.3 K, N₂ misprint; PR/Soave constants; Rettich = CH₄ fit source (uncheckable); JST
  confirmed; slide problem 9 settled. Owner decisions: N₂ ln default + GEM-log₁₀ switch; regenerate route LN; apply all.
  gem.py edited (route L Poynting from 0 with Lyckman; default brine with N₂ ln) → gem.json regenerated: route H
  unchanged, route L 26 values changed (x_CO₂ 0.02045019 → 0.019885631), 15 new keys (diff in files/gem-diff-20261208.txt;
  backups gem.py/gem.json.before-20261208 in session files). CATALOG statuses updated (11 read). guide-reviser running.
- 2026-12-09 resumed after the 2026-12-08 session stalled (three content-filter blocks; both agents had finished):
  deck v3.2 delivered by deck-finisher (40 slides = 35 + 5; slide 24 "Water into a gas…", slide 37 "How DARTS and
  Jutul do the same"); guide-reviser applied papers-verify.md (rev 2; [open] closed: N₂ log base, H₂S unit, Li–Nghiem
  p_ref, Lyckman 0.095, Rowe–Chou H term, JST = LBC, Søreide–Whitson T_c and k_ij, slide 7 CH₄ fit, problem 9). Guide
  rev 2 assembled and HTML rebuilt. compare-diff-refresher: Difference blocks G2, A2, A3, A4, A5, A7, A8, A9, F3 in line
  with rev 2; answer (b) aligned with Jossi's V_c.
- 2026-12-09 gas-viscosity study (owner request T-70): Jossi–Stiel–Thodos via OPM's LBC vs Fenghour 1998 (DARTS at PR
  density; Jutul :co2brine :salo24 at Spycher RK density) vs NIST (WebBook = Laesecke–Muzny 2017 + Span–Wagner; Jutul's
  :csp11 table = WebBook within 0.003 %). method/study-guide/numbers/visc/: fetch_nist.py + 17 isotherm files +
  manifest, visc.py → visc.json + 3 charts, render_doc.py + template (every number from visc.json). Pure CO₂, 313–423 K,
  5–40 MPa: LBC (PR density) 4.13 % mean / 9.98 % max; Fenghour at NIST density ≤ 2.3 %; DARTS path ≤ 13.18 %; Jutul
  :salo24 ≤ 31.28 % (RK near critical; wrong root near saturation); Jutul's term below 313.15 K worsens Fenghour. Cell A
  gas 40.385 μPa s (16.1 [open] closed); impurities −6.63 %. CH₄ 4.26/13.4 %, N₂ 2.31/6.0 %, H₂ 11.49/13.51 % (outside
  JST). V_c tuning no gain; LBCCOEF fitted to CO₂: CO₂ 1.44/8.61 % but CH₄ 5.56/19.03 %. OPM's LBCco2rich (Lansangan
  1993) coded, uncalled. Default unchanged (JST via LBC). Study: guide-gem/compare/Gas-Viscosity-JST-Fenghour-NIST-v01
  (+ HTML, Windows copy); guide 16.1, A header, C.3, E.2 (+8 references), README rev 2.1, topics row; build-html.sh
  builds four editions; guide.css image rule. Owner script 05-commit-rev2.sh. Deck v3.3 (rev 2 items + viscosity) by
  deck-v33, in progress.
- 2026-12-09 deck v3.3 delivered by deck-v33 (dist/Water-OPM-Grid-v3.3 + zip; C:\manipulation\ph-flash-water\Water-OPM-Grid-v3.3,
  24 files, hashes equal): 40 slides; guide rev 2.1 items on slides 1, 4, 8, 9, 11, 12, 15–20, 23, 31, 37, 38 (N₂ e^{Sm}
  + GEM switch and default brine values; Li–Nghiem p = 0; Rowe–Chou −½w_sHp²; Lyckman 0.095; JST Eq. 8 + Jossi V_c;
  slide 9 readout: Cell A gas 40.385 μPa s, ≤ 9.98 % vs NIST, link to the study; slide 37 G6 row revised); all four
  guide HTML bundled. Checks clean (1.06 stress, 48 setups, symbols, notation, links, provenance). Independently
  re-checked: dist = Windows copy; bundled HTML = guide-gem/out; v1–v3.1 hashes equal the baseline; v3.2 untouched.
- 2026-12-09 owner asks (T-108/109): explain slide 9's Eq. 10 (definition M_V/v_V) and Eq. 11's parameters → guide A.16
  (every input of Eqs. 9–12 with source and Cell A value, generated from visc.json's lbc breakdown) and B.10 (unit-test
  targets: ρ_V 506.52 kg/m³, μ 40.385 μPa s; OPM default Ω/R +0.008 %); 19.7 lists all five Jossi ρ_c and ZCRIT
  precedence. Parameter audit: no term missing; deck must set VCRIT (all, water included), water as a component, BIC
  water row; open for real decks: gas–gas k_ij, SSHIFT (density vs viscosity trade-off), GEM's JST mixture rule.
- 2026-12-09 deck v3.4 delivered (dist/Water-OPM-Grid-v3.4 + zip; C:\manipulation\ph-flash-water\Water-OPM-Grid-v3.4,
  24 files, hashes equal): 45 slides; new 38 (constitutive models, gas side G1–G7), 39 (water side A1–A6), 40 (A7–A12),
  44 Backup divider, 45 "Slide 9, input by input" (A.16, B.10); links from 2, 9, 37, recap. Checks clean (1.06 stress,
  48 setups, provenance vs guide and comparison document). Re-verified: dist = Windows; bundled HTML = guide-gem/out;
  v1–v3.3 untouched.
- 2026-12-09 guide v02 (implementation-ready), owner request T-111: appendix F (95-appendix-F-implementation.md):
  F.1 component constants with NIST WebBook sources (new: H₂S 373.1 K, 9.0 MPa, ω 0.1005, M 34.081, V_c 98.131 cm³/mol),
  F.2 gas G1–G7, F.3 water A1–A12 (correlation, paper eq./table/page, status, section, deck input, Cell A check path),
  F.4 what v02 adds, F.5 still missing + what to do. Fills (lit-fill agent, held papers + OPM code): H₂ salting-out =
  Torín-Ollarves & Trusler 2021 Eq. 22 (ln, γ 1.13796 at Cell A; Wang = base-10 refit, −0.18 %); H₂S water k_ij sourced
  alternative S–W Eq. 17 0.13546 (WinProp 0.1200 kept for GEM parity); Islam–Carlson 2012 CO₂ viscosity factor
  [option, basis mole/mass open]; salt enthalpy from OPM Brine (Michaelides + Daubert–Danner) [proposal], a00 sign
  conflict in OPM (−9633.6 Brine.hpp vs +9633.6 PVT copies) [open]; CO₂ v̄ fit = GEM internal fit to Duan–Sun 2003 (no
  paper); Harvey 1996 not reprinted anywhere held; no gas–gas PR k_ij in any held paper. Check values (props-values
  agent, numbers/props.py): Rowe–Chou ρ water 985.242 / brine 1022.085 kg/m³; route H water phase 985.242 (default
  ρ_aq = ρ_b, made explicit: the spec's mass-without-volume reading gives 1031.689, a trap), gas-term option 998.853;
  Kestin μ 408.677 (IAPWS 407.948) / 457.4 μPa s; heats of solution CO₂ −12101.75, CH₄ −3615.29, N₂ −1894.51, H₂
  +1343.03 J/mol; water departure −41861.22 J/mol (IF97 −41890.3); H₂ row with Lyckman v̄ (props.routeHLyckH2). CO₂
  SSHIFT fitted to NIST 0.02712: no gain → 0. B.10/B.11 tables; A.5/A.7/A.9/A.11/A.12/A.14/A.15 updated; 7.3, 14.x,
  15.2, 16.2, 25.x, quick path; E.2 refs (Torín-Ollarves & Trusler, Islam & Carlson). Renamed to v02
  (Water-in-OPM-Flash-Guide-v02, Topics-v02), tools/assemble.sh, ids.lua/post.py/topics_links.py A–F. HTML ×4 built
  (1,724 xrefs, 0 broken), Windows copies. 05-commit-rev2.sh updated (git add guide-gem; numbers). Deck v3.5 running.
- 2026-12-09 guide v02 final fixes (after deck v3.5's first delivery): 19.7 steps 3–5 (water-phase density default and
  option, the trap named), B.0, 26.2 (H₂ salting-out and Kestin's Cell A value no longer open), 19.2 table row and the
  Part II box (H₂: Torín-Ollarves and Trusler [decision]). B.11 consistency fix: H₂'s heat of solution in 1 mol/kg brine
  now takes the v02 default's slope (Torín-Ollarves and Trusler, ln): 1443.59 J/mol; route H's Wang input, 1475.49,
  kept as props.enth.gas.H2.routeH (props.py: ks_torin, ln_gamma(h2=...), checked against h2salt.json; analytic = FD).
  Part II (7.x pseudocode, pitfalls, summary table) and 14.x pitfall: N₂'s and H₂'s coefficients are the natural-log
  ones. B.5 and A.9 point to the default's own H₂ factor (1.13796). Guide 87,169 words; HTML ×4 rebuilt (1,732 xrefs,
  0 broken), Windows copies. Deck v3.5: notes on slides 17 and 41 no longer call 19.7/26.2 stale; guide/ re-bundled.
  05-commit-rev2.sh message mentions the props change.
- 2026-12-09 comparison document (Water-Models-OPM-DARTS-Jutul-v01) brought in line with v02: summary A4 adds H₂ e^{k_S m}
  (Torín-Ollarves–Trusler, ln); A4 text and Difference (H₂ no longer [open]; DARTS copies N₂, Jutul none); A9 summary and
  text state the default ρ_aq = ρ_b, V_m = M_aq/ρ_b (985.242), option 998.853, trap 1031.689 (the old "gas term off by
  default" wording read as the trap); H₂S k_ij sourced alternative S–W Eq. 17 0.13546; A10 Islam–Carlson as option,
  basis [open] (1.08825 vs 1.21198). HTML rebuilt 13:00 (guide 1,732 xrefs, compare 76 guide links, 0 broken); README
  changelog updated. Deck v3.5 final re-bundle requested.
- 2026-12-09 deck v3.5 final (C:\manipulation\ph-flash-water\Water-OPM-Grid-v3.5, 24 files): bundled guide/ = guide-gem/out
  13:00 build; links, provenance, fit (1.06 stress) clean. Independently re-verified: dist = Windows = zip; guide/ = out/ =
  Windows copies; v1–v3.1 = baseline hashes (repo and Windows); v3.2–v3.4 unchanged. Slides 46, 47, 17, 23, 39 viewed.
  Phase ph-flash-water:guide-v02+deck-v3.5 done; owner action pending: 05-commit-rev2.sh.
- 2026-12-09 T-113 owner asks "can we implement with this?": physics and parameters yes (F.5: nothing blocks M1); OPM map
  stale. Since the guide's pin (opm-common 62b2bce380d5 = PR 5639, 2026-12-07 09:00 UTC; opm-simulators d50cbdc), 19 PRs
  merged (opm-common master ec6b5a54b, opm-simulators 23acf0302); 16 cited files changed (~45 numbered line refs):
  MixtureEnthalpy.hpp +132/−29, opmflash.hpp, PHFlash.hpp, PTFlash.hpp, Cubic/PR/RK/SRKParams.hpp,
  GenericOilGasWaterFluidSystem.hpp +14, Runspec.cpp, FlowProblemComp.hpp +87, CompWellFlash.hpp. Relevant PRs: #5628
  PHFlashDerivatives (C11, F.5 derivatives), #5651 ENTHALPY keyword [1/6] of totto82's p–h compositional series (S3),
  #5654 SaltArray dynamic evaluations (C9), owner's #5640 and opm-simulators #7782. Check values are the project's own
  scripts, not a GEM run. Proposed next: v02.1 refresh of chapters 19–24 against current master; C1–C2 can start.
- 2026-12-09 T-114 owner: "Poynting explained in different ways; unify notation; check where it needs". Guide v02 rev 1:
  6.1 defines Poy_i once, exp((1/RT)∫_{p_ref}^{p} v̄_i^∞ dp'), ln k_H = ln k_H(T,p_ref) + ln Poy_i, with a table of
  uses (default/route H p_s + Harvey; route LN 0 + Li–Nghiem H*; GEM keyword refph/hens/v8; study guide's set p_s IF97 +
  Wang by quadrature) and Poy_w beside it (f_w• = φ_w^s p_s Poy_w); integrals with limits and dp'; "Poynting factor"/
  "Poynting integral" only; notation table row + rule "examples drop the gas index"; route LN prose "from p_ref = 0".
  Where it was missing: −RT²∂lnPoy/∂T for any p_ref (14.2, A.14; no dp_s/dT on route LN), route LN's
  dln k_ref/dT = dlnφ_w^s/dT + dln p_s/dT − 10³B/T² + 2·10⁶C/T³ (A.14; checked vs gem.py h_ln_ref FD to 1e-10), the
  pressure slope ∂lnPoy/∂p = v̄/RT (A.8). 56-edit script (files/poy-unify.py; backup files/guide-src-before-poy.tgz).
  Also found: the topics page was renamed but never synced to v02 (H₂ [open], density "no gas term" = trap, open list)
  — synced; A.9/A.14 natural-log statements now name N₂ and H₂; 14.2 salt slope adds H₂. Compare doc A3 follows.
  HTML rebuilt 14:31 (1,754 xrefs, 0 broken); README rev 1 changelog; 05-commit-rev2.sh message extended. Deck v3.6
  (same notation, check_notation rules) running.
- 2026-12-09 deck v3.6 delivered (C:\manipulation\ph-flash-water\Water-OPM-Grid-v3.6, 24 files): one Poynting notation.
  Slide 11 Eq. 15 Poy_i = exp(∫_{p_ref}^{p} v̄ dp'/RT), p_ref = p_s in the legend; slide 28 new row: general T-slope of
  ln Poy_i (readout: dp_ref/dT = dp_s/dT, 0 on route LN); slides 3, 14, 15, 35: φ_w^s p_s Poy_w order, dp', route LN
  "Poy_i from p_ref"; slide 4 p_ref row; notes 12, 18, 39, 47. check_notation.py now flags "Poynting term/correction",
  unprimed dp in limited integrals, p_s φ_w^s order. Checks clean (symbols, notation, links, provenance, fit 1.06, 48
  set-ups). Independently verified: dist = Windows = zip; guide/ = out/ (14:31 build); v1–v3.1 = baseline; v3.2–v3.5
  unchanged; built deck has no banned form; slides 11, 14, 28, 35 viewed.
- 2026-12-09 owner ran 05-commit-rev2.sh twice: 14:10 caa20b4 (guide v02) + 62a2289 (numbers: visc/, props, h2salt,
  comp, CATALOG; 47 files); 16:06 8f425cf (guide v02 rev 1: Poynting notation, topics sync; 15 files; same subject as
  caa20b4, body carries rev 1). Tree clean; guide-gem/out/ ignored. Next: C1–C2 (opm-common), C11/S3 after totto82's
  p–h series (#5652, #5657), C9 vs #5229.
- 2026-12-09 T-118 owner: push to a private repo on my remote. Pre-push audit: 275 tracked files, 35 commits, largest
  blob 3.9 MB (basis/PH-Flash-v3x.html), no PDFs tracked (lit/pdf local only), no secrets (precise scan; base64 fonts
  excluded), all commits arturcastiel@gmail.com. Owner chose to include basis/owner/ (Negar's pptx, 43 slide PNGs,
  extract.md) as-is. Created https://github.com/arturcastiel/ph-flash-water (PRIVATE), remote origin, main tracks
  origin/main; ls-remote main = 8f425cf = local; 35 commits on GitHub.
