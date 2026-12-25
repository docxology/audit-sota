---
id: ISSUE-014
title: "Enable branch protection and signed commits for main"
severity: medium
priority: P2
category: governance
labels: ["governance", "security"]
confidence: high
submit_ready: true
affected: ["main branch at fa9259a (protected=false)", "15 commits through fa9259a (14 after dc2042a; all unsigned)", "sources/github/branches.json, commits.json, contributors.json", "sources/github/pulls.json (0 pull requests); tags.json/releases.json (0)"]
source_finding_ids: ["IE-PAR-02", "SE-11", "GH-09"]
source_candidate_ids: ["FRESH-OPS-GOV-13"]
---

## Summary

main is unprotected (branches.json protected=false) and all 15 commits from dc2042a to fa9259a are unsigned direct pushes from a single contributor account; no pull requests, tags or releases are used. History can be force-pushed or rewritten and provenance rests on one unsigned identity.

## Impact

A force-push, deletion or account compromise could rewrite the public record; citers who rely on commit pins have no protected/signed history or release tags as an integrity anchor. The single unsigned identity also weakens the provenance chain.

## Evidence

- `sources/github/branches.json` — Single branch main at fa9259a13ae1a2f902e2bbe50e4909ff180f4154 with "protected": false.
- `sources/github/commits.json` — 15 commits; all have commit.verification.verified=false and reason=unsigned; author/committer name 'SOTA PROJECT'.
- `git log --format='%h %G?' in /Volumes/GitVault/Local/tmp/sota-live` — All 15 commits report 'N' (unsigned).
- `sources/github/contributors.json` — One contributor: continuable-intelligence (id 741586), 15 contributions.
- `sources/github/pulls.json, tags.json, releases.json` — All empty arrays: 0 pull requests, 0 tags, 0 releases.

## Reproduction

In a clone at fa9259a run `git log --format='%h %G?'`; inspect GitHub branch protection/ruleset for main (snapshot protected=false) and commit verification flags; check contributors, tags and releases.

## Expected vs actual

| | |
|---|---|
| **Expected** | A branch protection rule or ruleset on main prevents force-push/deletion and requires signed commits; a documented release/tag policy; for a solo maintainer a ruleset plus signing key is sufficient. |
| **Actual** | main unprotected, all commits unsigned, direct pushes from one contributor, no tags or releases. |

## Proposed fix

Enable a GitHub ruleset on main (block force-push/deletion, require linear history and signed commits), configure commit signing for the maintainer, and document the release/tag process in GOVERNANCE/CONTRIBUTING. Merely requiring a second reviewer is not realistic for a solo project.

## Acceptance criteria

- [ ] main is protected with force-push/deletion disabled and signed commits required.
- [ ] New commits show Verified on GitHub.
- [ ] The governance/release/tag process is documented.

## Notes / uncertainty

Repo issue. Snapshot shows protected=false; an unauthenticated branch-protection API call returned 401, so rely on the stored snapshot. 'Single admin' is inferred from sole owner/contributor. Confirmed by IE-PAR-02/SE-11/GH-09; SE-11 corrected a PDF metadata year (45 notes are 2026, not 2025) unrelated to this issue but do not reuse the stale year.
