---
id: ISSUE-054
title: "Widespread linter suppression and very high heartbeat limits weaken CI checks and hide build cost"
severity: minor
priority: P3
category: verification
labels: ["lean", "ci", "verification", "maintainability"]
confidence: high
submit_ready: true
affected: ["problems/borcea-one-variance-degree-four/lean/BorceaDegreeFour/CertL.lean:31 (and 13 repeats)", "problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BasePackG5.lean (37 longLine suppressions)", "problems/exact-query-unbalance-eight/lean/ExactUnbalanceEight/Base32.lean:86739 (maxHeartbeats 27400000)", "problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseESD17.lean (132 maxHeartbeats 20000000 occurrences)", "288 `linter.style.longLine false` occurrences across 74 Lean files", "450 `linter.* false` occurrences across 121 Lean files", "976 `set_option maxHeartbeats` occurrences across 133 Lean files"]
source_finding_ids: ["LV-07"]
source_candidate_ids: ["FRESH-LEAN-CI-07"]
---

## Summary

There are 288 occurrences of `set_option linter.style.longLine false` across 74 Lean files (not 288 files), and 450 linter-false occurrences across 121 files in total. `maxHeartbeats` is set in 976 places across 133 files: 571 occurrences are at or above 20,000,000 across 9 files, including 567 at exactly 20,000,000 concentrated in the split ExactGapFamilyTwo certificate files and a maximum of 27,400,000 in both copies of `ExactUnbalanceEight/Base32.lean`. These settings do not make proofs unsound, but they disable blanket style checks and conceal the cost/timeout risk of the largest certificates; two `lakefile.lean` projects also omit weak linter options used by the 208 TOML lakefiles.

## Impact

Maintainers and verifiers cannot see which style checks are enforced or which modules are exceptionally expensive. Hundreds of 20M heartbeat limits are concentrated in the split ExactGapFamilyTwo certificates, and blanket long-line suppression hides the warning pattern that previously failed CI.

## Evidence

- `grep -rn 'linter\.style\.longLine false' problems --include='*.lean' | wc -l` and `grep -rl ... | wc -l` at d4a06d4 — 288 occurrences across 74 Lean files.
- `grep -rnE 'linter\.[A-Za-z0-9_.]+ false' problems --include='*.lean' | wc -l` and `grep -rlE ... | wc -l` — 450 occurrences across 121 files; top counts include `style.longLine` 288, `unusedDecidableInType` 46, `unusedFintypeInType` 38, `style.openClassical` 31, `unusedSectionVars` 19.
- `grep -rn 'set_option maxHeartbeats' problems --include='*.lean' | wc -l` and `grep -rl ... | wc -l` — 976 occurrences across 133 files; 571 occurrences are at or above 20,000,000 across 9 files, 567 of them at exactly 20,000,000.
- `problems/exact-query-unbalance-eight/lean/ExactUnbalanceEight/Base32.lean:86739` and `problems/exact-query-all-gaps/lean/ExactUnbalanceEight/ExactUnbalanceEight/Base32.lean:86739` — `set_option maxHeartbeats 27400000 in` (maximum observed).
- `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseESD17.lean:699` (132 occurrences of `maxHeartbeats 20000000`), `BaseESD28.lean:705` (132), `ColLamW27.lean:435` (110), `BaseESD27.lean` (110), `BaseESD16.lean` (65), `BaseAC5.lean:399` (17), and `problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/ArcMaster.lean` (1).
- `problems/borcea-one-variance-degree-four/lean/BorceaDegreeFour/CertL.lean:31` — `set_option linter.style.longLine false in` (repeated 14 times in this file); `BasePackG5.lean` has 37 longLine suppressions starting at line 31.
- `problems/**/lakefile.toml` vs `problems/**/lakefile.lean` — 208 TOML lakefiles set `weak.linter.mathlibStandardSet = true` and `weak.linter.style.header = false`; the 2 `lakefile.lean` projects (`unitary-evolution-dilations`, `isoholonomic-exact-minimum`) omit them.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
grep -rn 'linter\.style\.longLine false' problems --include='*.lean' | wc -l
grep -rl 'linter\.style\.longLine false' problems --include='*.lean' | wc -l
grep -rnE 'linter\.[A-Za-z0-9_.]+ false' problems --include='*.lean' | wc -l
grep -rlE 'linter\.[A-Za-z0-9_.]+ false' problems --include='*.lean' | wc -l
grep -rn 'set_option maxHeartbeats' problems --include='*.lean' | wc -l
grep -rl 'set_option maxHeartbeats' problems --include='*.lean' | wc -l
grep -rnE 'set_option maxHeartbeats (2[0-9]{7}|[3-9][0-9]{7})' problems --include='*.lean' | wc -l
grep -rnE 'set_option maxHeartbeats (2[0-9]{7}|[3-9][0-9]{7})' problems --include='*.lean' | cut -d: -f1 | sort -u | wc -l
grep -rn 'maxHeartbeats 27400000' problems --include='*.lean'
grep -rl 'weak.linter' problems --include='*.toml' | wc -l
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Linter suppressions and cost-increasing options are minimized, documented per module, and not used to blanket-disable checks; high heartbeat limits are tied to explicit heavy-module CI budgets. |
| **Actual** | Blanket longLine suppression is spread over 74 files; 450 linter suppressions over 121 files; 976 maxHeartbeats settings across 133 files, with 571 at or above 20,000,000 in 9 files; 2 lakefile.lean projects omit the linter options used elsewhere. |

## Proposed fix

Replace repeated per-file longLine suppressions with targeted fixes or a declared repository-wide policy; reduce heartbeat limits where possible and document certificate modules requiring large limits; track high-cost modules in the workflow's heavy-project policy; align the 2 lakefile.lean projects with the TOML linter options.

## Acceptance criteria

- [ ] Suppression counts are reduced or centrally documented; no undocumented blanket longLine disabling remains in new/changed files.
- [ ] Any maxHeartbeats >= 1,000,000 is tied to a named heavy module and a CI timeout budget.
- [ ] Fresh CI still passes after cleanup.

## Notes / uncertainty

Verified at d4a06d4 on 2026-12-26. Counts are 288 occurrences in 74 files and 450 occurrences in 121 files, not 288/450 files; heartbeat limits occur 976 times across 133 files, with 571 at or above 20,000,000 in 9 files (maximum 27,400,000). The previous 40,000,000 BaseH4 limit was removed when certificates were split in d4a06d4, but 20,000,000 limits were added across the split files. Severity is minor; this is not an unsoundness issue. Ties to hosted-job timeout and heavy-project policy issues.
