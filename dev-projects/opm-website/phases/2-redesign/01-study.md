# Study — 2-redesign

Inputs: PROPOSAL.md (phase 1), ADR-001..011, the 4 council reports, `docs/legacy-inventory.csv` (399 rows), the live site, and the 2022 logo PNGs.

## Findings that shaped the design
1. **Logo files are Adobe RGB (1998).** The phase-1 hex values (#460062 / #CD9022 / #47763A) were raw device values. The ICC-converted sRGB values are #510064 / #E19101 / #1B7732 → ADR-R02.
2. **No vector master exists.** The logo was rebuilt from the PNG with measured fits, validated by IoU ≥ 99.4% per region → ADR-R01. Artur's rule: no redesign; any variation is shown beside the original.
3. **The content audit corrected phase-1 assumptions** (`design/content/content-audit.md`), adopted as ADR-R06:
   - the live RHEL yum repo `/package/` is missing from the plan;
   - no slug is truncated (6 wrong, 24 long);
   - the supported-OS statements conflict;
   - posts contain wrong-release links;
   - commands contain curly quotes;
   - there are 7 partners, not 5;
   - the Zenodo DOI stops at 2025.04.
4. **Imagery:** the only strong real images are simulation renders (Sleipner SGAS, SPE11 CSP, the Norne saturation series), all on white → light hero (ADR-R03). There are no photos, so the no-stock-imagery rule holds.
5. **Release history:** 23 final releases from 2015.04 to 2026.04, plus 2026.10 in preparation, twice a year. PR counts exist only for 2026.04 → equal-thickness Release Strata (ADR-R04).
6. **Tooling constraint:** no npm anywhere in the design toolchain. Tokens, partials and images are handled by Python generators, which carry over to the Hugo CI (handoff §1).
