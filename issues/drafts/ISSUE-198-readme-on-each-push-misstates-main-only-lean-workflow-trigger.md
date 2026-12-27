---
id: ISSUE-198
title: "README says the Lean checked workflow runs on each push although push runs are main-only"
severity: minor
priority: P3
category: docs
labels: ["documentation", "ci"]
confidence: high
submit_ready: true
affected:
  - "README.md:476"
  - ".github/workflows/lean.yml:3-7"
  - "commit 38b971e11fa04f4d496cd4f1a75a38e418550178"
source_finding_ids: ["W20-SCI-002"]
source_candidate_ids: []
---

## Summary

`README.md:476` says “On each push, the Lean checked workflow builds new and changed Lean projects with their pinned dependencies.” Since commit `38b971e`, the workflow's `on.push` trigger has `branches: [main]`; pushes to non-main branches do not trigger the workflow. The sentence also omits the `pull_request` trigger that is the normal verification path for PR changes.

## Impact

A reader is told that every push runs Lean verification, although pushes to non-main branches do not trigger the workflow. This can create a false expectation about automatic verification of branch work and omits that pull requests are the normal verification path for proposed changes.

## Evidence

- `README.md:476` — “On each push, the Lean checked workflow builds new and changed Lean projects with their pinned dependencies.”
- `.github/workflows/lean.yml:3-7` — `push` now has `branches: [main]`; `pull_request` and `workflow_dispatch` are separate triggers.
- Parent workflow at `a6b1f8c` had an unqualified `push` trigger; commit `38b971e` added the branches filter and the `Lean verification` job.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git show 38b971e:README.md | nl -ba | sed -n '474,477p'
git show 38b971e:.github/workflows/lean.yml | nl -ba | sed -n '3,7p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The verification instructions describe both trigger modes accurately: pushes to `main` and pull requests (plus manual dispatch if relevant). |
| **Actual** | README says every push runs the workflow, although non-main push events are filtered out. |

## Proposed fix

Update the sentence to: “On each push to `main` and on each pull request, the Lean checked workflow builds new and changed Lean projects with their pinned dependencies.” Optionally mention manual `workflow_dispatch` with `scope=all`.

## Acceptance criteria

- [ ] README trigger wording matches the workflow's `on:` block.
- [ ] Documentation remains accurate for both push-to-main and pull-request verification.
