---
id: ISSUE-163
title: "exact-query-unbalance-four/-five/-six/-seven Lean READMEs call gaps already settled by same-release companions the next question"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/exact-query-unbalance-four/lean/README.md:69"
  - "problems/exact-query-unbalance-five/lean/README.md:74"
  - "problems/exact-query-unbalance-six/lean/README.md:83"
  - "problems/exact-query-unbalance-seven/lean/README.md:83"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The Lean READMEs for `exact-query-unbalance-four`, `-five`, `-six`, and `-seven` each state a moving gap frontier as “the next question”: `d ≥ 5`, `d ≥ 6`, `d ≥ 7`, and `d ≥ 8`, respectively. Each frontier is settled by the next companion record in the same 11 December 2026 collection: `-five` proves the exact gap-five theorem for all `n,k` with `k+5≤n`; `-six` proves gap six; `-seven` proves gap seven; and `-eight` proves gap eight. The first four Lean READMEs therefore present already-settled gaps as open next questions. This is a cross-record state-of-question defect distinct from the all-gaps record's credit omission: it concerns the Lean READMEs themselves, and it does not affect any theorem statement or proof.

## Impact

Readers of those Lean formalization notes are given a wrong frontier of open problems for the collection. The actual remaining frontier is `d ≥ 9` (as the `exact-query-unbalance-eight` Lean README states at line 82); the earlier READMEs should cite the next companion rather than ask for it.

## Evidence

- `problems/exact-query-unbalance-four/lean/README.md:69` — “The gaps `d ≥ 5` are the next question (Section 1 and remark "sources").”
- `problems/exact-query-unbalance-five/lean/README.md:74` — “The gaps `d ≥ 6` are the next question (remark "sources").”
- `problems/exact-query-unbalance-six/lean/README.md:83` — “The gaps `d ≥ 7` are the next question (remark "the next question").”
- `problems/exact-query-unbalance-seven/lean/README.md:83` — “The gaps `d ≥ 8` are the next question (remark "the next question").”
- `problems/exact-query-unbalance-five/README.md:9` — “**Theorem 1.** For all `n` and `k` with `k+5≤ n` …” (the gap-five theorem).
- `problems/exact-query-unbalance-six/README.md:9` — “**Theorem 1 (gap six, all `n` and `k`).** For all `n` and `k` with `k+6≤ n` …”
- `problems/exact-query-unbalance-seven/README.md:9` — “**Theorem 1 (gap seven, all `n` and `k`).** For all `n` and `k` with `k+7≤ n` …”
- `problems/exact-query-unbalance-eight/README.md:9` — “**Theorem 1 (gap eight, all `n` and `k`).** For all `n` and `k` with `k+8≤ n` …”
- All five records were first added on 2026-12-11 in the public collection; their `Statement.lean`/`Main.lean` files prove the respective `Statement` for all `k+d≤n`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
for d in four five six seven eight; do
  echo "== $d =="
  nl -ba problems/exact-query-unbalance-$d/README.md | sed -n '9p'
  rg -n 'next question' problems/exact-query-unbalance-$d/lean/README.md
done
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The Lean READMEs for gaps four through seven credit the next same-collection gap record and state the actual remaining frontier (`d ≥ 9`), or remove the stale next-question bullets; no theorem or proof change is requested. |
| **Actual** | Their Scope sections call `d ≥ 5`, `d ≥ 6`, `d ≥ 7`, and `d ≥ 8` the next questions despite the same-release companion records proving those exact gaps. |

## Proposed fix

In the Scope sections of the Lean READMEs for `exact-query-unbalance-four`, `-five`, `-six`, and `-seven` (lines listed above), replace the moving next-question sentence with a dated cross-reference to the same-release companion proving that gap (`-five`/`-six`/`-seven`/`-eight` respectively), and state the actual remaining frontier `d ≥ 9` for the general family. Leave theorem statements and Lean proofs unchanged.

## Acceptance criteria

- [ ] All four Lean READMEs no longer call a gap proved by a same-release companion the next question.
- [ ] Each points to the appropriate companion and states the remaining `d ≥ 9` frontier consistently.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

This is a status/attribution defect, not a mathematical error. The `exact-query-unbalance-eight` Lean README already correctly states `d ≥ 9` as the next question. The related credit issue for `exact-query-all-gaps` concerns a different file and credit list.
