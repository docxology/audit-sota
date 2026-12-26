---
id: RNT-008
title: "Point the README Lean 4 CI badge and docs checker at the canonical continuable-intelligence/RNT-LIGHT repository"
severity: minor
priority: P3
category: metadata
labels: ["metadata", "documentation", "ci"]
confidence: high
submit_ready: true
affected: ["README.md:3", "scripts/check_docs.py:213-214,2320", "https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-02"]
---

## Summary

README line 3 links the Lean 4 CI badge to github.com/alvovich/RNT-LIGHT, the previous owner alias, while the repository is published as continuable-intelligence/RNT-LIGHT in GitHub metadata and clone origin. scripts/check_docs.py:213-214 hardcodes the same old owner as BADGE_TARGET/BADGE_IMAGE and line 2320 requires that URL in README, so the docs gate enforces the non-canonical path.

## Impact

Readers are sent through an owner redirect that can break if the legacy user alias is reclaimed; fixing README alone would fail the documentation gate because the checker pins the old URL.

## Evidence

- `README.md:3` — [![Lean 4 CI](https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml/badge.svg)](https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml)
- `scripts/check_docs.py:213-214,2320` — BADGE_TARGET = "https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml"; BADGE_IMAGE = f"{BADGE_TARGET}/badge.svg"; require(BADGE_IMAGE in readme and BADGE_TARGET in readme, ...)
- `https://api.github.com/repos/continuable-intelligence/RNT-LIGHT` — "full_name": "continuable-intelligence/RNT-LIGHT"; clone origin is https://github.com/continuable-intelligence/RNT-LIGHT.git.
- `curl -I old badge URL` — HTTP 200 after redirect to https://github.com/continuable-intelligence/RNT-LIGHT/actions/workflows/lean.yml/badge.svg (currently works via redirect).

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
sed -n '3p' README.md
sed -n '213,214p;2320p' scripts/check_docs.py
git remote -v
gh api repos/continuable-intelligence/RNT-LIGHT --jq .full_name

## Expected vs actual

| | |
|---|---|
| **Expected** | README badge image and link and the docs checker use https://github.com/continuable-intelligence/RNT-LIGHT/actions/workflows/lean.yml. |
| **Actual** | Both README and scripts/check_docs.py use the old alvovich owner alias. |

## Proposed fix

Update README.md:3 and scripts/check_docs.py:213-214 BADGE_TARGET to the continuable-intelligence/RNT-LIGHT URL; optionally add a check that owner URLs use the canonical owner.

## Acceptance criteria

- [ ] README.md:3 and scripts/check_docs.py use github.com/continuable-intelligence/RNT-LIGHT for the badge and target.
- [ ] No tracked file references the old alvovich/RNT-LIGHT repository path.
- [ ] `python3 scripts/check_docs.py --skip-external` still passes.
