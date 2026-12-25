---
id: ISSUE-055
title: "Add an automated link and citation integrity check"
severity: minor
priority: P3
category: workflow
labels: ["ci", "documentation", "verification"]
confidence: medium
submit_ready: true
affected: [".github/workflows/lean.yml (only workflow)", "README.md (202 internal problem links; 5 unique external URLs; 169-name author list)", "problems/*/README.md (306 arXiv/DOI link occurrences across 187 record READMEs)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-OPS-GOV-15"]
---

## Summary

The only CI workflow builds Lean; there is no automated check for broken internal links, author-index consistency, or dead/changed arXiv/DOI citations. Catalogue growth can silently break navigation or citations even though current README links resolve.

## Impact

Future catalogue updates can break internal navigation or leave stale/incorrect arXiv and DOI citations without a failing check; maintainers and readers must rely on manual review.

## Evidence

- `git ls-tree -r --name-only HEAD .github` — Only .github/workflows/lean.yml; no link or citation checker.
- `README.md at fa9259a` — 202 `](problems/...)` internal problem links (202 unique targets) all resolve in the clone; 5 unique external URLs; 169-name author list.
- `problems/*/README.md` — 306 arXiv/DOI URL occurrences across 187 record READMEs; no workflow validates them.
- `.github/workflows/lean.yml` — Workflow selects and builds Lean projects only; no Markdown link, author-index or citation-resolution step.

## Reproduction

List `.github` workflows and search for link/URL/arXiv/DOI checks; run a Markdown link checker over README.md and problems/*/README.md. At capture all 202 README catalogue links resolve; external citations were not rechecked by CI.

## Expected vs actual

| | |
|---|---|
| **Expected** | A scheduled/PR workflow checks internal links and resolves arXiv/DOI identifiers (with a known-unresolvable allowlist) and fails on new broken targets. |
| **Actual** | No link or citation check; integrity depends on manual review. |

## Proposed fix

Add a lightweight workflow (e.g. lychee for Markdown links, covering README.md and problems/*/README.md) plus a script resolving arXiv IDs/DOIs through public APIs with caching/rate limiting and an allowlist for known failures; run on push, PR and weekly schedule.

## Acceptance criteria

- [ ] A CI job or scheduled workflow checks links/citations and fails on new broken targets.
- [ ] Current links pass or have an explicit allowlist.

## Notes / uncertainty

Repo issue (minor drift prevention). Candidate cited '172 author entries'; the actual README author list has 169 names (canonical 169 names/368 assignments/132 records). Current README internal links all resolve (202/202). Source_finding_ids empty in candidate; relates to prior audit RM-01 citation-resolution check and broader CI issues.
