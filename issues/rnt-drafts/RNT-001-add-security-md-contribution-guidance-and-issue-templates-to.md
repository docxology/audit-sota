---
id: RNT-001
title: "Add SECURITY.md, contribution guidance and issue templates to RNT-LIGHT"
severity: medium
priority: P2
category: governance
labels: ["security", "governance", "documentation"]
confidence: high
submit_ready: true
affected: ["SECURITY.md (absent)", "CONTRIBUTING.md (absent)", "CODEOWNERS (absent)", ".github/ISSUE_TEMPLATE/ (absent)", "README.md:538-541", "https://github.com/continuable-intelligence/RNT-LIGHT/community"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-08"]
---

## Summary

Repository metadata has issues enabled, but the 97-file tree has no SECURITY.md, CONTRIBUTING.md, CODEOWNERS or .github/ISSUE_TEMPLATE files; README ends with a short contribution paragraph. Users have no documented private vulnerability-reporting channel or issue/PR expectations.

## Impact

Security reports have no private channel and contributors lack documented build/gate expectations, increasing the chance of incomplete reports or PRs that bypass the release gate.

## Evidence

- `97-file clone tree` — No SECURITY.md, CONTRIBUTING.md, CODEOWNERS or .github/ISSUE_TEMPLATE files.
- `GET /repos/continuable-intelligence/RNT-LIGHT/community/profile` — code_of_conduct, contributing, issue_template, pull_request_template all null; health_percentage 42.
- `GET /repos/continuable-intelligence/RNT-LIGHT` — has_issues: true; open_issues_count: 0.
- `README.md:538-541` — "Contributions are welcome when a proposed extension identifies its operator and observable, states its evidence class, proves the required bridge, and includes an independent falsification path. RNT-LIGHT is distributed under the Apache License 2.0."

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
ls -d SECURITY.md CONTRIBUTING.md CODEOWNERS .github/ISSUE_TEMPLATE 2>&1
tail -5 README.md
gh api repos/continuable-intelligence/RNT-LIGHT/community/profile --jq '{health_percentage, files}'

## Expected vs actual

| | |
|---|---|
| **Expected** | SECURITY.md with a private disclosure contact and scope, CONTRIBUTING.md with build/gate and PR expectations, and issue templates are present and linked from README. |
| **Actual** | These governance/security files are absent. |

## Proposed fix

Add SECURITY.md (reporting contact, supported versions/scope), CONTRIBUTING.md (reproduction gate `scripts/reproduce.py`, PR rules), issue templates and optional CODEOWNERS; link them from README.

## Acceptance criteria

- [ ] SECURITY.md exists with a reporting contact and scope.
- [ ] Issue/PR templates and CONTRIBUTING.md exist and reference `scripts/reproduce.py`.
- [ ] README links the policy and contribution files.
