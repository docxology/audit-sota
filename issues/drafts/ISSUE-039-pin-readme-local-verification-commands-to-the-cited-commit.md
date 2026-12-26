---
id: ISSUE-039
title: "Pin README local-verification commands to the cited commit"
severity: minor
priority: P3
category: docs
labels: ["documentation", "reproducibility"]
confidence: high
submit_ready: true
affected: ["README.md:464-469", "https://sotaresearch.org/about.html#commands"]
source_finding_ids: []
source_candidate_ids: ["FRESH-OPS-GOV-16"]
---

## Summary

The README verification recipe clones the repository and builds the default branch without checking out the commit being cited; the About page recipe correctly includes 'git checkout --detach <sha>' (fa9259a13ae1a2f902e2bbe50e4909ff180f4154). A reader following the README later may build a different revision than the one they cite.

## Impact

Reproducibility: a reader who follows README.md to verify a cited result may build a newer revision whose statements or proofs differ from the cited commit.

## Evidence

- `README.md:464-469` — git clone ...; cd continuable-intelligence-mathematical-results/problems/token-sliding-distances/lean; lake exe cache get; lake build - no checkout step.
- `https://sotaresearch.org/about.html` (`#commands` block) — Recipe includes `git checkout --detach fa9259a13ae1a2f902e2bbe50e4909ff180f4154` before `lake build`.
- `README.md:475` — Instructs users to cite the Git commit they checked.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba README.md | sed -n '458,475p'
curl -sL https://sotaresearch.org/about.html | sed -n '55,65p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | README verification commands check out a specific pinned commit (or tag) and say to substitute the commit of the catalogue revision being checked. |
| **Actual** | README builds whatever HEAD is at clone time; only the site recipe pins the commit. |

## Proposed fix

Add `git checkout --detach <commit>` using the current catalogue commit to the README block, or refer to the site recipe; note that a release tag can be used once tags exist.

## Acceptance criteria

- [ ] README verification commands check out a specific pinned commit or tag.
- [ ] README and About page recipes agree.

## Notes / uncertainty

Minor reproducibility issue. Related to the separate request for release tags, which would provide a stable alternative to raw SHA pins.
