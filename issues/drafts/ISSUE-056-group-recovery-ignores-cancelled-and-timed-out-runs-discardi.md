---
id: ISSUE-056
title: "Group recovery ignores cancelled and timed-out runs, discarding successful groups"
severity: minor
priority: P3
category: workflow
labels: ["ci", "workflow"]
confidence: high
submit_ready: false
affected: [".github/workflows/lean.yml:127-147", "GitHub Actions run 51434650475 (7b4591f: group 1 cancelled, groups 2-5 success, run conclusion cancelled)", "data/github_history_analysis.json:1560-1600,1900-1912", "sources/github/logs/run-51438228280.log:309"]
source_finding_ids: ["GH-08"]
source_candidate_ids: ["FRESH-LEAN-CI-05"]
---

## Summary

finished_projects queries only `workflows/lean.yml/runs?event=push&status=failure` and requires run conclusion 'failure'. A job timeout is reported as run conclusion 'cancelled', so cancelled runs are never queried. Run 14 at 7b4591f had group 1 cancelled and groups 2-5 successful, yet its successful groups were not recovered; run 15 rebuilt projects that had succeeded in run 14 (inferred from selected lists and group conclusions). The API queries are also unpaginated.

## Impact

Successful partial work is thrown away after any job timeout, causing redundant multi-hour rebuilds and leaving no reusable provenance for the groups that did succeed. This amplifies the ExactGapFamilyTwo timeout and slows recovery.

## Evidence

- `.github/workflows/lean.yml:127-147` — runs = api('workflows/lean.yml/runs?event=push&status=failure'); loop requires run['conclusion'] == 'failure'; no cancelled query.
- `sources/github/jobs/51434650475.json` — Run 14 at 7b4591f: group 1 cancelled; groups 2-5 success; overall run conclusion cancelled.
- `data/github_history_analysis.json:1560-1600,1900-1912` — Run 14 selected 8 projects / reused 191; history analysis infers run 15 rebuilt 7 projects that had succeeded at run 14 from selected lists and group conclusions.
- `sources/github/logs/run-51438228280.log:309` — Run 15 plan selected 13 projects and reused 197; no recovery line cites 7b4591f.

## Reproduction

cd /Volumes/GitVault/Username/docxology/Private/audit-sota && jq -r '.jobs[] | [.name,.conclusion] | @tsv' sources/github/jobs/51434650475.json && grep -n 'status=failure\|conclusion.*failure' /Volumes/GitVault/Local/tmp/sota-live/.github/workflows/lean.yml

## Expected vs actual

| | |
|---|---|
| **Expected** | Recovery considers both failed and cancelled runs, banks successful groups/jobs from both, records run/job provenance, and paginates the API results as needed. |
| **Actual** | Only failed runs are inspected; timed-out/cancelled runs are invisible to recovery, so successful groups are rebuilt and their evidence is lost. |

## Proposed fix

Query both status=failure and status=cancelled (or list completed runs and filter per run/job), keep the existing head_sha/attempt/plan-log validation, bank successful groups from cancelled runs, and add pagination for run and job lists.

## Acceptance criteria

- [ ] A cancelled run with successful groups contributes those projects to the next plan's reuse map.
- [ ] Timed-out runs' successful groups are logged with run/job provenance.
- [ ] Recovery remains fail-closed when logs or API data are missing.

## Notes / uncertainty

Prior GH-08 covers this; fresh evidence confirms run 14 groups 2-5 succeeded while the run conclusion was cancelled. Pagination is a secondary efficiency limitation. Overlaps ISSUE-005 (timeouts make cancelled-run recovery frequent) and ISSUE-030 (provenance would naturally record the build job).
