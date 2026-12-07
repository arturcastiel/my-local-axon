# Project: Personal website (arturcastiel.github.io) — v2 live
slug:            personal-website
schema-version:  v4
status:          active
legacy:          false
phase:           2-live
workflow-step:   deployed
branch:          main (= v2-variants 146c92a, pushed 2026-11-17; v2-preview/v2-variants stay local)
codebase:        /home/arturcastiel/projects/personal-website-v2  (clone of arturcastiel/src_website, React + Vite)
parent:          (none)
related:         [opm-website (unrelated OPM site — do not touch)]
sub-projects:    []
created:         2026-11-16
updated:         2026-11-17

## Working Context
- Goal: a redesign the owner can review offline. Theme: scroll = drilling (strata parallax, well rail
  with decorative depths of 500 m per section, a fault that slips across the dark Projects band).
- Offline preview: C:\manipulation\website-v2\index.html (JS/CSS inlined so it runs from file://;
  fonts come from Google Fonts, so it needs internet). Packager: session files/website_offline.py.
- NEVER run `npm run deploy` (publishes live via gh-pages) and never push without the owner's approval.
  First approved deploy: 2026-11-17 (live = composed-plus + crimson + Trap AC gas logo, io commit e492593).
  Git auth: the stored credential can't see src_website; use per-command env
  GIT_CONFIG_COUNT=2 KEY_0=credential.helper VALUE_0='' KEY_1=credential.helper VALUE_1='!gh auth git-credential'.
- Backups of each live version: branch previous-site-YYYY-MM-DD in both arturcastiel.github.io and src_website
  (older ones: io old-website, previous-site; src classic-design).
- Open questions: CEFR levels for languages (data has only 1–5 bars).
