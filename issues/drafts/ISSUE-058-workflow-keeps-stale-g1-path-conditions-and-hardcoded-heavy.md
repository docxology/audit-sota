---
id: ISSUE-058
title: "Workflow keeps stale G1 path conditions and hardcoded heavy-project keys"
severity: minor
priority: P3
category: workflow
labels: ["ci", "workflow", "maintainability"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:239,252-260,302-310", "commit e18ec6c6a430dd85026b8e6f919210b4a71fa3b7 (deleted g1-absolute-stability-exact and g1-window-hierarchy-reaches-margin)", "problems/g1-stability-and-zames-falb/lean/G1Window (current consolidated key)"]
source_finding_ids: []
source_candidate_ids: ["FRESH-LEAN-CI-11"]
---

## Summary

The workflow hardcodes project paths in three separate places. The swap step still checks problems/g1-absolute-stability-exact/lean and problems/g1-window-hierarchy-reaches-margin/lean, which were removed at e18ec6c and never restored; largest_modules still has keys for the same two paths, which can never match the current key (G1Window). The timeout expression also matches only one exact path for ExactGapFamilyTwo. These dead entries obscure coverage and silently stop applying monitor/swap/timeout policy if a root is renamed or another heavy project is added.

## Impact

Swap and timeout protections are brittle and partly dead, creating risk that a current heavy module loses its memory/timeout policy after consolidation or rename. Maintainers must edit multiple scattered lists to add a heavy project, increasing the chance of omission.

## Evidence

- `.github/workflows/lean.yml:252-260` — Swap condition includes problems/g1-absolute-stability-exact/lean (line 259) and problems/g1-window-hierarchy-reaches-margin/lean (line 260).
- `.github/workflows/lean.yml:302-310` — largest_modules still has keys g1-absolute-stability-exact (line 308) and g1-window-hierarchy-reaches-margin (line 309); current consolidated project key is G1Window (line 306).
- `.github/workflows/lean.yml:239` — 355-minute timeout is selected by exact string match problems/exact-query-all-gaps/lean/ExactGapFamilyTwo.
- `git show --name-status e18ec6c | grep g1-` — g1-absolute-stability-exact and g1-window-hierarchy-reaches-margin files were deleted at e18ec6c; the current checkout has neither stale directory.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git sota-verify
cd sota-verify
git checkout --detach d4a06d4
test -e problems/g1-absolute-stability-exact/lean || echo absent
test -e problems/g1-window-hierarchy-reaches-margin/lean || echo absent
grep -n 'g1-absolute\|g1-window-hierarchy\|ExactGapFamilyTwo' .github/workflows/lean.yml
git show --name-status --oneline e18ec6c | grep -E '^D[[:space:]]+problems/g1-'

## Expected vs actual

| | |
|---|---|
| **Expected** | Heavy-project configuration is keyed by current paths in one place, validated against the plan inventory, and applies timeout/swap/serialization to the intended current roots. |
| **Actual** | Two dead paths and keys remain after consolidation; timeout and swap conditions require exact hardcoded strings and are not validated by the plan. |

## Proposed fix

Prune the deleted paths and keys; define one heavy-project policy map keyed by current paths (G1Window, ExactGapFamilyTwo, etc.) and have the plan validate every configured path, failing fast if missing.

## Acceptance criteria

- [ ] No stale/deleted project path remains in the workflow.
- [ ] The plan fails if a heavy-policy path is absent, and timeout/swap/serialization apply to current heavy roots.
- [ ] Adding a heavy project requires one map update, not scattered conditions.

## Notes / uncertainty

The duplicate-looking ExactUnbalanceEight entries (exact-query-unbalance-eight and ExactUnbalanceEight) are both needed because key is parent-name for single-root projects and directory-name for multi-root projects; they are not stale. Related CI and timeout-policy issues are tracked separately.
