---
id: ISSUE-035
title: "Cite the 13 December version DOI for the Goel Zenodo priority claim"
severity: minor
priority: P3
category: citations
labels: ["documentation", "citations"]
confidence: high
submit_ready: true
affected: ["problems/depolarizing-threshold-bracket/README.md:13,23,59", "https://doi.org/10.5281/zenodo.25162752", "https://doi.org/10.5281/zenodo.25162753"]
source_finding_ids: []
source_candidate_ids: ["FRESH-CITATIONS-04"]
---

## Summary

The README dates Goel's claimed Schwarz criterion to 13 December 2026 'before the proof here' and links the concept DOI 10.5281/zenodo.25162752. That DOI now resolves to version v5 (record 25567425, publication date 24 December 2026); the 13 December version is v1.04 under the version DOI 10.5281/zenodo.25162753. A reader following the citation to verify the priority date sees a record published a day after the collection's 23 December release.

## Impact

A date-sensitive priority claim points to a later version, so the cited record does not itself substantiate the 13 December date.

## Evidence

- `problems/depolarizing-threshold-bracket/README.md:13` — 'claimed by Goel (Zenodo [10.5281/zenodo.25162752](https://doi.org/10.5281/zenodo.25162752), 13 December 2026, before the proof here; ...)'
- `problems/depolarizing-threshold-bracket/README.md:23,59` — Plain-text references to Zenodo 10.5281/zenodo.25162752 dated 13 December 2026.
- `curl -sSIL https://doi.org/10.5281/zenodo.25162752` — Redirects to https://zenodo.org/records/25567425.
- `https://zenodo.org/api/records/25162752 and API record 25162753` — 25162752 metadata.version='v5', publication_date='2026-12-24', doi='10.5281/zenodo.25567425', conceptdoi='10.5281/zenodo.25162752'; record 25162753 version '1.04', publication_date '2026-12-13'.
- `Zenodo API PDFs/v5 chronology` — v5 chronology lists '2026-12-13, 18:07 UTC - v1.04: doi:10.5281/zenodo.25162753 (latest 25162752)'.

## Reproduction

curl -sSL https://doi.org/10.5281/zenodo.25162752; curl -sSL https://doi.org/10.5281/zenodo.25162753; query https://zenodo.org/api/records/25162752 and /25162753 and compare metadata.version/publication_date.

## Expected vs actual

| | |
|---|---|
| **Expected** | The link supporting the date-sensitive priority claim points to the 13 December version (10.5281/zenodo.25162753, v1.04) or the README states which version it cites. |
| **Actual** | All references point to the concept DOI, which resolves to v5 dated 24 December 2026. |

## Proposed fix

Change the line-13 link and the line-23/59 references to https://doi.org/10.5281/zenodo.25162753 and label it v1.04, 13 December 2026; keep 25162752 only if referring to the latest version.

## Acceptance criteria

- [ ] Every Goel citation in depolarizing-threshold-bracket links to 25162753 for the 13 December priority claim or explicitly states which version is cited.
- [ ] The linked record's publication date matches the date stated in the README.

## Notes / uncertainty

The README's 'Theorem 3 and Proposition 4' are its own theorem numbers, not Goel's; no claim is made that those labels changed. Other Zenodo citations checked matched their claims/versions. Separately, the four Zenodo DOIs that returned HTTP 429 in the audit cache (24865975, 25252842, 23509172, 23539836) resolved live with HTTP 200 on 2026-12-24; do not describe them as dead in any issue text.
