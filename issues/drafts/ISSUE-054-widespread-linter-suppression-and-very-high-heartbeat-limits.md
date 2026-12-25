---
id: ISSUE-054
title: "Widespread linter suppression and very high heartbeat limits weaken CI checks and hide build cost"
severity: minor
priority: P3
category: verification
labels: ["lean", "ci", "verification", "maintainability"]
confidence: high
submit_ready: true
affected: ["problems/borcea-one-variance-degree-four/lean/BorceaDegreeFour/CertL.lean:31 (and repeats)", "problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseH4.lean:487-488", "problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BasePackG5.lean", "problems/thrackle-pattern-laws-even-eight/lean/ConwayThrackle/RankParity.lean", "282 `linter.style.longLine false` occurrences across 74 Lean files", "444 `linter.* false` occurrences across 121 Lean files", "442 `set_option maxHeartbeats` occurrences across 134 Lean files"]
source_finding_ids: ["LV-07"]
source_candidate_ids: ["FRESH-LEAN-CI-07"]
---

## Summary

There are 282 occurrences of `set_option linter.style.longLine false` across 74 Lean files (not 282 files), and 444 linter-false occurrences across 121 files in total. maxHeartbeats is set in 442 places across 134 files, reaching 40,000,000 in BaseH4.lean:488; 10 files use at least 20,000,000. These settings do not make proofs unsound, but they disable blanket style checks and conceal the cost/timeout risk of the largest certificates; two lakefile.lean projects also omit weak linter options used by the 208 TOML lakefiles.

## Impact

Maintainers and verifiers cannot see which style checks are enforced or which modules are exceptionally expensive. The 40M heartbeat certificate is the same module that cannot finish in the hosted job, and blanket long-line suppression hides the warning pattern that previously failed CI.

## Evidence

- `grep -rn 'linter\.style\.longLine false' problems --include='*.lean' | wc -l; grep -rl ... | wc -l` — 282 occurrences across 74 Lean files.
- `grep -rnE 'linter\.[A-Za-z0-9_.]+ false' problems --include='*.lean' | wc -l; grep -rlE ... | wc -l` — 444 occurrences across 121 files; top counts include style.longLine 282, unusedDecidableInType 46, unusedFintypeInType 38, style.openClassical 31, unusedSectionVars 19.
- `grep -rn 'set_option maxHeartbeats' problems --include='*.lean' | wc -l; grep -rl ... | wc -l` — 442 occurrences across 134 files; 10 files at >= 20,000,000.
- `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseH4.lean:487-488` — set_option maxRecDepth 100000 in; set_option maxHeartbeats 40000000 in.
- `problems/borcea-one-variance-degree-four/lean/BorceaDegreeFour/CertL.lean:31` — set_option linter.style.longLine false in (repeated 14 times in this file).
- `problems/**/lakefile.toml vs problems/**/lakefile.lean` — 208 TOML lakefiles set weak.linter.mathlibStandardSet=true and weak.linter.style.header=false; the 2 lakefile.lean projects (unitary-evolution-dilations, isoholonomic-exact-minimum) omit them.

## Reproduction

cd /Volumes/GitVault/Local/tmp/sota-live && for p in 'linter\.style\.longLine false' 'linter\.[A-Za-z0-9_.]+ false' 'set_option maxHeartbeats'; do grep -rnE "$p" problems --include='*.lean' | wc -l; done && grep -rlE 'linter\.style\.longLine false' problems --include='*.lean' | wc -l && grep -rl 'weak.linter' problems --include='*.toml' | wc -l

## Expected vs actual

| | |
|---|---|
| **Expected** | Linter suppressions and cost-increasing options are minimized, documented per module, and not used to blanket-disable checks; high heartbeat limits are tied to explicit heavy-module CI budgets. |
| **Actual** | Blanket longLine suppression is spread over 74 files; 444 linter suppressions over 121 files; heartbeat limits up to 40M in the module that cannot finish within the job budget; 2 lakefile.lean projects omit the linter options used elsewhere. |

## Proposed fix

Replace repeated per-file longLine suppressions with targeted fixes or a declared repository-wide policy; reduce heartbeat limits where possible and document certificate modules requiring large limits; track high-cost modules in the workflow's heavy-project policy (ISSUE-058); align the 2 lakefile.lean projects with the TOML linter options.

## Acceptance criteria

- [ ] Suppression counts are reduced or centrally documented; no undocumented blanket longLine disabling remains in new/changed files.
- [ ] Any maxHeartbeats >= 1,000,000 is tied to a named heavy module and a CI timeout budget.
- [ ] Fresh CI still passes after cleanup.

## Notes / uncertainty

Correction from prior LV-07 and RT-CI-LEAN-02: counts are 282 occurrences in 74 files and 444 occurrences in 121 files, not 282/444 files; severity downgraded medium -> low (schema minor). Not an unsoundness issue. Ties to ISSUE-005 (BaseH4 timeout) and ISSUE-058 (heavy-project policy).
