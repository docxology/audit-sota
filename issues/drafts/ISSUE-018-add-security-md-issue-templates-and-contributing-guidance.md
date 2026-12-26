---
id: ISSUE-018
title: "Add SECURITY.md, issue templates, and contributing guidance"
severity: medium
priority: P2
category: security
labels: ["security", "governance", "documentation"]
confidence: high
submit_ready: true
affected: [".github/ (only workflows/lean.yml; no SECURITY.md, ISSUE_TEMPLATE, CONTRIBUTING.md or CODE_OF_CONDUCT.md)", "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues (issues enabled, no templates)", "README.md:479", "https://sotaresearch.org/invitation.html:39"]
source_finding_ids: ["CR-15", "IE-PAR-05"]
source_candidate_ids: ["FRESH-OPS-GOV-08"]
---

## Summary

Issues are enabled and both README and the site invite readers to open issues, but the repository has no issue templates, SECURITY.md, CONTRIBUTING.md or CODE_OF_CONDUCT, so reports have no stated triage path or private security channel. The only .github content is workflows/lean.yml.

## Impact

Readers who find an error, correction or security issue are directed to a blank issues/new form with no template or policy; sensitive reports have no stated private channel. Maintainers lack standardized correction information and community-health files.

## Evidence

- `git ls-tree -r --name-only HEAD .github` at d4a06d4 — only `.github/workflows/lean.yml`; no `ISSUE_TEMPLATE`, `SECURITY.md`, `CONTRIBUTING.md` or `CODE_OF_CONDUCT.md`.
- `git ls-tree --name-only HEAD` at d4a06d4 — repository root contains only `.gitignore`, `README.md`, `problems/` and `.github/`; no security, contribution or conduct file.
- `gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results --jq '{has_issues,has_discussions}'` — `has_issues: true`, `has_discussions: false`.
- `README.md:479` — "Open an issue in this repository to reach us."
- `https://sotaresearch.org/invitation.html:39` — "Discuss publicly on GitHub" links to `https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/new`.
- `curl -sSI https://sotaresearch.org/.well-known/security.txt | head -1` — HTTP/2 404; no site disclosure file either.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
git ls-tree -r --name-only HEAD .github
git ls-tree --name-only HEAD
gh api repos/continuable-intelligence/continuable-intelligence-mathematical-results --jq '{has_issues,has_discussions}'
curl -sSI https://sotaresearch.org/.well-known/security.txt | head -1
```

## Expected vs actual

| | |
|---|---|
| **Expected** | SECURITY.md with a private reporting path and scope, issue templates for corrections/bugs, and CONTRIBUTING guidance (optionally Code of Conduct); issue invitations lead to an actionable template. |
| **Actual** | No security policy, contribution guide, code of conduct or issue templates; issues/new opens a blank form. |

## Proposed fix

Add `.github/SECURITY.md` naming a private reporting channel (GitHub Security Advisory or an explicit public-only policy) and scope; add `.github/ISSUE_TEMPLATE/correction.md` plus issue template config; add `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` describing correction and triage expectations. Coordinate the site-level security.txt gap described separately.

## Acceptance criteria

- [ ] SECURITY.md exists and names a private reporting channel or an explicit public-only policy.
- [ ] At least one issue template supports correction reports and is used by issues/new.
- [ ] CONTRIBUTING.md documents how to report errors and contribute; correction expectations are stated.

## Notes / uncertainty

Repo issue. Verified live and at d4a06d4 on 2026-12-26: only `.github/workflows/lean.yml` exists; SECURITY.md, CONTRIBUTING.md, CODE_OF_CONDUCT.md and ISSUE_TEMPLATE are absent; issues are enabled and active. A private channel may be GitHub Security Advisories or a form; do not require an email address if none exists. Choosing a monitored contact requires maintainer input.
