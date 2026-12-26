---
id: ISSUE-006
title: "Published HEAD has no green Lean run, the live badge says failing, and the About page says the workflow builds every project"
severity: major
priority: P1
category: verification
labels: ["lean", "ci", "verification", "documentation"]
confidence: high
submit_ready: false
affected: ["README.md:3,460", ".github/workflows/lean.yml", "sources/site/about.html:56 (https://sotaresearch.org/about.html)", "red-team/live/badge.svg", "commit fa9259a13ae1a2f902e2bbe50e4909ff180f4154", "GitHub Actions run 51438228280", "GitHub Actions run 50964215943 (e18ec6c)", "GitHub Actions run 50927171072 (e7d8a14)"]
source_finding_ids: ["CI-03", "LV-03", "GH-01", "GH-07", "LV-01", "SE-16", "SE-01"]
source_candidate_ids: ["FRESH-LEAN-CI-02", "FRESH-OPS-GOV-05"]
---

## Summary

The repository badge points at the latest Lean workflow run on main and the live badge title is 'Lean checked - failing'. At pinned HEAD fa9259a the only run is 51438228280, which was cancelled after 13 projects were selected, 12 built directly, 197 reused and ExactGapFamilyTwo timed out. The latest conclusion-success run (50964215943 at e18ec6c) was plan-only and built zero projects, and the last substantive green build was 50927171072 at e7d8a14 (197 results). No green run attests the current 202-result tree, while the About page says 'Our GitHub workflow builds every project' even though the workflow is changed-only and reuses verified inputs.

## Impact

The public site and README overstate current verification state: readers may treat the 202-result catalogue at the published commit as passing CI, and a failing badge next to a catalogue that claims Lean verification undermines trust. The About copy misdescribes the incremental workflow.

## Evidence

- Live workflow badge (https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/workflows/lean.yml/badge.svg?branch=main) — <title>Lean checked - failing</title>.
- `README.md:3` — Badge image and link target the lean.yml workflow on branch main; README.md:460 itself says the workflow builds new and changed projects and reuses a successful check when inputs match.
- `https://sotaresearch.org/about.html` (line 56) — About page says: 'Our GitHub workflow builds every project.'
- GitHub Actions run history for `lean.yml` (https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/workflows/lean.yml) — Latest run 51438228280 at fa9259a concluded cancelled; latest conclusion-success run 50964215943 at e18ec6c (2026-12-22T03:34:03Z -> 03:34:16Z) was plan-only; last substantive build success 50927171072 at e7d8a14.
- GitHub Actions runs 51438228280 and 50964215943 (https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280 and /50964215943) — Pinned run groups 2-5 success, group 1 cancelled (12 built, 1 cancelled); e18ec6c run's only build job 'Build proof projects (group ${{ matrix.group }})' was skipped.
- GitHub Actions run 50964215943 log — last verified commit on main: e7d8a147...; scope: 13 project(s) changed since e7d8a147...; count=0, no build matrix.
- GitHub Actions run 50927171072 log — The last substantive green run built changed projects at e7d8a14 (197-result tree), before the 18 newest 23 December records existed.

## Reproduction

curl -sS https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/workflows/lean.yml/badge.svg?branch=main | grep title
gh run list --repo continuable-intelligence/continuable-intelligence-mathematical-results --workflow lean.yml --limit 10 --json databaseId,headSha,conclusion,createdAt
gh run view 50964215943 --repo continuable-intelligence/continuable-intelligence-mathematical-results --json jobs --jq '.jobs[] | [.name,.conclusion] | @tsv'
curl -sS https://sotaresearch.org/about.html | grep -n 'builds every project'

## Expected vs actual

| | |
|---|---|
| **Expected** | The badge and latest successful run at the published commit or tag certify the published 202-result tree. Site and README wording describes the actual incremental workflow (new/changed projects built, verified identical inputs reused) and does not imply a passing check when the latest run is cancelled. |
| **Actual** | Live badge title is 'Lean checked - failing'; HEAD run is cancelled; the latest conclusion-success run built zero projects; the last substantive green build is e7d8a14 at 197 results; the About page says the workflow builds every project. |

## Proposed fix

Fix the ExactGapFamilyTwo timeout (see the separate ExactGapFamilyTwo build-timeout issue) and obtain a successful run at HEAD or publish a tag with its own green run. Until then remove or qualify the badge and link to current run status without implying pass; do not treat zero-build plan-only runs as coverage of the published tree. Change About copy to 'builds new and changed projects and reuses verified identical inputs', matching README.md:460.

## Acceptance criteria

- [ ] The badge resolves to passing for the published commit/tag, and the latest successful run at that commit builds or replay-verifies every selected project and logs coverage.
- [ ] README and About page do not imply a passing Lean check while the latest run is cancelled.
- [ ] About page wording matches the incremental workflow and qualifies reuse, consistent with README.md:460.

## Notes / uncertainty

The public-status and public-wording problems share one root cause: a plan-only conclusion-success run at e18ec6c verified nothing (0 projects built), the last substantive green build was e7d8a14 at 197 results, and neither attests the 18 newest records. Counts are 13 selected and 12 built directly. Related to the ExactGapFamilyTwo build-timeout and release-log gating issues.
