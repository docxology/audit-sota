---
id: RNT-003
title: "Enable branch protection and a required Lean CI status check on main"
severity: medium
priority: P2
category: governance
labels: ["governance", "workflow", "ci"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:3-7,10-12", "https://api.github.com/repos/continuable-intelligence/RNT-LIGHT/branches/main/protection (404)", "https://api.github.com/repos/continuable-intelligence/RNT-LIGHT/branches (main protected=false)", "https://api.github.com/repos/continuable-intelligence/RNT-LIGHT/rulesets (empty)", "https://github.com/continuable-intelligence/RNT-LIGHT/actions (runs 15 cancelled, 16 failure, 17/18 success)"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-05"]
---

## Summary

RNT-LIGHT has an unprotected main branch (branch-protection API returns 404; branches[].protected=false; rulesets list empty) and no required status check enforcing the Green release gate workflow that runs on pushes and PRs. Recent history includes cancelled/failed runs (run 15 cancelled, run 16 failure) and direct pushes to main; nothing prevents force-pushes, deletion, or merging without a green gate.

## Impact

A release commit can reach main without a passing release gate, and main history can be rewritten or deleted without repository-level protection, undermining the verification claims tied to HEAD.

## Evidence

- `GET /repos/continuable-intelligence/RNT-LIGHT/branches/main/protection` — {"message":"Not Found","status":"404"} (authenticated 2026-12-25).
- `GET /repos/continuable-intelligence/RNT-LIGHT/branches` — main at db2a296f6ef853bbe250fe3136a0d1a35d7607ba, protected=false.
- `GET /repos/continuable-intelligence/RNT-LIGHT/rulesets` — [].
- `live runs` — run 15 b224dac cancelled; run 16 e5b713b failure; runs 17 68d59a6 and 18 db2a296 success.
- `.github/workflows/lean.yml:3-7,10-12` — push/pull_request triggers; job name 'Green release gate' (workflow 'Lean 4 CI').

## Reproduction

gh api repos/continuable-intelligence/RNT-LIGHT/branches/main/protection
gh api repos/continuable-intelligence/RNT-LIGHT/branches --jq '.[] | [.name,.protected,.commit.sha] | @tsv'
gh api repos/continuable-intelligence/RNT-LIGHT/rulesets
gh run list -R continuable-intelligence/RNT-LIGHT --limit 5 --json runNumber,headSha,conclusion
git clone https://github.com/continuable-intelligence/RNT-LIGHT.git && cd RNT-LIGHT && nl -ba .github/workflows/lean.yml | sed -n '3,13p'

## Expected vs actual

| | |
|---|---|
| **Expected** | main is protected with the 'Green release gate' job as a required status check; force pushes and branch deletion are disallowed. |
| **Actual** | Branch-protection API returns 404, main protected=false, rulesets empty, and no required status check is configured. |

## Proposed fix

Configure branch protection or a repository ruleset for main requiring the 'Green release gate' job to succeed, disallow force pushes and deletion, and mention the required check in README/CONTRIBUTING.

## Acceptance criteria

- [ ] Branch protection or repository ruleset for main reports protected=true.
- [ ] The 'Green release gate' job is a required status check for main.
- [ ] Force pushes and branch deletion are disabled.
