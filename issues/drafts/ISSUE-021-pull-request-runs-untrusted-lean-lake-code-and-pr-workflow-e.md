---
id: ISSUE-021
title: "pull_request runs untrusted Lean/lake code and PR workflow edits on hosted runners"
severity: medium
priority: P2
category: security
labels: ["security", "ci", "pull-request"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:3-6,14-16,39,72,239-243,279-355"]
source_finding_ids: ["LV-11", "GH-12"]
source_candidate_ids: ["FRESH-LEAN-CI-13"]
---

## Summary

The workflow triggers on `pull_request` and the build job executes each selected project's lakefile and Lean code (and the plan job invokes gh/checkout) on GitHub-hosted runners. No repository secrets are referenced and permissions are read-only, so token exposure is limited, but an untrusted PR can consume up to five parallel 300/355-minute jobs, and a same-repository PR can edit the workflow file itself; the repository has no path/actor/environment restriction beyond GitHub's default first-time fork approval (observed: external PR #36's run was held at `action_required`).

## Impact

External or same-repository contributors can trigger expensive multi-hour hosted builds and execute arbitrary Lean/lake code in the workflow environment, with read-only token access to public repository data. This is a compute-abuse and workflow-trust hardening gap rather than an observed compromise.

## Evidence

- `.github/workflows/lean.yml:3-6` — `on: push, pull_request, workflow_dispatch` with no branches, paths or author restriction.
- `.github/workflows/lean.yml:14-16` — `permissions: contents: read; actions: read`.
- `.github/workflows/lean.yml:39,72` — `GH_TOKEN: ${{ github.token }}` is exposed to both plan-job shells.
- `.github/workflows/lean.yml:239-243,279-355` — fail-fast false, max-parallel 5, timeout 355 minutes when the matrix contains `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo` and 300 otherwise; the build job runs `lake build` after lean-action on the PR checkout, so a PR can consume roughly 25-29.6 runner-hours per run.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/pulls/36 --jq '{number,user:.user.login,head_repo:.head.repo.full_name,state}'` — open external PR #36; its `pull_request` run 51873216487 concluded `action_required`, showing GitHub's default first-time contributor approval gate rather than a repository policy.
- The workflow references no repository secrets.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '3,6p;14,16p;39p;72p;234,243p;279,317p' .github/workflows/lean.yml
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/pulls/36 --jq '{number,user:.user.login,head_repo:.head.repo.full_name,state}'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51873216487 --jq '{event,status,conclusion}'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | PR code execution is restricted to approved actors/paths or isolated with minimal token exposure and bounded compute; pull_request workflow edits cannot bypass review. |
| **Actual** | Any PR can trigger full multi-hour hosted builds once approved; same-repository PRs can modify the workflow; the token is read-only but present in both plan-job shells. |

## Proposed fix

Require approval or trusted-actor/path filtering for `pull_request` builds; avoid exposing GH_TOKEN where not needed (or use a separate read-only plan path); consider a separate workflow for fork PRs and document the token/compute policy. Keep push/workflow_dispatch verification unaffected.

## Acceptance criteria

- [ ] Untrusted PRs cannot start unbounded build jobs without approval or a documented policy.
- [ ] The workflow documents the token/compute trust boundary and limits.
- [ ] Push verification of main remains gated.

## Notes / uncertainty

Single-account public repository; the workflow references no repository secrets and grants read-only permissions, so impact is primarily compute abuse and read-only public data access. GitHub's default approval for first-time fork contributors held external PR #36 at `action_required`; that default is not a repository-level control. Hardening issue, not an observed compromise.
