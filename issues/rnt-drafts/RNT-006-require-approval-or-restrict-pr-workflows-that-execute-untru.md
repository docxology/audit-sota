---
id: RNT-006
title: "Require approval or restrict PR workflows that execute untrusted Lean, Lake and Python code"
severity: medium
priority: P2
category: security
labels: ["security", "ci", "pull-request", "workflow"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:3-7,14-15,17-22,29-33,57-58", "scripts/reproduce.py:34-56"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-07"]
---

## Summary

The workflow runs on pull_request and executes the PR's checked-out code: it installs dependencies, then runs `.venv/bin/python scripts/reproduce.py --require-clean`, which runs Lean/Lake builds, tests, linters, static analysis, and reference tests on a hosted ubuntu-latest runner. Permissions are read-only and checkout disables persisted credentials, so secret exposure is limited, but a fork PR can execute arbitrary code (including Lean elaborator/Lake/Python/C++ test code) on GitHub-hosted compute without an approval environment or author-association guard in the workflow.

## Impact

Fork or same-repo PRs can execute arbitrary code and consume hosted-runner compute on the release workflow; read token limits data exposure but does not bound compute abuse or same-repo workflow edits.

## Evidence

- `.github/workflows/lean.yml:3-7` — on: push branches [main]; pull_request branches [main].
- `.github/workflows/lean.yml:14-15,20-22` — permissions: contents: read; checkout uses persist-credentials: false (mitigations).
- `.github/workflows/lean.yml:29-33,57-58` — pip install -r requirements-lint.txt; bootstrap_lint_tools.py; run `.venv/bin/python scripts/reproduce.py --require-clean`.
- `scripts/reproduce.py:34-56` — GATES run lake check-test, lake check-lint, lake build, lake build check_all, lake test, lake lint, check_static_analysis.py, and unittest discover -s tests/reference.

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
nl -ba .github/workflows/lean.yml | sed -n '1,58p'
sed -n '34,56p' scripts/reproduce.py

## Expected vs actual

| | |
|---|---|
| **Expected** | Untrusted PR code does not execute automatically with repository CI compute; require maintainer approval for code-executing jobs (environment/workflow approval or author-association guard), or restrict PR triggers to safe read-only checks; document the policy. |
| **Actual** | pull_request runs the complete release gate on checked-out PR code with a read token and no approval gate in the workflow. |

## Proposed fix

Add a maintainer-approval environment or author-association guard for code-executing steps, set `permissions: {}` for untrusted PR jobs where possible, and document the fork-PR policy in SECURITY.md/CONTRIBUTING.md.

## Acceptance criteria

- [ ] First-time/fork PR workflows require approval before code-executing jobs run, or PR workflows are restricted to safe checks.
- [ ] PR code-executing jobs have minimal/no token permissions.
- [ ] Documented security policy covers PR workflow execution.
