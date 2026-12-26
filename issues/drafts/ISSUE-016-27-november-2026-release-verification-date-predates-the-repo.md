---
id: ISSUE-016
title: "27 November 2026 release/verification date predates the repository and its first workflow run"
severity: medium
priority: P2
category: release-history
labels: ["release-history", "provenance", "metadata"]
confidence: high
submit_ready: true
affected: ["README.md:11", "sources/site/about.html:43", "sources/site/assets/results.js releases array (2026-11-27) and :46 record date", "data/records.json: 45 records dated 2026-11-27", "sources/github/repo.json", "sources/github/workflow_runs.json", "commit dc2042a (initial commit 2026-12-02T22:01:36Z)", "commit 99d5fe0 (removed the initial verification sentence, 2026-12-04)", "workflow run 46982714685 (first run 2026-12-02T22:13:24Z)"]
source_finding_ids: ["SE-08", "XR-07", "GH-04"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-02", "FRESH-LEAN-CI-17"]
---

## Summary

The public publication log and 45 record dates say 27 November 2026, but all 45 record directories were first added in initial commit dc2042a, whose author and committer timestamp is 2026-12-02T22:01:36Z, and the repository was created 2026-12-02T22:11:43Z. The initial README at dc2042a also claimed 'The 27 November 2026 verification built all 45 projects and audited their declarations', while the first recorded workflow run is workflow_dispatch run 46982714685 at 2026-12-02T22:13:24Z and the initial workflow had no declaration or axiom audit step. That verification sentence was removed by commit 99d5fe0 (2026-12-05T01:06:13Z) and is absent from the current README at d4a06d4, leaving the 27 November publication-log row, the site release row and the record dates. No tag, release, commit or workflow run from 27 November exists in the repository history or API.

## Impact

Readers and citers cannot reproduce or verify the claimed first release and verification provenance; the first public date is five days earlier than the repository's creation and first recorded workflow run. The initial README's declaration-audit claim has no corresponding workflow artifact, and the current README no longer repeats it.

## Evidence

- `README.md:11` at d4a06d4 — Publication log row: `| 27 November 2026 | 45 | 45 |`.
- `git log -1 --format='%H author=%aI committer=%cI' dc2042a72892bfa7567084dca72cba2077774a04` — Initial commit, author and committer 2026-12-02T22:01:36Z; it is the root commit.
- `git ls-tree -d --name-only dc2042a72892bfa7567084dca72cba2077774a04:problems | wc -l` — 45 record directories added in the initial commit.
- GitHub repository API (`gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results`) — `created_at` 2026-12-02T22:11:43Z.
- GitHub Actions API (`gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/46982714685`) — First recorded run, `workflow_dispatch`, created 2026-12-02T22:13:24Z on head dc2042a. Repository has 0 tags and 0 releases, and no commit dated 2026-11-27.
- `git show dc2042a72892bfa7567084dca72cba2077774a04:README.md` lines 129-133 — 'The Lean checked workflow builds every standalone project with its pinned dependencies. The 27 November 2026 verification built all 45 projects and audited their declarations. It found only propext, Classical.choice and Quot.sound across the collection.'
- `git show dc2042a72892bfa7567084dca72cba2077774a04:.github/workflows/lean.yml | grep -ciE 'axiom|#print|sorry|native_decide'` — 0; the initial workflow builds projects via lake build and contains no declaration/axiom audit step.
- `git show 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee:README.md | grep -n '27 November\|declarations audited'` — the 27 November sentence is gone; the publication-log row and a generalized 'Every project was built and its declarations audited before publication' remain at that revision. At d4a06d4, `README.md:460` contains no audit sentence.
- Live site: https://sotaresearch.org/about.html lists `27 Nov 2026 +45`; https://sotaresearch.org/assets/results.js (generated from commit fa9259a) has 45 records with `"date": "2026-11-27"` plus the release entry; https://sotaresearch.org/research/token-sliding-distances/ has JSON-LD `"datePublished":"2026-11-27"`.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git log -1 --format='%H author=%aI committer=%cI' dc2042a72892bfa7567084dca72cba2077774a04
git ls-tree -d --name-only dc2042a72892bfa7567084dca72cba2077774a04:problems | wc -l
git show dc2042a72892bfa7567084dca72cba2077774a04:README.md | nl -ba | sed -n '129,133p'
git show dc2042a72892bfa7567084dca72cba2077774a04:.github/workflows/lean.yml | grep -ciE 'axiom|#print|sorry|native_decide'
git show 99d5fe0f8f9ecbcbea3342c853abe22b1d46f9ee:README.md | grep -n '27 November\|declarations audited'
git show d4a06d49ec8641a3e308f8447216cdc5d2685bb2:README.md | sed -n '11p;460p'
git log --all --since=2026-11-27T00:00:00Z --until=2026-11-28T00:00:00Z --oneline
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results --jq '{created_at, pushed_at}'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/46982714685 --jq '{id,event,created_at,head_sha}'
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/tags --jq length
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results/releases --jq length
curl -sS https://sotaresearch.org/about.html | grep -n '2026-11-27'
curl -sS https://sotaresearch.org/assets/results.js | grep -o '"date": "2026-11-27"' | wc -l
curl -sS https://sotaresearch.org/research/token-sliding-distances/ | grep -o 'datePublished":"[^"]*'

## Expected vs actual

| | |
|---|---|
| **Expected** | Publication and verification dates map to a recorded commit, tag, release or workflow run/artifact, or the README/site explain that 27 November is an external pre-publication date and provide its provenance. |
| **Actual** | The 27 November date has no supporting tag, release, commit or workflow run; the repository, initial commit and first workflow run are all dated 2 December 2026; the initial workflow contains no declaration audit step; the initial README's verification sentence was later removed. |

## Proposed fix

Either correct the first release/record dates (and site/README rows) to 2 December 2026, or add a footnote defining 27 November 2026 as an external pre-release verification date with environment, commands and artifacts, and align README, live site and record dates. For the removed initial README declaration-audit sentence, add an errata/changelog qualification if historical copies are treated as public claims, and ensure no current document repeats it.

## Acceptance criteria

- [ ] README, live site and record dates are consistent with documented provenance.
- [ ] The 27 November 2026 publication/verification date either maps to a reproducible artifact/run or is explicitly labeled as an external pre-repository event with details.
- [ ] No current public verification claim lacks a reproducible receipt; any historical claim is qualified in an errata/history note.

## Notes / uncertainty

A pre-repository local verification on 27 November is plausible; the issue is missing provenance, not an allegation of falsity. The 45 affected records are identifiable by the 2026-11-27 date in the live catalogue data and by the 45 record directories present in initial commit dc2042a. The specific '27 November 2026 verification' sentence is absent from the current README, so the proposed fix should address the remaining publication/record dates and the historical claim separately.
