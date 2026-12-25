---
id: ISSUE-003
title: "Add a LICENSE and state reuse terms for the Lean code, papers, and catalogue data"
severity: major
priority: P1
category: governance
labels: ["documentation", "legal", "governance"]
confidence: high
submit_ready: true
affected: ["repository root at fa9259a (no LICENSE/COPYING/NOTICE)", "README.md (no license statement)", "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results (license=null)", "https://sotaresearch.org/ (no terms/license page; /terms, /terms.html, /license, /LICENSE return 404)", "202 research records, 202 PDFs, 4,232 Lean files, and catalogue data"]
source_finding_ids: ["GH-10", "SE-07", "CR-06", "CI-07", "OS-06"]
source_candidate_ids: ["FRESH-OPS-GOV-01"]
---

## Summary

The repository publishes 202 research notes, guides, Lean projects and README prose without a license file or any stated reuse terms; GitHub reports license=null. A reader cannot tell what uses are permitted for the Lean code, PDFs, or catalogue data. The live site has no terms or license page either.

## Impact

Every reader, citer, redistributor and downstream tool user faces uncertain reuse rights across 4,232 Lean files, 202 PDFs and the catalogue data; GitHub cannot display a license. For a research collection inviting reuse and citation, omission of any license is a legal/trust gap.

## Evidence

- `git ls-tree -r --name-only fa9259a | grep -v '^problems/'` in a clone of the repository — Only .github/workflows/lean.yml, .gitignore, README.md; no LICENSE, COPYING or NOTICE file.
- GitHub repository API metadata (https://api.github.com/repos/continuable-intelligence/continuable-intelligence-mathematical-results) — "license": null; created_at 2026-12-02T22:11:43Z; checked 2026-12-25.
- `README.md (target repo at fa9259a)` — grep -in 'license' README.md returns no matches; root README has no license/copyright section.
- `live probe: https://sotaresearch.org/terms, /terms.html, /license, /LICENSE` — All return HTTP 404.
- `https://sotaresearch.org/` footers (index, about, catalogue, contact, invitation) — No terms or license link; site footers contain only wordmark/back-to-top controls.
- Repository tree at `fa9259a` — 202 problem directories, 202 paper PDFs, 4,232 `.lean` files; no corpus-wide license or terms.

## Reproduction

In a clone of the target repository at fa9259a, run `git ls-tree -r --name-only HEAD | grep -v '^problems/'` and `grep -rin license README.md`; check GitHub's license field (license=null); request `curl -sI https://sotaresearch.org/terms` (also /terms.html, /license, /LICENSE).

## Expected vs actual

| | |
|---|---|
| **Expected** | A root LICENSE (or dual-licensing statement) covers Lean source, prose, PDFs and catalogue data, is linked from README and the site footer, and states exclusions for third-party quoted material; site terms describe reuse of the catalogue and papers. |
| **Actual** | No license file, GitHub license=null, no terms or license page; reuse rights are unstated. |

## Proposed fix

Choose and add a LICENSE at the repository root (e.g. Apache-2.0 or MIT for Lean code and CC BY 4.0 for prose/PDFs, or a single permissive license for all), add a License section to README stating scope and third-party exclusions, and link the license from the site footer. Coordinate any site terms page with the separate privacy/controller-terms issue.

## Acceptance criteria

- [ ] A LICENSE file exists at the repository root and GitHub's license detector recognizes it.
- [ ] README states the license, what it covers, and how third-party quoted material is treated.
- [ ] Every static site page links to a license or terms page describing reuse of the catalogue and papers.

## Notes / uncertainty

Repo+site issue. License choice is the maintainer's; the defect is the absence of any stated terms. Overlaps the site privacy/terms issue: this issue covers licensing/reuse, the other covers privacy/controller terms. robots.txt is a named-crawler opt-out, not a license; wording stays qualified.
