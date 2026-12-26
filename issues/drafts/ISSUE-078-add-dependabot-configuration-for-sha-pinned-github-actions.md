---
id: ISSUE-078
title: "Add Dependabot configuration for SHA-pinned GitHub Actions"
severity: minor
priority: P2
category: workflow
labels: ["ci", "security", "workflow", "supply-chain"]
confidence: medium
submit_ready: true
affected: ["https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/blob/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/.github/workflows/lean.yml", "https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/tree/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/.github"]
source_finding_ids: []
source_candidate_ids: ["SCISEC-04"]
---

## Summary

The only workflow correctly pins its two third-party actions to full commit SHAs, but the repository has no .github/dependabot.yml or other automated update path. The pins (actions/checkout v4.2.2, leanprover/lean-action v1.5.0) can only be refreshed manually, and no automated PR/alert process exists to surface action advisories.

## Impact

Pinned GitHub Actions can become stale without automated security/update PRs; maintainers must monitor advisories manually.

## Evidence

- `https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/.github/workflows/lean.yml:31,245,270` — uses: actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683 # v4.2.2 (plan and build); uses: leanprover/lean-action@38fbc41a8c28c4cbaec22d7f7de508ec2e7c0dd9 # v1.5.0.
- `https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/tree/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/.github` — Only workflows/lean.yml exists; GET raw .github/dependabot.yml returns 404; no Renovate config.
- `GET https://api.github.com/repos/continuable-intelligence/continuable-intelligence-mathematical-results/automated-security-fixes and /vulnerability-alerts` — Both return 404 at 2026-12-26T00:20Z; this may mean disabled or that the authenticated viewer lacks admin permission, so feature status could not be confirmed.

## Reproduction

curl -sS https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/.github/workflows/lean.yml | grep -n 'uses:'
curl -sS -o /dev/null -w '%{http_code}\n' https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/.github/dependabot.yml

## Expected vs actual

| | |
|---|---|
| **Expected** | A .github/dependabot.yml with a github-actions ecosystem update entry (and any other ecosystems) opens reviewable PRs when pinned action SHAs have newer releases/security fixes; Dependabot alerts/security updates are enabled where repository permissions allow. |
| **Actual** | No Dependabot or Renovate configuration at d4a06d4; the two action pins depend on manual review. Dependabot alerts/security-updates status could not be read through the public API. |

## Proposed fix

Add .github/dependabot.yml:
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule: {interval: weekly}
    groups: {actions: {patterns: ['*']}}
Keep SHA pins with version comments; require review (coordinate with branch protection and signed commits); optionally enable Dependabot alerts/security updates in repository settings.

## Acceptance criteria

- [ ] .github/dependabot.yml exists on main and configures github-actions updates.
- [ ] Dependabot opens a reviewable PR when an action pin has an update; no auto-merge.
- [ ] Workflow pins remain full SHAs with version comments after updates.
