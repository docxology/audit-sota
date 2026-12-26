---
id: ISSUE-014
title: "Enable branch protection and signed commits for main"
severity: medium
priority: P2
category: governance
labels: ["governance", "security"]
confidence: high
submit_ready: true
affected: ["main branch at d4a06d4 (protected=false; no rulesets)", "16 commits through d4a06d4 (15 after dc2042a; all unsigned)", "GitHub branch protection, rulesets, contributors, pull requests, tags and releases APIs"]
source_finding_ids: ["IE-PAR-02", "SE-11", "GH-09"]
source_candidate_ids: ["FRESH-OPS-GOV-13"]
---

## Summary

main is unprotected (`protected: false`, no repository rulesets) and all 16 commits from dc2042a through d4a06d4 are unsigned direct pushes from a single contributor account. No tags or releases are used, and no pull requests have been merged (one external pull request, #36, was open and unmerged at the time of writing). History can be force-pushed or rewritten and provenance rests on one unsigned identity.

## Impact

A force-push, deletion or account compromise could rewrite the public record; citers who rely on commit pins have no protected/signed history or release tags as an integrity anchor. The single unsigned identity also weakens the provenance chain.

## Evidence

- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/branches/main --jq '{protected,sha:.commit.sha}'` — `protected: false`, tip `d4a06d49ec8641a3e308f8447216cdc5d2685bb2`.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/rulesets` — `[]`; the branch-protection endpoint returns HTTP 404 (no protection rule).
- `git log --format='%h %an %G?'` at d4a06d4 — 16 commits from dc2042a to d4a06d4; all report `N` (unsigned); author and committer name is `SOTA PROJECT`.
- `gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/commits?per_page=30' --jq '.[] | [.sha[0:7], .commit.verification.verified, .commit.verification.reason] | @tsv'` — all 16 commits show `false` and `unsigned`.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/contributors --jq '.[] | [.login,.contributions] | @tsv'` — one contributor: `continuable-intelligence` (16 contributions).
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/tags --jq length` and `releases --jq length` — both 0; `pulls?state=closed` — 0 merged/closed pull requests (one open external PR #36 at the time of writing).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
git log --format='%h %an %G?'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/branches/main --jq '{protected,sha:.commit.sha}'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/rulesets
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/tags --jq length
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/releases --jq length
gh api 'repos/continuable-intelligence/continuable-intelligence-mathematical-results/pulls?state=closed' --jq length
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/contributors --jq '.[] | [.login,.contributions] | @tsv'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | A branch protection rule or ruleset on main prevents force-push/deletion and requires signed commits; a documented release/tag policy; for a solo maintainer a ruleset plus signing key is sufficient. |
| **Actual** | main unprotected with no rulesets, all 16 commits unsigned, direct pushes from one contributor, no tags or releases, and no merged pull requests. |

## Proposed fix

Enable a GitHub ruleset on main (block force-push/deletion, require linear history and signed commits), configure commit signing for the maintainer, and document the release/tag process in GOVERNANCE/CONTRIBUTING. Merely requiring a second reviewer is not realistic for a solo project.

## Acceptance criteria

- [ ] main is protected with force-push/deletion disabled and signed commits required.
- [ ] New commits show Verified on GitHub.
- [ ] The governance/release/tag process is documented.

## Notes / uncertainty

Repo issue. Verified against the live GitHub API and a clone at d4a06d4 on 2026-12-26: main is unprotected and has no rulesets; 16 commits are unsigned (`SOTA PROJECT`); there is one contributor account, 0 tags, 0 releases, and 0 merged pull requests (one open external PR #36 at the time of writing). The branch-protection API returns 404. A solo maintainer can satisfy this with a ruleset and commit signing; requiring a second reviewer is not realistic.
