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

The workflow has one concurrency group keyed by workflow and ref with `cancel-in-progress: false`. Run 51438228280 for fa9259a was created at 2026-12-23T21:06:59Z, but its plan job did not start until 2026-12-24T02:38:30Z because the preceding run's group 1 was still timing out; its own group 1 then ran for 350 minutes before the run was cancelled at 2026-12-24T08:28:57Z. A push to main cannot even run the fast plan/fast groups while a heavy proof is active, and the published tree waited over 11 hours for its cancelled result.

## Impact

Fast feedback, planning and badge status are blocked behind multi-hour heavy certificates. A new main push can wait hours before even its plan runs, and quick successive pushes can displace pending runs in the same group, delaying or losing verification results.

## Evidence

- `.github/workflows/lean.yml:18-21` at d4a06d4 — concurrency group `lean-lake-${{ github.workflow }}-${{ github.ref }}`; `cancel-in-progress: false`.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280` — head `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`; created 2026-12-23T21:06:59Z; updated 2026-12-24T08:28:57Z; conclusion `cancelled`.
- `gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280/jobs?per_page=100'` — "Discover proof projects" started 2026-12-24T02:38:30Z; "Build proof projects (group 1)" ran 2026-12-24T02:38:52Z to 08:28:57Z and was cancelled; groups 2-5 succeeded.
- `gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51434650475/jobs?per_page=100'` — previous run's "Build proof projects (group 1)" started 2026-12-23T20:48:19Z and completed 2026-12-24T02:38:26Z; the next run's plan started four seconds later at 02:38:30Z.

## Reproduction

```sh
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280 --jq '{head_sha,created_at,updated_at,conclusion}'
gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280/jobs?per_page=100' --jq '.jobs[] | [.name,.started_at,.completed_at,.conclusion] | @tsv'
gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51434650475/jobs?per_page=100' --jq '.jobs[] | select(.name=="Build proof projects (group 1)") | [.started_at,.completed_at,.conclusion] | @tsv'
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '18,21p' .github/workflows/lean.yml
```

## Expected vs actual

| | |
|---|---|
| **Expected** | A new push starts planning and fast verification promptly; heavy certificate jobs do not block unrelated verification/badge updates. |
| **Actual** | Every main run queues behind an active heavy job (observed 5h31m delay from creation to plan start); close-together pushes can be left pending/cancelled in favour of a later run. |

## Proposed fix

Separate the heavy ExactGapFamilyTwo/heavy-certificate workflow or concurrency group from the fast path; use `cancel-in-progress: true` for superseded commits if safe, or a matrix job per module with independent queues; document the concurrency policy.

## Acceptance criteria

- [ ] A push to main starts its plan job immediately even if a heavy certificate job is running.
- [ ] Fast groups and badge status are not blocked by the heavy job.
- [ ] Superseded runs are handled intentionally and logged.

## Notes / uncertainty

Observed queue delay is 5h31m from creation to plan start, followed by a 350-minute group 1 timeout at fa9259a. The workflow concurrency block is unchanged at d4a06d4 (lines 18-21). Related to long-running certificate verification and published-head status.
