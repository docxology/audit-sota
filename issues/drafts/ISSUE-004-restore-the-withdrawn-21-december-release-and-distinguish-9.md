---
id: ISSUE-004
title: "Restore the withdrawn 21 December release and distinguish 9 new results from 9 re-released results"
severity: major
priority: P1
category: release-history
labels: ["documentation", "release-history", "transparency"]
confidence: high
submit_ready: true
affected: ["README.md:9-14", "sources/site/about.html:43-46", "sources/site/assets/results.js releases", "commit b520eda59138d038024c68540c40a69275b63b8d (2026-12-21 publish 13 results, 197 total)", "commit e18ec6c6a430dd85026b8e6f919210b4a71fa3b7 (2026-12-21 withdraw 13 results, 184 total)", "commit 00d80073cfca4105c8cda9444ce2077ce1e87243 (2026-12-23 add 10 directories)", "commit fa9259a13ae1a2f902e2bbe50e4909ff180f4154 (2026-12-23 add 8 consolidated/restored records)", "13 withdrawn ids: borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, column-two-pencil-separated-regime, g1-absolute-stability-exact, g1-odd-zames-falb-threshold, g1-window-hierarchy-reaches-margin, harmonic-interval-value-two-count, lundberg-family-column-two-cap, pair-mortality-finitely-many-bases, pair-mortality-orbit-padic-trap, ppt-squared-four-cptp-bridge, symmetrized-tridisc-parrott-four-by-four", "9 new records dated 2026-12-23: binary-rota-basis-ranks-four-five, depolarizing-threshold-bracket, exact-query-all-gaps, hadwiger-matching-reduction-plane-seven, hamiltonian-cayley-p-times-two, lieb-thirring-sum-three, mub-ten-six-parity-classes, thrackle-pattern-laws-even-eight, zaremba-bound-five-powers-of-seven", "9 returning entries dated 2026-12-23: borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, ppt-squared-four-cptp-bridge (5 same-path restorations); g1-stability-and-zames-falb, harmonic-valence-quadratic-pencils, pair-mortality-rational-parameters (3 consolidations covering 7 withdrawn ids); tridisc-tetrablock-least-size-three (restructured from symmetrized-tridisc-parrott-four-by-four)"]
source_finding_ids: ["GH-04", "GH-05", "CI-02", "XR-03", "SE-08", "MS-CS2-06", "SAT2-03", "CS01-01", "CR-04", "IE-PAR-03", "SAT1-04", "OS-22"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-01", "FRESH-OPS-GOV-02", "FRESH-OPS-GOV-03"]
---

## Summary

The README, About page and results.js show only four releases (45/50/89/18 = 202) and omit the 13-result publication of 21 December 2026 (commit b520eda) and its withdrawal six hours later (commit e18ec6c). The 23 December bucket is presented as 18 new results, but it is 9 unrelated new records plus 9 entries that restore or consolidate all 13 withdrawn records (5 same-path restorations, 3 consolidation studies covering 7 withdrawn ids, and 1 restructured record). Readers cannot see the retraction or the mapping from withdrawn ids to current locations.

## Impact

Readers, citers and verifiers relying on the public publication log or site release list see an apparently linear growth to 202 and have no public notice that 13 records were published and withdrawn, that five slugs were reused for new content, or that eight withdrawn URLs return 404. This undermines release-history transparency and citation stability.

## Evidence

- `README.md:9-14` — Rows: 27 November 2026 | 45 | 45; 4 December 2026 | 50 | 95; 11 December 2026 | 89 | 184; 23 December 2026 | 18 | 202. No 21 December row.
- `https://sotaresearch.org/about.html` (release list) and `https://sotaresearch.org/assets/results.js` (`.releases`) — Only four release rows: 2026-11-27 (45), 2026-12-04 (50), 2026-12-11 (89), 2026-12-23 (18); no 2026-12-21 entry.
- `git show --format='%H %ad %s' --date=iso-strict -s b520eda e18ec6c` — b520eda 2026-12-21T13:56:17-08:00 'Publish 21 December 2026: 13 new result(s), 197 in the collection'; e18ec6c 2026-12-21T19:32:39-08:00 'Withdraw the publication of 21 December 2026: 13 results, 184 in the collection'.
- `git show --name-status b520eda e18ec6c` — b520eda adds and e18ec6c deletes exactly the same 13 problem directories listed in affected.
- `git show --name-status 00d8007 fa9259a` — 00d8007 adds 10 directories (9 new plus tridisc-tetrablock-least-size-three); fa9259a adds 8 directories (5 same-path restorations and g1-stability-and-zames-falb, harmonic-valence-quadratic-pencils, pair-mortality-rational-parameters). Of the 18 records dated 2026-12-23, 10 were first added in 00d8007, 5 in b520eda and 3 in fa9259a.
- `live probe of withdrawn slugs` — The 5 reused slugs return HTTP 200 with consolidated content; the 8 non-reused withdrawn slugs return HTTP 404.
- `README.md:14` and `https://sotaresearch.org/about.html` — 23 December row says '18' new results and '+18'; 45+50+89+18=202 is arithmetically correct, so the defect is composition and omission of the withdrawal.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git && cd continuable-intelligence-mathematical-results && git show --name-status b520eda e18ec6c 00d8007 fa9259a && sed -n '9,14p' README.md && curl -sS https://sotaresearch.org/about.html | grep -n '27 November\|4 December\|11 December\|23 December\|21 December' && curl -sS https://sotaresearch.org/assets/results.js | jq '.releases' && for id in <withdrawn-ids>; do curl -s -o /dev/null -w "$id %{http_code}\n" "https://sotaresearch.org/research/$id/"; done

## Expected vs actual

| | |
|---|---|
| **Expected** | The public publication log and site release list disclose the 21 December publication and withdrawal (for example a withdrawn row or errata/changelog entry), label 23 December as 9 new results plus 9 restored/consolidated results, and map each withdrawn id to its current surviving location. |
| **Actual** | The README and site show only four rows, no 21 December entry and no errata; 18 is presented as a normal new-results count; eight withdrawn URLs return an unexplained 404. |

## Proposed fix

Add a retained 21 December 2026 row marked withdrawn (13 published, 197 total; withdrawn same day, back to 184) or an errata/changelog entry linked from the publication log. Label the 23 December release as '9 new + 9 restored/consolidated' and include the mapping: 5 same-path restorations; g1-stability-and-zames-falb, harmonic-valence-quadratic-pencils and pair-mortality-rational-parameters consolidating 7 withdrawn ids; tridisc-tetrablock-least-size-three replacing symmetrized-tridisc-parrott-four-by-four. Optionally serve 410/Gone or a notice on the eight absent URLs.

## Acceptance criteria

- [ ] README publication log, About page release list and results.js releases include the 21 December 2026 withdrawal note or row.
- [ ] The 23 December entry discloses that 9 of the 18 records restore or consolidate the 13 withdrawn entries and links the mapping.
- [ ] The eight withdrawn URLs that are absent return a deliberate status or notice rather than an unexplained 404.
- [ ] Total counts remain consistent with the retained history (45/50/89/13-withdrawn/18-with-9-returning = 202).

## Notes / uncertainty

Fresh git re-derivation confirms 13 withdrawn directories, 5 restorations, 3 consolidations covering 7, and 1 restructured record. The arithmetic 184+18=202 is correct; the defect is composition and omission of the withdrawal. Site-log history is not proven from a pre-withdrawal capture, but the README row removal is proven by history and the current site has no row. No intent is alleged.
