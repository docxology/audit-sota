---
id: ISSUE-007
title: "Release-log updates are not gated on green Lean verification and main has no required status check"
severity: major
priority: P2
category: release-history
labels: ["release-history", "governance", "ci", "verification"]
confidence: high
submit_ready: true
affected: ["README.md:7-14", ".github/workflows/lean.yml:3-6", "sources/github/branches.json", "commit 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee (4 December 2026, run 47459124592 cancelled)", "commit 13e636e (11 December 2026, run 48856044837 cancelled; later 44bdfc0 failure, 7ee92fc success)", "commit b520eda (21 December 2026 release later withdrawn; run 50908627515 cancelled)", "commit 00d8007 (23 December 2026, run 51430986641 failure)", "commit fa9259a (23 December 2026, run 51438228280 cancelled)", "commit dc2042a (initial commit with skip-checks: true; only workflow_dispatch run 46982714685)"]
source_finding_ids: ["GH-01", "GH-11"]
source_candidate_ids: ["FRESH-LEAN-CI-03"]
---

## Summary

Every publication-log update landed directly on an unprotected main branch with no required status check or release/publish gate. Three of the four current public release rows (4 December, 11 December, 23 December) correspond to commits whose workflow runs were cancelled or failed, and the initial 2 December commit carries a 'skip-checks: true' trailer with no push run, only a workflow_dispatch run minutes after repository creation. The workflow has only plan and build jobs and no step that refuses to update the publication log without a green run on the same tree.

## Impact

Readers and citers cannot rely on the publication log to point to a verified tree, and the repository can publish or withdraw release-history rows before CI concludes. The unprotected main branch also allows any accidental or unreviewed change to the public log without a failing check blocking merge.

## Evidence

- GitHub branch metadata for main (https://api.github.com/repos/continuable-intelligence/continuable-intelligence-mathematical-results/branches/main) — protected=false; no required status checks recorded.
- `README.md:11-14` — Publication log rows: 27 November 2026 | 45; 4 December 2026 | 50; 11 December 2026 | 89; 23 December 2026 | 18 (202 total).
- `.github/workflows/lean.yml:3-6` — Triggers are push, pull_request and workflow_dispatch; jobs are only plan and build, with no release/publish gating job.
- GitHub Actions run history for `lean.yml` — 99d5fe0 run 47459124592 cancelled; 13e636e run 48856044837 cancelled (44bdfc0 later failure, 7ee92fc success); 00d8007 run 51430986641 failure; fa9259a run 51438228280 cancelled; b520eda run 50908627515 cancelled; dc2042a has only workflow_dispatch run 46982714685.
- `git show -s --format=%B dc2042a` in a clone — Commit body ends with 'skip-checks: true'; no push run exists for dc2042a. Its only run is workflow_dispatch 46982714685 about 12 minutes after the commit.
- `README.md:11 and repository history` — The 27 November 2026 row predates repository creation on 2 December 2026 and has no pre-repository public artifact.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results && git checkout fa9259a13ae1a2f902e2bbe50e4909ff180f4154
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/branches/main --jq '{name, protected}'
gh run list --repo continuable-intelligence/continuable-intelligence-mathematical-results --workflow lean.yml --limit 100 --json databaseId,headSha,conclusion,event
git show -s --format=%B dc2042a
sed -n '9,14p' README.md

## Expected vs actual

| | |
|---|---|
| **Expected** | A publication-log change is blocked unless the release commit has a green Lean run; main is protected with a required combined status check; release commits do not use skip-checks/skip-ci directives. |
| **Actual** | Direct pushes to unprotected main update the public log without a gate; three of four current release rows landed on commits whose runs were cancelled/failed; the initial release commit skipped push workflows; no publish job asserts a green run for the release tree. |

## Proposed fix

Enable branch protection on main requiring the Lean workflow or a combined verification status check (coordinate with the separate ops-site branch-protection issue). Use a release PR or tag workflow that requires a green run before changing the publication log, remove skip-checks directives from release commits, and note the provenance of the 27 November row.

## Acceptance criteria

- [ ] main reports protected=true with a required Lean/combined verification status check.
- [ ] New release log rows point to a same-tree successful workflow run (or a tag with its own required check).
- [ ] No release commit uses a skip-checks or skip-ci directive, and the 27 November row's provenance is disclosed or corrected.

## Notes / uncertainty

'skip-checks: true' is GitHub's commit-message workflow-skip directive, not a workflow implemented by this repository; the absent push run for dc2042a is consistent with it. Three of the four current rows are cancellation/failure cases; the 27 November row is a separate chronology issue (it predates repository creation on 2026-12-02). Related to the ExactGapFamilyTwo build-timeout and published-HEAD green-run issues, and to the separate ops-site branch-protection issue.
