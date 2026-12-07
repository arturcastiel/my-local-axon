# Phase prohibitions — 2-redesign

- Do NOT implement backend: no nginx config, deploy pipeline, CI workflows, data bots or migration converters (ADR-011). These stay as specification in PROPOSAL.md.
- Do NOT build the Hugo site. The prototype is plain static HTML/CSS, with no build step and no npm.
- Do NOT invent facts or numbers. Every stat in mock-ups must come from audited data with a source and an "as of" date, or be visibly marked as a placeholder.
- Do NOT use stock imagery, carousels, count-up numbers, jet/rainbow colour maps, ochre text on white, or a redrawn logo.
- Do NOT hotlink production assets that may change. Reference legacy media by its frozen /wp-content/uploads/ path only.
