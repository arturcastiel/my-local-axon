# Project: DARSim fractures — Monte Carlo pEDFM/EDFM port
slug:            darsim-frac
schema-version:  v4
status:          active
legacy:          false
phase:           1-study
workflow-step:   build
branch:          main
codebase:        /home/arturcastiel/projects/darsim-frac/darsim-new
parent:          (none)
sub-projects:    []
created:         2026-11-20
updated:         2026-11-20

## Working Context
- Port arturcastiel's vectorized Monte Carlo pEDFM/EDFM (darsim-release, case1 branch) into ADMIRE-Public/darsim (new architecture, analytical pEDFM/EDFM), minimally invasive.
- Then: test, fix old-version bugs, compare MC vs analytical, find bottlenecks, open upstream PR.
- Workspace: /home/arturcastiel/projects/darsim-frac/{darsim-new, darsim-release, darsim-release-case1 (worktree), darsim-private, darsim-blackoil, darsim-artur}
