---
id: ISSUE-018
title: "Add SECURITY.md, issue templates, and contributing guidance"
severity: medium
priority: P2
category: security
labels: ["security", "governance", "documentation"]
confidence: high
submit_ready: true
affected: [".github/ (only workflows/lean.yml; no SECURITY.md, ISSUE_TEMPLATE, CONTRIBUTING.md or CODE_OF_CONDUCT.md)", "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues (issues enabled, 0 issues, no templates)", "README.md:479", "https://sotaresearch.org/invitation.html:39"]
source_finding_ids: ["CR-15", "IE-PAR-05"]
source_candidate_ids: ["FRESH-OPS-GOV-08"]
---

## Summary

Issues are enabled and both README and the site invite readers to open issues, but the repository has no issue templates, SECURITY.md, CONTRIBUTING.md or CODE_OF_CONDUCT, so reports have no stated triage path or private security channel. The only .github content is workflows/lean.yml.

## Impact

Readers who find an error, correction or security issue are directed to an empty issues/new form with no template or policy; sensitive reports have no stated private channel. Maintainers lack standardized correction information and community-health files.

## Evidence

- `git ls-tree -r --name-only HEAD .github` — Only .github/workflows/lean.yml; no ISSUE_TEMPLATE, SECURITY.md, CONTRIBUTING.md or CODE_OF_CONDUCT.md.
- `sources/github/repo.json and issues.json` — "has_issues": true, "has_discussions": false, "open_issues_count": 0; issues.json = [].
- `README.md:479 and sources/site/invitation.html:39` — README: 'Open an issue in this repository to reach us.' Invitation: 'Discuss publicly on GitHub' links to https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/new.
- `live probe https://sotaresearch.org/.well-known/security.txt` — HTTP 404; no site disclosure file (tracked separately in ISSUE-045).

## Reproduction

In a clone at fa9259a run `git ls-tree -r --name-only HEAD .github` and list root tracked files; open the issues/new link from README.md:479 or invitation.html:39 and confirm no template/policy; check for SECURITY.md, CONTRIBUTING.md and CODE_OF_CONDUCT.md.

## Expected vs actual

| | |
|---|---|
| **Expected** | SECURITY.md with a private reporting path and scope, issue templates for corrections/bugs, and CONTRIBUTING guidance (optionally Code of Conduct); issue invitations lead to an actionable template. |
| **Actual** | No security policy, contribution guide, code of conduct or issue templates. |

## Proposed fix

Add `.github/SECURITY.md` naming a private reporting channel (GitHub Security Advisory or an explicit public-only policy) and scope; add `.github/ISSUE_TEMPLATE/correction.md` plus issue template config; add `CONTRIBUTING.md` and `CODE_OF_CONDUCT.md` describing correction and triage expectations. Coordinate the site security.txt with ISSUE-045.

## Acceptance criteria

- [ ] SECURITY.md exists and names a private reporting channel or an explicit public-only policy.
- [ ] At least one issue template supports correction reports and is used by issues/new.
- [ ] CONTRIBUTING.md documents how to report errors and contribute; correction expectations are stated.

## Notes / uncertainty

Repo issue. A private channel may be GitHub Security Advisories or a form; do not require an email address if none exists. Related but distinct from ISSUE-045 (site /.well-known/security.txt; choosing a monitored contact requires maintainer input and is not submit-ready). Confirmed by CR-15/IE-PAR-05; community profile health was 28% in red-team IE-PAR-05.
