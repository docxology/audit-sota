---
id: ISSUE-021
title: "pull_request runs untrusted Lean/lake code and PR workflow edits on hosted runners"
severity: medium
priority: P2
category: security
labels: ["security", "ci", "pull-request"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:3-6,14-16,39-40,221-225,252-335"]
source_finding_ids: ["LV-11", "GH-12"]
source_candidate_ids: ["FRESH-LEAN-CI-13"]
---

## Summary

The workflow triggers on pull_request and the build job executes each selected project's lakefile and Lean code (and the plan job invokes gh/checkout) on GitHub-hosted runners. There are no secrets and permissions are read-only, so token exposure is limited, but an untrusted PR can consume up to five parallel 300/350-minute jobs, and a same-repository PR can edit the workflow file itself; the repository has no path/actor/environment restriction beyond GitHub's first-time fork approval.

## Impact

External or same-repository contributors can trigger expensive multi-hour hosted builds and execute arbitrary Lean/lake code in the workflow environment, with read-only token access to public repository data. This is a compute-abuse and workflow-trust hardening gap rather than an observed compromise.

## Evidence

- `.github/workflows/lean.yml:3-6` — on: push, pull_request, workflow_dispatch with no branches, paths or author restriction.
- `.github/workflows/lean.yml:14-16` — permissions: contents: read; actions: read.
- `.github/workflows/lean.yml:39-40,252-335` — GH_TOKEN is exposed to the plan shell; the build job runs lake build after lean-action on the PR checkout.
- `.github/workflows/lean.yml:221-225` — fail-fast false, max-parallel 5, 300/350-minute timeout per job, so a PR can consume roughly 25-29 runner-hours per run.

## Reproduction

cd /Volumes/GitVault/Local/tmp/sota-live && sed -n '3,6p;14,16p;39,40p;221,225p;252,260p' .github/workflows/lean.yml

## Expected vs actual

| | |
|---|---|
| **Expected** | PR code execution is restricted to approved actors/paths or isolated with minimal token exposure and bounded compute; pull_request workflow edits cannot bypass review. |
| **Actual** | Any PR can trigger full multi-hour hosted builds; same-repo PRs can modify the workflow; token is read-only but present in the plan job. |

## Proposed fix

Require approval or trusted-actor/path filtering for pull_request builds; avoid exposing GH_TOKEN where not needed (or use a separate read-only plan path); consider a separate workflow for fork PRs and document the token/compute policy. Keep push/workflow_dispatch verification unaffected.

## Acceptance criteria

- [ ] Untrusted PRs cannot start unbounded build jobs without approval or a documented policy.
- [ ] The workflow documents the token/compute trust boundary and limits.
- [ ] Push verification of main remains gated.

## Notes / uncertainty

Single-account public repository with no configured secrets, so impact is primarily compute abuse and read-only public data access. GitHub's default approval policy for first-time fork contributors is not a repository-level control. Hardening issue, not an observed compromise.
