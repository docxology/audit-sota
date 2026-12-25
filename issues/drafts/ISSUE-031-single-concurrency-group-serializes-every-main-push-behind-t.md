---
id: ISSUE-031
title: "Single concurrency group serializes every main push behind the multi-hour heavy job"
severity: medium
priority: P2
category: workflow
labels: ["ci", "workflow", "latency"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:18-21", "GitHub Actions run 51438228280 (fa9259a)", "GitHub Actions run 51434650475 (7b4591f)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-LEAN-CI-14"]
---

## Summary

The workflow has one concurrency group keyed by workflow and ref with cancel-in-progress: false. Run 51438228280 for fa9259a was created at 2026-12-23T21:06:59Z, but its plan job did not start until 2026-12-24T02:38:30Z because run 14's group 1 was still timing out; the run then took another 350 minutes. A push to main cannot even run the fast plan/fast groups while a heavy proof is active, and the published tree waited over 11 hours for its cancelled result.

## Impact

Fast feedback, planning and badge status are blocked behind multi-hour heavy certificates. A new main push can wait hours before even its plan runs, and quick successive pushes can displace pending runs in the same group, delaying or losing verification results.

## Evidence

- `.github/workflows/lean.yml:18-21` — concurrency group: lean-lake-${{ github.workflow }}-${{ github.ref }}; cancel-in-progress: false.
- `sources/github/workflow_runs.json` — Run 51438228280 for fa9259a created 2026-12-23T21:06:59Z, updated 2026-12-24T08:28:57Z.
- `sources/github/jobs/51438228280.json` — Discover proof projects started 2026-12-24T02:38:30Z; group 1 ended 08:28:57Z.
- `sources/github/jobs/51434650475.json` — Run 14 group 1 completed 2026-12-24T02:38:26Z, immediately before run 15's plan started (4 seconds later); run 14 group 1 had started 2026-12-23T20:48:19Z.

## Reproduction

cd /Volumes/GitVault/Username/docxology/Private/audit-sota && jq -r '.workflow_runs[] | select(.id==51438228280) | [.created_at,.updated_at] | @tsv' sources/github/workflow_runs.json && jq -r '.jobs[] | [.name,.started_at,.completed_at] | @tsv' sources/github/jobs/51438228280.json && jq -r '.jobs[] | select(.name=="Build proof projects (group 1)") | [.started_at,.completed_at] | @tsv' sources/github/jobs/51434650475.json

## Expected vs actual

| | |
|---|---|
| **Expected** | A new push starts planning and fast verification promptly; heavy certificate jobs do not block unrelated verification/badge updates. |
| **Actual** | Every main run queues behind an active heavy job (observed 5h31m delay from creation to plan start); close-together pushes can be left pending/cancelled in favour of a later run. |

## Proposed fix

Separate the heavy ExactGapFamilyTwo/heavy-certificate workflow or concurrency group from the fast path; use cancel-in-progress: true for superseded commits if safe, or a matrix job per module with independent queues; document the concurrency policy.

## Acceptance criteria

- [ ] A push to main starts its plan job immediately even if a heavy certificate job is running.
- [ ] Fast groups and badge status are not blocked by the heavy job.
- [ ] Superseded runs are handled intentionally and logged.

## Notes / uncertainty

Observed queue delay is 5h31m from creation to plan start, then a 350-minute timeout. The prior audit noted the queue in prose but did not file it as a separate workflow defect. Overlaps ISSUE-005 and ISSUE-006.
