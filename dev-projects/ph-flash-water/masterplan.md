# Masterplan — Water in the compositional flash (Henry's law + fugacity) for OPM

## Phase graph (directed)

- **1-study** → frame goal, scope, priorities; ingest basis deck, OPM code, literature map → gate (Artur + AXON ≥ 7)
- **2-literature** → annotated review per approach (Henry, SW-EOS, γ–φ, three-phase flash, thermal, data) with parameter tables
- **3-method** → methodology document: equations, algorithm, every open question answered; approach decision (ADR)
- **4-prototype** → Python reference implementation; reproduces published solubility / water-content data within stated error
- **5-opm-spec** → implementation spec for opm-common: classes, data, keywords, tests, PR sequence
- **6-deck** → animated deck in the PH-Flash v34 style explaining the method

3-method and 4-prototype iterate: the prototype checks the method against data before the spec is written.
Phases are added by: code-dev phase new
