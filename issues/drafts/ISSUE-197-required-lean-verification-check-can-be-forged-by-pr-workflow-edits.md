---
id: ISSUE-197
title: "Required Lean verification status check can be forged by editing the workflow in a pull request"
severity: major
priority: P1
category: security
labels: ["security", "ci", "workflow"]
confidence: high
submit_ready: true
affected:
  - ".github/workflows/lean.yml:3-7,235-238,358-381"
  - "Repository ruleset 30655988 (Protect main; required status check Lean verification)"
  - ".github/ (no CODEOWNERS file)"
  - "commit 38b971e11fa04f4d496cd4f1a75a38e418550178"
source_finding_ids: ["W20-SCI-001"]
source_candidate_ids: []
---

## Summary

The active repository ruleset requires the status-check context `Lean verification` on `main`, and the workflow supplies that context from a PR-editable file. A pull request can modify `.github/workflows/lean.yml` so that its `Lean verification` job reports success (for example by changing the plan script to emit `count=0` and an empty matrix, or by changing the verify job itself) without checking the PR's changed Lean proofs. The ruleset has no CODEOWNERS requirement for workflow paths and no required approving review (`required_approving_review_count: 0`, `require_code_owner_review: false`).

## Impact

The new required check is intended to be the merge gate for the proof collection. If the check name can be produced by a workflow changed in the PR, a collaborator or an approved contributor can make the required status green while the changed Lean proofs are not built. The claim is about the integrity of the required-check gate, not about a false mathematical statement.

## Evidence

- `.github/workflows/lean.yml:3-7` triggers on `pull_request` with no branch/path/author restriction; it is the repository's only workflow file.
- `.github/workflows/lean.yml:358-381` defines `verify` with `name: Lean verification`, `needs: [plan, build]`, and `if: ${{ always() }}`. It accepts `GROUPS_PLANNED == 0` with `BUILD == skipped`, or a positive count with `BUILD == success`.
- `.github/workflows/lean.yml:231-233` makes `plan` write the `matrix` and `count` outputs from the Python script embedded in the same PR-editable workflow; `count=0` causes the build job condition at line 238 to skip every proof build while the verify job reports success.
- The active ruleset `30655988` for `refs/heads/main` has `required_status_checks` requiring context `Lean verification` (`integration_id: 15368`, strict policy true), but `required_approving_review_count: 0`, `require_code_owner_review: false`, and no CODEOWNERS file exists under `.github/`.
- GitHub PR run evidence: PR #255's pull-request run `52176706496` at head `3338a82ef32d09d1e654533492c5744d5f622880` produced check run `Lean verification` with conclusion `success`; the parent workflow at `a6b1f8c` has no `verify` job (it contains only `plan` and `build`). Thus the required check context came from the workflow changed by the PR, not from a job independently defined on the base branch.
- Repository tree at `38b971e` contains only `.github/workflows/lean.yml` under `.github/`; there is no path-owner control on workflow edits.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git show 38b971e:.github/workflows/lean.yml | nl -ba | sed -n '3,7p;231,238p;358,381p'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/rulesets/30655988 \
  --jq '.rules[] | select(.type=="required_status_checks")'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/commits/3338a82ef32d09d1e654533492c5744d5f622880/check-runs \
  --jq '.check_runs[] | select(.name=="Lean verification") | [.name,.conclusion,.app.id] | @tsv'
git show a6b1f8c:.github/workflows/lean.yml | rg '^  verify:' || echo 'no verify job in parent workflow'
```

A minimal synthetic test is to open a PR that edits a Lean proof and changes the embedded `plan` script to write `count=0` with an empty matrix (or changes the `verify` step to succeed). The workflow will produce a green `Lean verification` check while no proof build runs. This does not require any repository secret.

## Expected vs actual

| | |
|---|---|
| **Expected** | The required `Lean verification` status must be produced by a trusted, base-branch-controlled verification path, or workflow edits must require independent CODEOWNERS/approval before merge; a PR cannot turn the required gate green while skipping changed Lean proofs. |
| **Actual** | `verify` and `plan` live in the PR-editable workflow, `verify` trusts `plan`'s `count=0`/`skipped` path, and the main ruleset requires that check without a code-owner/path-review control. |

## Proposed fix

1. Add `.github/CODEOWNERS` for `/.github/workflows/` (and the workflow file) and enable `require_code_owner_review` plus a non-zero required approving-review count with stale-review dismissal in the main ruleset.
2. Do not trust a required gate generated only by the PR's copy of the workflow: run a trusted default-branch workflow (for example `workflow_run`/`pull_request_target` with no untrusted PR code execution, or an external check) that validates the workflow diff and the build result, or make the required check a trusted app/external check bound to the base definition.
3. Add a negative regression fixture that opens a PR modifying a Lean file and the workflow, and verify that the required check cannot report success without an actual proof build.

## Acceptance criteria

- [ ] Workflow edits require code-owner review (and a non-zero trusted review) before merge to `main`.
- [ ] The required `Lean verification` context cannot be generated by a PR-modified job that skips proof verification.
- [ ] A negative test PR modifying Lean and workflow files is blocked by branch protection.
- [ ] Ordinary PRs that do not change the workflow still get the intended selective proof verification.

## Notes / uncertainty

This is a workflow-integrity gap, not a mathematical refutation; no repository secret is exposed. The ruleset currently has `require_extra_approval_for_unattributed_changes: true`, but that does not supply path-owner review or bind the required check to the base workflow, and same-repository/approved PR workflows can still run PR-controlled workflow content. The parent-workflow/PR-run evidence demonstrates that the required check name is generated by the PR-changed workflow.
