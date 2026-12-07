#!/usr/bin/env python3
"""Skeleton v1 as a clickable wireframe deck in the v25 look.

Reuses, byte for byte, from C:/manipulation/delivered/PH-Flash-v25.html: the Reveal CSS, the
fonts + deck CSS, reveal.js and the TNO logos. Adds a small wireframe layer. Embeds the reference
figures (fieldbook workflows, ideation diagrams) downscaled. Writes one self-contained HTML.
"""
import base64, io, re, sys
from pathlib import Path
from PIL import Image

V25 = Path('/mnt/c/manipulation/delivered/PH-Flash-v25.html')
OUT = Path(sys.argv[1] if len(sys.argv) > 1 else
           '/mnt/c/manipulation/ideation-presentation/Ideation-Challenge-skeleton-v1.html')
WF = Path('/mnt/c/projects/library-development/cpg-fault-fieldbook/docs/assets/workflows')
IDEA = Path('/mnt/c/manipulation/ideation')

src = V25.read_text(encoding='utf-8')
styles = [src[m.end():src.find('</style>', m.end())] for m in re.finditer(r'<style[^>]*>', src)]
scripts = [src[m.end():src.find('</script>', m.end())] for m in re.finditer(r'<script[^>]*>', src)]
reveal_css, deck_css = styles[0], styles[2]
reveal_js = next(s for s in scripts if 'reveal.js' in s[:300] and 'Hakim' in s[:400])
logos = re.findall(r"data:image/svg\+xml;base64,[A-Za-z0-9+/=]+", scripts[-1])
logo_white, logo_blue = logos[0], logos[1]


def img(path, max_w=1400):
    im = Image.open(path)
    if im.width > max_w:
        im = im.resize((max_w, round(im.height * max_w / im.width)), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, 'PNG', optimize=True)
    return 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode()


def fig(path, cap):
    return (f'<figure class="sk-fig"><img src="{img(path)}" alt="{cap}">'
            f'<figcaption>{cap}</figcaption></figure>')


def draw(text):
    return f'<div class="sk-draw"><span>DRAWING — to be animated</span><p>{text}</p></div>'


KIND = {'staged': '★ STAGED', 'interactive': '◆ INTERACTIVE', 'static': '▢ STATIC',
        'reserved': '◇ RESERVED · SŁAWOMIR', 'divider': '▢ DIVIDER', 'bookend': '▢ BOOKEND'}
LEDGER_STATES = {'–': 'off', 'changes': 'chg', 'written': 'wr', 'regenerated': 'wr', 'kept': 'kept'}

slides = []


def add(**kw):
    slides.append(kw)


def wf_slide(n, sid, head, picture, stages, calls, ledger, source, notes, kind='staged'):
    add(id=sid, topic=f'03 / WORKFLOW {n}', kind=kind, head=head, wf=n, picture=picture,
        stages=stages, calls=calls, ledger=ledger, source=source, notes=notes)


# ---------------------------------------------------------------- 00 opening
add(id='opening', topic='TNO · IDEATION CHALLENGE 2026', kind='bookend', raw=f'''
  <div class="cover-copy sk-cover">
    <p class="eyebrow">ARTUR CASTIEL REIS DE SOUZA · SŁAWOMIR SZKLARZ</p>
    <h1>Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications</h1>
    <p class="small">TNO Ideation Challenge 2026 · results<br>SKELETON v1 — for approval, not the talk</p>
  </div>
  <div class="input-grid" aria-label="The four fault parameters updated by ensemble data assimilation">
    <div><small>POSITION</small><strong>x, y</strong><span>updated</span></div>
    <div><small>STRIKE</small><strong>θ</strong><span>updated</span></div>
    <div class="lit"><small>DIP</small><strong>δ</strong><span>updated</span></div>
    <div class="answer"><small>THROW</small><strong>T</strong><span>updated</span></div>
  </div>
  <p class="takeaway">→ next slide / step · ↑↓ not used · O overview · F fullscreen · S speaker notes.</p>''',
    notes='Title from Artur (2026-11-16). Co-author Eduardo Barros (paper v4) — on the title or not is open decision 1.')

add(id='how-to-read', topic='SKELETON · HOW TO READ', kind='static',
    head='What you are approving: the order, the headlines, what each slide shows, and the steps.', raw='''
  <div class="content three sk-how">
    <div class="panel"><p class="eyebrow">1 · ORDER</p><p class="small">Five parts: the challenge, what we deliver,
      Part 1 (you, workflow by workflow), Part 2 (Sławomir, left empty), next steps.</p></div>
    <div class="panel"><p class="eyebrow">2 · HEADLINES</p><p class="small">Every headline is the one sentence the
      slide must leave behind. Change any you would not say.</p></div>
    <div class="panel"><p class="eyebrow">3 · STEPS</p><p class="small">On ★ slides press → to walk the stage list:
      each stage is one change on screen in the final deck.</p></div>
  </div>
  <div class="sk-legend"><span class="sk-tag">★ STAGED</span> animated, step by step
    <span class="sk-tag">◆ INTERACTIVE</span> click / slider
    <span class="sk-tag">▢ STATIC</span> one picture
    <span class="sk-tag res">◇ RESERVED</span> left for Sławomir
    <br>Grey dashed boxes describe a drawing still to be made; pictures with a caption are the real reference
    figures (fieldbook, ideation diagrams) the animation will follow.</div>''',
    notes='Reply with slide numbers and what to change (cut, merge, move, rename, more/less steps).')

add(id='outline', topic='OUTLINE', kind='interactive', head='The talk in five parts.', raw='''
  <ol class="content sk-outline">
    <li class="panel"><a href="#/question"><b>01</b><h3>The challenge</h3><p class="fine">What we asked, and what we proposed.</p></a></li>
    <li class="panel"><a href="#/delivered-map"><b>02</b><h3>What we deliver</h3><p class="fine">From each promise to something that runs.</p></a></li>
    <li class="panel"><a href="#/part1"><b>03</b><h3>Part 1 · Libraries &amp; workflows</h3><p class="fine">Artur. Nine workflows, each animated.</p></a></li>
    <li class="panel navy"><a href="#/part2"><b>04</b><h3>Part 2 · Data assimilation</h3><p class="fine">Sławomir. Reserved.</p></a></li>
    <li class="panel"><a href="#/next-steps"><b>05</b><h3>What comes next</h3><p class="fine">Release, couple, apply.</p></a></li>
  </ol>''', notes='Panels are links: in the final deck each opens its part.')

# ---------------------------------------------------------------- 01 challenge
add(id='question', topic='01 / THE CHALLENGE', kind='staged',
    head='A corner-point grid decides where a fault can lie.',
    picture=fig(WF / 'ill-1-stair-step.png', 'reference: fieldbook ill-1 (stair-step on the synthetic grid)'),
    stages=['A plan view of the grid; nothing named.',
            'The true fault trace is drawn across it.',
            'The grid’s answer: a staircase on cell edges.',
            'Three ensemble members shift the trace; each staircase jumps from edge to edge — the forward map is not smooth.',
            'The question lands: can position, strike, dip and throw be updated by ES-MDA on a fixed grid?'],
    source='paper v4 · introduction', notes='Motivation in pictures before any words about data assimilation.')

add(id='geo-energy', topic='01 / THE CHALLENGE', kind='static',
    head='Where the fault lies decides where CO₂, pressure and heat go.', raw='''
  <div class="content three">
    <div class="panel"><p class="eyebrow">CO₂ STORAGE</p><p class="small">Spill and leakage past a fault; which sands touch across it.</p></div>
    <div class="panel"><p class="eyebrow">GEOTHERMAL</p><p class="small">A doublet near a fault: the fault position sets the cold-front path.</p></div>
    <div class="panel"><p class="eyebrow">INDUCED SEISMICITY</p><p class="small">Pressure on the fault plane as a proxy for reactivation.</p></div>
  </div>
  <p class="takeaway">Labelled on the slide as motivation (problem cards C1–C3), not as results.</p>''',
    source='ideation · problem cards C1–C3', notes='Why the geo-energy audience should care. No numbers here.')

add(id='proposed-loop', topic='01 / WHAT WE PROPOSED', kind='staged',
    head='We proposed to make fault geometry a parameter of the ensemble update.',
    picture=fig(IDEA / 'diagrams/fig01_da_loop.png', 'reference: ideation fig01 — ES-MDA loop with the fault operator inside'),
    stages=['The loop, empty.',
            'Parameters m: position, strike, length, dip, throw.',
            'The grid operator writes the fault into the corner-point grid.',
            'OPM Flow runs; pressure and gas saturation come out.',
            'ES-MDA updates m and the loop closes.',
            'The pitch: D1 fault parameterization · D2 DA workflow · D3 report.'],
    source='ideation · fig01, problems index', notes='Redrawn from fig01 one box per stage.')

add(id='proposed-plan', topic='01 / WHAT WE PROPOSED', kind='staged',
    head='The plan: eight experiments, from a smooth forward map to applications.',
    picture=fig(IDEA / 'diagrams/fig06_experiments.png', 'reference: ideation fig06 — experiments E1–E8'),
    stages=['Eight cards, E1 to E8.',
            'E1–E2: the forward map and the operator comparison.',
            'E3–E5: dip, throw, structure versus rock properties.',
            'E6–E8: observation design, localization, application.',
            'Each card gets a status chip: done / partial / open — to be confirmed with Sławomir.'],
    source='ideation · fig06', notes='Honesty slide: what was promised, before we say what was delivered.')

# ---------------------------------------------------------------- 02 delivered
add(id='delivered-map', topic='02 / WHAT WE DELIVER', kind='staged',
    head='Every promise maps to something that runs today.', raw='''
  <div class="content cols wide-left">
    <div class="stack sk-map">
      <div class="panel"><p class="eyebrow">D1 · FAULT PARAMETERIZATION</p><p class="small">→ cpg2unstructured 0.4.0 + fault-projections 0.4.0 + cpg-fault-fieldbook: nine workflows <b>(Part 1)</b></p></div>
      <div class="panel"><p class="eyebrow">D2 · DA WORKFLOW</p><p class="small">→ ES-MDA with the fault operator inside the forward model <b>(Part 2)</b></p></div>
      <div class="panel"><p class="eyebrow">D3 · REPORT</p><p class="small">→ manuscript “Moving faults inside fixed corner-point grids for ensemble data assimilation” (v4)</p></div>
    </div>
    STAGES
  </div>''',
    stages=['D1, D2, D3 on the left; nothing on the right.',
            'D1 lands on the three libraries and the nine workflows.',
            'D2 lands on the ES-MDA workflow (Part 2).',
            'D3 lands on the manuscript.'],
    source='ideation · problems index; paper v4', notes='The bridge between proposal and product.')

add(id='operators', topic='02 / WHAT WE DELIVER', kind='staged',
    head='We proposed two fault operators and sketched a third; we deliver nine workflows.',
    picture=fig(IDEA / 'diagrams/fig02_forward_operators.png', 'reference: ideation fig02 — staircase, moved grid, proposed 3-D dip + throw'),
    stages=['The three proposed operators.',
            'Staircase grows into workflows 1 and 2.',
            'Moved grid grows into workflow 3.',
            'The 3-D dip + throw sketch grows into workflows 4, 5, 6 and 9.',
            'New, not in the proposal: 7 zones and 8 field deck.'],
    source='ideation fig02 · fieldbook workflows', notes='Shows growth from proposal to delivery.')

# ---------------------------------------------------------------- 03 part 1
add(id='part1', topic='03 / PART 1', kind='divider', raw='''
  <div class="pivot-copy"><p class="eyebrow">PART 1 · ARTUR CASTIEL REIS DE SOUZA</p>
    <h2>Moving faults inside<br>a fixed grid.</h2>
    <p>cpg2unstructured · fault-projections · cpg-fault-fieldbook</p></div>''', bookend=True,
    notes='Divider.')

add(id='stack', topic='03 / THE LIBRARIES', kind='staged',
    head='Three libraries: read the grid, move the fault, teach the workflow.',
    picture=fig(IDEA / 'diagrams/fig05_software_stack.png', 'reference: ideation fig05 — software stack'),
    stages=['An empty stack.',
            'cpg2unstructured 0.4.0: reads and writes the grid, its topology, moves pillars, checks validity.',
            'fault-projections 0.4.0: projects, adapts, slides, dips, zones and exports faults.',
            'cpg-fault-fieldbook: 33 lessons, 9 workflows, function reference, limits.',
            'A dashed edge to forward-model jobs → ERT + OPM Flow: Part 2.'],
    source='pyproject / CHANGELOG of each library', notes='Versions to be re-read at build time (0.5.0 may be out).')

add(id='cpg-words', topic='03 / THE GRID', kind='staged',
    head='A corner-point grid is pillars, corner depths and named faces.',
    picture=draw('The synthetic grid of the fieldbook in plan and in section: 16 × 8 × 6 cells, 50 m × 50 m × 15 m.'),
    stages=['An empty box.',
            'Pillars appear: COORD, two points per pillar, 17 × 9 = 153 pillars.',
            'Corners sit on the pillars at depths: ZCORN, 8 per cell.',
            'Cells close: 16 × 8 × 6 = 768.',
            'One face is named as part of a fault: FAULTS.',
            'The keyword ledger appears — the strip every workflow slide uses.'],
    source='fieldbook · learn/grids', notes='Words before workflows.')

add(id='two-moves', topic='03 / THE GRID', kind='staged',
    head='Only two things can move: a pillar, and a corner along its pillar.',
    picture=fig(WF / 'why-pillars.png', 'reference: fieldbook why-pillars (drawn)'),
    stages=['A section through the grid.',
            'A pillar tilts: COORD changes.',
            'Corners slide down their pillars: ZCORN changes.',
            'Consequence: a fault across pillars cannot be slid; a horizontal fault cannot be slid or dipped.'],
    source='fieldbook · workflows/slide-3d', notes='Sets up every limit shown later.')

add(id='chooser', topic='03 / WHICH WORKFLOW?', kind='interactive',
    head='Two questions choose the workflow: should the grid change, and what should move?', raw=f'''
  <div class="content cols wide-left">
    <div class="stack">{fig(WF / 'chooser.png', 'reference: fieldbook chooser — will be redrawn as clickable SVG')}
      <div class="sk-hub">{''.join(f'<a href="#/{sid}">{n}</a>' for n, sid in [
          (1, 'wf1-stair-step'), (2, 'wf2-full-3d'), (3, 'wf3-deformation'), (4, 'wf4-slide'),
          (5, 'wf5-slide-pillars'), (6, 'wf6-dip'), (7, 'wf7-zones'), (8, 'wf8-field-deck'), (9, 'wf9-slide-3d')])}</div>
    </div>
    STAGES
  </div>''',
    stages=['A grid and a fault.',
            'No change to the grid → 1, 2, 7.',
            'The pillars move → 3, 6.',
            'The corners move → 4.',
            'Both → 5, 9.',
            'A deck on disk → 8. Every box is a link.'],
    source='fieldbook · workflows/index', notes='The hub. Every workflow slide carries a mini-chooser that comes back here.')

add(id='at-a-glance', topic='03 / WHICH WORKFLOW?', kind='static',
    head='One synthetic grid runs through every workflow.',
    picture=fig(WF / 'at-a-glance.png', 'fieldbook at-a-glance (computed): 16 × 8 × 6 cells, section J = 4, true scale'),
    source='fieldbook · workflows/index', notes='Used unmodified.')

wf_slide(1, 'wf1-stair-step', 'Stair-step: the grid stays; the fault is written on cell edges.',
         fig(WF / 'ill-1-stair-step.png', 'reference: fieldbook ill-1 (computed)'),
         ['The plan view; nothing named.', 'A map trace is drawn.',
          'The trace walks onto the edge graph, edge by edge.',
          'The edges become FAULTS: X and Y faces in two marker shapes — 15 faces.',
          'Length lands: a 750 m staircase for a 511 m trace (1.47×); 1.35× at every resolution (lesson 28).'],
         ['read_grdecl', 'build_topology', 'project_polylines', 'stitch_paths', 'path_to_faults', 'faults_text'],
         {'COORD': '–', 'ZCORN': '–', 'FAULTS': 'written'}, 'workflows/stair-step · lessons 03, 04, 28',
         'Proposal: the staircase operator.')
wf_slide(2, 'wf2-full-3d', 'Full 3D: a dipping surface becomes a staircase of X and Z faces.',
         fig(WF / 'ill-2-full-3d.png', 'reference: fieldbook ill-2 (computed)'),
         ['The section; nothing named.', 'A 45° plane enters.', 'X faces it crosses light: 48.',
          'Z faces: 16 — the 3D staircase.', 'Compare: the top trace alone gives 8.',
          'Limit chip: this staircase cannot be slid → workflow 9.'],
         ['project_fault_surface', 'faults_text_3d'],
         {'COORD': '–', 'ZCORN': '–', 'FAULTS': 'written'}, 'workflows/full-3d · lessons 05, 13, 25',
         'Grid unchanged; faces marked in 3D.')
wf_slide(3, 'wf3-deformation', 'Deformation: the pillars move onto the fault; the depths stay.',
         fig(WF / 'ill-3-deformation.png', 'reference: fieldbook ill-3 (computed)'),
         ['The same picture as workflow 1: grid and trace.', 'Targets on the nearest pillar line.',
          'Pillars move onto the trace: up to 29 m.',
          'Four gates light: validity, quality floor, corridor, chain and rim.',
          'FAULTS regenerated along the trace: 1.062× → 1.024× instead of 1.35×.',
          'Announced view change → section: 2.5D, pillars tilt into a dipping plane (up to 72 m).'],
         ['targets_from_polyline', 'adapt_grid(boundary="pinned")', 'evaluate(min_sj=0.3)'],
         {'COORD': 'changes', 'ZCORN': '–', 'FAULTS': 'regenerated'}, 'workflows/deformation · lessons 06–12, 16, 30 C',
         'Proposal: the moved-grid operator — the one compared in Part 2.')
wf_slide(4, 'wf4-slide', 'Slide: the corners move down their pillars; the throw opens faces.',
         fig(WF / 'ill-4-slide.png', 'reference: fieldbook ill-4 (computed)'),
         ['The section with the named fault.', 'Throw: 20 m, hanging wall east.',
          'The east block drops 20 m, rigidly.', 'Check: 8 faces opened, all expected, 0 unexpected.',
          'Announced view change → plan throw map: an internal tip fades from 20 m to 0.'],
         ['fault_faces_for', 'Throw(20, hanging="east")', 'slide_grid', 'opened / unexpected'],
         {'COORD': '–', 'ZCORN': 'changes', 'FAULTS': 'kept'}, 'workflows/slide · lessons 19–29',
         'Option: a throw slider 0–30 m from precomputed frames (open decision 3).', kind='interactive')
wf_slide(5, 'wf5-slide-pillars', 'Slide + pillar shift: tilt the pillars first, then slide along them.',
         fig(WF / 'ill-5-slide-pillars.png', 'reference: fieldbook ill-5 (computed)'),
         ['The section, a dashed 60° target.', 'Decision: fit the plane (A) or set the angle (B).',
          'A: pillars move onto the plane.', 'A: slide along them — 8 faces, 0 unexpected, volumes ≤ 2.05 %.',
          'B: dip 60.0° then slide — volumes ≤ 21.7 % (dip) and ≤ 11.1 % (slide).'],
         ['adapt_grid(top_trace="auto")', 'slide_grid', 'dip_grid(Dip(60), slide=Throw)'],
         {'COORD': 'changes', 'ZCORN': 'changes', 'FAULTS': 'regenerated'}, 'workflows/slide-pillars · lessons 21, 30, 31 I, 32',
         'Two routes side by side; the same start picture.')
add(id='wf5-nnc', topic='03 / WORKFLOW 5 · CHECKED IN OPM FLOW', kind='staged', wf=5,
    head='OPM Flow sees the contacts the library intended.',
    picture=draw('48 active cells; expected neighbour pairs across the fault, then the pairs OPM Flow reports, overlaid.'),
    stages=['The small model, 48 active cells.', 'Expected neighbour pairs drawn.',
            'OPM Flow 2025.10 pairs overlaid: all match, 0 unexpected.',
            'Route A’s real pillar inclinations: 63.9–67.7° (nominal 60°).',
            'Not covered: tips, branches, inactive neighbours, pinch-outs; ECLIPSE not yet run.'],
    source='workflows/nnc-benchmark (uncommitted)', notes='Validation, said plainly with its limits.')
wf_slide(6, 'wf6-dip', 'Dip: one angle in, every pillar along the fault tilts.',
         fig(WF / 'ill-6-dip.png', 'reference: fieldbook ill-6 (computed)'),
         ['The section, a vertical fault at x = 400 m.', 'Dip: 60°, pivot at the top.',
          'Pillars tilt; outline fixed → 60.0°.', 'decay = 150 m: the tilt stays local, still 60.0°.',
          'Cell-volume change shaded: up to 21.65 %.',
          'Refusals: 15° beside a parallel side refused, 30° passes; bisect lands 45° for 35°.'],
         ['Dip(60, pivot="top")', 'dip_grid', 'realized_dip', 'volume_change'],
         {'COORD': 'changes', 'ZCORN': '–', 'FAULTS': 'kept'}, 'workflows/dip-angle · lessons 31, 32',
         'Option: an angle slider (open decision 3).', kind='interactive')
wf_slide(7, 'wf7-zones', 'Zones: select the cells near a fault, or keep an edit inside them.',
         fig(WF / 'ill-7-zones.png', 'reference: fieldbook ill-7 (computed)'),
         ['The plan view and the named fault.', 'A band of ± 100 m grows from the fault.',
          '96 + 96 cells selected.', 'Written as FLTZONE.',
          'An unconfined 60° dip moves 480 of 768 cells.',
          'Confined: 192 move, 0 outside, still 60°. Too narrow → ZoneError.'],
         ['fault_zone(D=100)', 'write_zone', 'dip_grid(zone=z)'],
         {'COORD': '–', 'ZCORN': '–', 'FAULTS': 'kept', 'FLTZONE': 'written'}, 'workflows/fault-zones · lesson 33',
         'Selection changes nothing; confinement keeps an edit local.')
wf_slide(8, 'wf8-field-deck', 'Field deck: every edit is a separate INCLUDE; the master deck is never rewritten.',
         fig(WF / 'flow-8-field-deck.png', 'reference: fieldbook flow-8 — this slide is a labelled schematic'),
         ['The master deck and its INCLUDE files.', 'Read-only intake follows the INCLUDEs.',
          'Choose the edit: workflows 3–7 or 9.',
          'Written beside it: _grid.grdecl, _faults.grdecl, report, FLTZONE.',
          'Gates and a bit-exact round trip.', 'Your step: add the INCLUDE to a copy and run the simulator.'],
         ['faults_from_deck', 'adapt_deck / slide_deck / dip_deck', 'write_zone'],
         {'COORD': 'written', 'ZCORN': 'written', 'FAULTS': 'written'}, 'workflows/field-deck · lessons 11–18, 29–33',
         'A written INCLUDE is not a validated deck — said on the slide.')
wf_slide(9, 'wf9-slide-3d', 'A 3D surface can be slid if it runs along pillars, or after the pillars are moved onto it.',
         fig(WF / 'ill-9-slide-3d.png', 'reference: fieldbook ill-9 (computed)'),
         ['Three surfaces: vertical, dipping 45°, horizontal.', 'Vertical: 48 X faces, slide 10 m.',
          'Blind, layers 1–3: 24 faces; 10 → 7.5 → 2.5 → 0 m.', 'Dipping: 48 X + 16 Z; direct slide refused.',
          'Route A: pillars fitted at 45.1°, slide 15 m. Route B: 45.0°, up to 15 m off the plane.',
          'Horizontal: 64 Z faces, refused — kept as a flow barrier.'],
         ['project_fault_surface', 'slide_deck', 'adapt_grid → slide_grid', 'dip_grid(slide=Throw)'],
         {'COORD': 'changes', 'ZCORN': 'changes', 'FAULTS': 'written'}, 'workflows/slide-3d · lessons 05, 25, 30, 31 I, 32 O',
         'COORD changes only when the surface dips.')

add(id='wf-limits', topic='03 / LIMITS', kind='staged',
    head='What the workflows cannot do — measured, and the way around.', raw='''
  <div class="content cols wide-left"><table class="sk-table">
    <tr><th>Limit</th><th>Way around</th></tr>
    <tr><td>A staircase is 1.35× longer than its trace</td><td>adapt the grid: 1.024×</td></tr>
    <tr><td>A 3D projection does not move the grid</td><td>tilt the pillars (3, 6)</td></tr>
    <tr><td><b>A dipping staircase cannot be slid</b></td><td>move the pillars first (A, B)</td></tr>
    <tr><td><b>A horizontal fault cannot be slid or dipped</b></td><td><b>none</b> — keep it as a barrier</td></tr>
    <tr><td>A dip changes cell volumes (≤ 21.65 %)</td><td>check volume_change; free boundary</td></tr>
    <tr><td>A zone too narrow is refused</td><td>widen D</td></tr>
    <tr><td>An INCLUDE is not a validated deck</td><td>run the simulator</td></tr>
  </table>STAGES</div>''',
    stages=['The table, empty.', 'Length and marking.', 'Sliding and dipping — the two with no easy way around in bold.',
            'Zones and decks.'], source='fieldbook · workflows/index, reference/limits',
    notes='Condensed from 13 rows; the full list goes to appendix A1.')

add(id='part1-scorecard', topic='03 / PART 1 · PROPOSED VS DELIVERED', kind='staged',
    head='Part 1, proposed versus delivered.', raw='''
  <div class="content cols wide-left"><div class="three sk-score">
    <div class="panel"><p class="eyebrow">PROPOSED</p><p class="small">Staircase and moved grid; dip and throw sketched.</p></div>
    <div class="panel"><p class="eyebrow">DELIVERED</p><p class="small">Nine workflows, 33 lessons, tests, NNC check in OPM Flow, releases 0.4.0.</p></div>
    <div class="panel navy"><p class="eyebrow">OPEN</p><p class="small">fault-projections 0.5.0, FAULTDIM fix, packaged forward job, ECLIPSE run.</p></div>
  </div>STAGES</div>''',
    stages=['Three empty columns.', 'Proposed.', 'Delivered.', 'Open — said plainly.'],
    source='ideation problems index (T1, T2) · release state', notes='To be re-checked against releases at build time.')

add(id='handover', topic='03 / TO PART 2', kind='staged',
    head='Part 2 puts these grids inside the ensemble update.',
    picture=fig(IDEA / 'diagrams/fig01_da_loop.png', 'reference: ideation fig01 (the loop of slide 6, again)'),
    stages=['The loop from the proposal.', 'The grid-operator box fills with workflows 1 and 3: staircase versus moved grid.',
            'Then 4–6: throw and dip.', 'Hand-over to Sławomir.'],
    source='paper v4 · method', notes='Bridge into Part 2.')

# ---------------------------------------------------------------- 04 part 2 (reserved)
add(id='part2', topic='04 / PART 2', kind='reserved', raw='''
  <div class="pivot-copy"><p class="eyebrow">PART 2 · SŁAWOMIR SZKLARZ</p>
    <h2>Data assimilation.</h2><p>Reserved — written by Sławomir.</p></div>''', bookend=True, notes='Divider.')
for sid, title, material in [
        ('da-setup', 'ES-MDA set-up and the case matrix', 'fig01, fig04'),
        ('da-forward', 'Is the forward map smooth? Staircase versus moved grid', 'pilot_response, a1_*'),
        ('da-one-layer', 'One-layer results', 'errors_12, posterior_traces'),
        ('da-layered', 'Dip and throw in the three-sand model', 'v2_setup, throw_contact, v2_response'),
        ('da-posterior', 'Posteriors and model error', 'v2_posterior, v2_sensitivity'),
        ('da-takeaway', 'What the data can tell about a fault', '—')]:
    add(id=sid, topic='04 / DATA ASSIMILATION', kind='reserved', head=f'[Sławomir] {title}', raw=f'''
  <div class="content sk-reserved"><p class="eyebrow">RESERVED FOR SŁAWOMIR SZKLARZ</p>
    <p class="small">Suggested title only — keep, change or delete. Material available: {material}.</p></div>''',
        notes='Left empty on purpose.')

# ---------------------------------------------------------------- 05 next
add(id='next-steps', topic='05 / NEXT', kind='static', head='Next: release, couple, apply.', raw='''
  <div class="content three">
    <div class="panel"><p class="eyebrow">PART 1</p><p class="small">Releases; packaged forward job; ECLIPSE check of the benchmark decks.</p></div>
    <div class="panel navy"><p class="eyebrow">PART 2</p><p class="small">[Sławomir]</p></div>
    <div class="panel"><p class="eyebrow">APPLICATIONS</p><p class="small">CCS spill / leakage · geothermal doublet · Drogon or Norne.</p></div>
  </div>''', source='ideation problems index', notes='Joint slide.')
add(id='closing', topic='THE TAKEAWAY', kind='bookend', raw='''
  <div class="closing-copy"><p class="eyebrow">TAKEAWAY</p><h2>[Joint takeaway —<br>written with Sławomir]</h2>
    <p class="small">One sentence for Part 1, one for Part 2.</p></div>''', bookend=True, notes='Written last, together.')
add(id='references', topic='REFERENCES', kind='static', head='References.', raw='''
  <div class="content stack small"><p>cpg2python (cpg2unstructured) · fault-projections · cpg-fault-fieldbook — public or internal links: open decision 5.</p>
    <p>Castiel Reis de Souza, Szklarz, Barros — Moving faults inside fixed corner-point grids for ensemble data assimilation (manuscript v4).</p></div>''',
    notes='')
add(id='appendix', topic='APPENDIX', kind='static', head='Appendix.', raw='''
  <div class="content stack small"><p>A1 all 13 limits · A2 the call chain of each workflow · A3 33 lessons ↔ workflows ·
    A4 how each picture was computed (versions, commits) · A5 the NNC benchmark in detail.</p></div>''', notes='')


# ---------------------------------------------------------------- render
def stages_html(stages):
    items = []
    for i, s in enumerate(stages):
        cls = ' class="fragment"' if i else ''
        items.append(f'<li{cls}><b>{i}</b><span>{s}</span></li>')
    return f'<div class="panel sk-stages"><p class="eyebrow">STAGES · press →</p><ol>{"".join(items)}</ol></div>'


def ledger_html(ledger):
    cells = []
    for k in ['COORD', 'ZCORN', 'FAULTS', 'FLTZONE']:
        v = ledger.get(k, '–')
        cells.append(f'<span class="led {LEDGER_STATES.get(v, "wr")}"><b>{k}</b>{v}</span>')
    return '<div class="sk-ledger">' + ''.join(cells) + '</div>'


sections = []
for n, s in enumerate(slides, 1):
    kind = s['kind']
    classes = []
    if kind == 'bookend' or s.get('bookend'):
        classes.append('bookend')
    attrs = f'id="{s["id"]}" data-topic="{s["topic"]}" data-source="{s.get("source", "")}" data-kind="{KIND[kind]}"'
    if s.get('stages'):
        attrs += ' data-staged="1"'
    if s.get('wf'):
        attrs += f' data-wf="{s["wf"]}"'
    body = ''
    if s.get('head'):
        body += f'<h2>{s["head"]}</h2>'
    if 'raw' in s:
        raw = s['raw']
        if 'STAGES' in raw:
            raw = raw.replace('STAGES', stages_html(s['stages']))
        body += raw
    else:
        left = s.get('picture', '')
        if s.get('calls'):
            left += '<div class="sk-calls">' + ''.join(f'<code>{c}</code>' for c in s['calls']) + '</div>'
        if s.get('ledger'):
            left += ledger_html(s['ledger'])
        right = stages_html(s['stages']) if s.get('stages') else ''
        grid = 'cols wide-left' if right else ''
        body += f'<div class="content {grid} sk-body"><div class="sk-left">{left}</div>{right}</div>'
    if s.get('notes'):
        body += f'<aside class="notes">{s["notes"]}</aside>'
    sections.append(f'<section {attrs} class="{" ".join(classes)}">\n{body}\n</section>')

SK_CSS = r'''
.reveal h2{font-size:40px}
.sk-cover h1{font-size:50px!important;line-height:1.08!important}
.sk-kind{margin-left:auto;padding:3px 10px;background:var(--lime);color:var(--ink);font-weight:600;letter-spacing:.06em;border:1px solid var(--ink)}
.sk-kind.res{background:#fff;border:2px dashed var(--warm);color:var(--warm)}
.sk-wf{padding:3px 10px;border:1px solid var(--blue);color:var(--blue);font-weight:600;text-decoration:none!important}
.bookend .sk-wf{color:white;border-color:white}
.sk-body{display:grid}
.sk-left{display:flex;flex-direction:column;gap:10px;min-height:0;height:100%}
.sk-fig{flex:1;min-height:0;display:flex;flex-direction:column;margin:0}
.sk-fig img{flex:1;min-height:0;object-fit:contain;object-position:left top;width:100%}
.sk-fig figcaption{font-size:16px!important;color:var(--muted);margin-top:4px!important}
.sk-draw{flex:1;border:2px dashed #9aa6c8;background:repeating-linear-gradient(45deg,#f7f9ff,#f7f9ff 14px,#eef2fc 14px,#eef2fc 28px);padding:22px;display:flex;flex-direction:column;justify-content:center}
.sk-draw span{font:600 16px Plex,sans-serif;letter-spacing:.1em;color:var(--muted)}
.sk-draw p{font-size:22px;margin-top:10px}
.sk-stages{padding:16px 18px;overflow:hidden}
.sk-stages .eyebrow{margin:0 0 8px;font-size:16px}
.sk-stages ol{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:5px}
.reveal .sk-stages li.fragment{opacity:1!important;visibility:inherit!important;transform:none!important}
.sk-stages li{display:flex;gap:10px;font-size:17px;line-height:1.25;padding:5px 8px;border-left:4px solid transparent;color:var(--muted)}
.sk-stages li b{flex:none;width:22px;height:22px;border-radius:50%;background:var(--line);color:var(--ink);font-size:14px;display:grid;place-items:center}
.sk-stages li.done{color:var(--ink);border-left-color:var(--blue)}
.sk-stages li.done b{background:var(--blue);color:white}
.sk-stages li.now{background:var(--lime);color:var(--ink);border-left-color:var(--ink)}
.sk-stages li.now b{background:var(--ink);color:white}
.sk-calls{display:flex;flex-wrap:wrap;gap:6px}
.sk-calls code{font:500 16px/1.2 ui-monospace,Menlo,Consolas,monospace;padding:4px 8px;background:white;border:1px solid var(--line);color:var(--blue)}
.sk-ledger{display:flex;gap:6px}
.sk-ledger .led{flex:1;font-size:16px;padding:4px 8px;border:1px solid var(--line);display:flex;gap:8px;align-items:baseline}
.sk-ledger .led b{font-size:14px;letter-spacing:.08em}
.sk-ledger .off{color:#8a90a8}
.sk-ledger .chg{background:var(--blue);color:white;border-color:var(--blue)}
.sk-ledger .wr{background:var(--warm);color:white;border-color:var(--warm)}
.sk-ledger .kept{background:var(--mist)}
.reveal ol.sk-outline{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:16px}
.sk-outline li{padding:22px}
.sk-outline a{text-decoration:none!important;color:inherit!important;display:block;height:100%}
.sk-outline b{font:500 40px Geologica,sans-serif;color:var(--blue)}
.sk-outline .navy b{color:var(--lime)}
.sk-outline h3{font-size:24px;margin-top:10px}
.reveal .content.sk-how{top:200px!important;bottom:250px!important}
.sk-legend{position:absolute;left:56px;right:56px;bottom:70px;font-size:19px;line-height:1.9;color:var(--ink)}
.sk-legend .sk-tag{display:inline-block;margin:0 6px 0 18px;padding:0 8px;background:var(--lime);border:1px solid var(--ink);font-weight:600;font-size:15px;letter-spacing:.06em}
.sk-legend .sk-tag:first-child{margin-left:0}
.sk-legend .sk-tag.res{background:white;border:2px dashed var(--warm);color:var(--warm)}
.sk-map .panel{padding:14px 20px}
.sk-map .eyebrow{margin:0 0 4px;font-size:15px}
.sk-map .small{font-size:19px}
.sk-hub{display:flex;gap:6px}
.sk-hub a{flex:1;text-align:center;font:600 22px Geologica,sans-serif;padding:6px 0;border:2px solid var(--blue);text-decoration:none!important}
.sk-hub a:hover{background:var(--blue);color:white!important}
.sk-reserved{border:3px dashed var(--warm);display:flex;flex-direction:column;justify-content:center;align-items:center;text-align:center;padding:30px}
.reveal .sk-table{font-size:17px!important;margin:0}
.reveal .sk-table td,.reveal .sk-table th{font-size:17px!important;line-height:1.25;padding:5px 8px}
.reveal .sk-table td:first-child{width:58%}
.sk-table td,.sk-table th{padding:5px 8px;border-bottom:1px solid var(--line);text-align:left}
.sk-score{grid-template-columns:repeat(3,1fr)}
.sk-score .panel{padding:16px}
.sk-score .small{font-size:19px}
'''

SK_JS = r'''
(function(){
  const LOGO_WHITE = "%s", LOGO_BLUE = "%s";
  const slides = [...document.querySelectorAll('.slides>section')];
  slides.forEach((slide, index) => {
    const bookend = slide.classList.contains('bookend');
    const header = document.createElement('header');
    header.className = 'slide-header';
    const logo = document.createElement('img'); logo.src = bookend ? LOGO_WHITE : LOGO_BLUE; logo.alt = 'TNO';
    const topic = document.createElement('span'); topic.textContent = slide.dataset.topic;
    header.append(logo, topic);
    if (slide.dataset.wf) {
      const wf = document.createElement('a'); wf.className = 'sk-wf'; wf.href = '#/chooser';
      wf.textContent = 'W' + slide.dataset.wf + ' / 9 · hub'; header.append(wf);
    }
    const kind = document.createElement('span');
    kind.className = 'sk-kind' + (slide.dataset.kind.startsWith('◇') ? ' res' : '');
    kind.textContent = slide.dataset.kind; header.append(kind);
    const footer = document.createElement('footer'); footer.className = 'slide-footer';
    const label = document.createElement('span');
    label.textContent = 'IDEATION CHALLENGE 2026 · SKELETON v1' + (slide.dataset.source ? ' · ' + slide.dataset.source.toUpperCase() : '');
    const folio = document.createElement('span');
    folio.textContent = String(index + 1).padStart(2, '0') + ' / ' + slides.length;
    footer.append(label, folio);
    slide.prepend(header); slide.append(footer);
  });
  function sync(){
    const slide = Reveal.getCurrentSlide(); if (!slide) return;
    const items = [...slide.querySelectorAll('.sk-stages li')];
    const n = slide.querySelectorAll('.sk-stages li.fragment.visible').length;
    items.forEach((li, i) => { li.classList.toggle('now', i === n); li.classList.toggle('done', i < n); });
  }
  Reveal.initialize({ width: 1280, height: 720, margin: .035, center: false, hash: true,
    transition: 'none', backgroundTransition: 'none', controls: true, controlsLayout: 'edges',
    progress: true, slideNumber: false, fragmentInURL: true });
  ['ready','fragmentshown','fragmenthidden','slidechanged'].forEach(e => Reveal.on(e, sync));
})();
''' % (logo_white, logo_blue)

html = f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>SKELETON v1 — Updating Fault Position Using Data Assimilation Techniques for Geo Energy Applications</title>
<style>{reveal_css}</style>
<style>{deck_css}</style>
<style>{SK_CSS}</style>
</head><body>
<div class="reveal"><div class="slides">
{chr(10).join(sections)}
</div></div>
<script>{reveal_js}</script>
<script>{SK_JS}</script>
</body></html>
'''
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text(html, encoding='utf-8')
print(OUT, f'{len(html)/1e6:.2f} MB', len(slides), 'slides',
      sum(1 for s in slides if s.get('stages')), 'staged')
