---
id: ISSUE-137
title: "zaremba-bound-five-powers-of-seven omits the earlier public inazuma-7 computational bound-5 claim"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/zaremba-bound-five-powers-of-seven/README.md:7,78"
  - "problems/zaremba-bound-five-powers-of-seven/lean/README.md:127-136"
  - "https://github.com/SU-sakana/inazuma-7"
  - "https://hexagonmath.org/2612.03262v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/zaremba-bound-five-powers-of-seven/README.md:7` presents its structural theorems as “absent from the literature we searched (the bound-$`5`$ results on powers of seven, the uniform bounds, and the fold methods of Hughes and Wang).” Line 78 lists Ziheng Wang's claim of bound five for odd exponents through 73 as the latest bound-5 powers-of-seven result, but omits `https://github.com/SU-sakana/inazuma-7`, which was public before this record's 23 December 2026 commit.

The inazuma-7 repository (created 2026-12-20; initial commit `de5c6c7` on 2026-12-20) claims `N_K(7^{c 2^j}) >= 4*2^j` for bound 5 with odd `c <= 99`, bound 4 with `c <= 59`, and bound 3 with `c <= 41`, citing Wang's Lemma 3 and supplying integer/Python checks. Its README states that it has not undergone independent peer review or formal verification and makes no priority claim. The record's own structural theorems (junction law, carried folds, tower systems, etc.) are not preempted by this computational claim; the issue is the literature/search-status disclosure.

## Impact

The bold “absent from the literature we searched” statement and line 78's frontier list give the impression that Wang's odd-part-73 claim is the latest public bound-5 result, while a public repository six days older than the record claims a wider range through 99 (with explicit caveats). The record's formal results are unaffected, but readers cannot see the prior public claim or its reliability caveats.

## Evidence

- `problems/zaremba-bound-five-powers-of-seven/README.md:7` — “Theorems proved here, each checked by the Lean kernel, and absent from the literature we searched (the bound-$`5`$ results on powers of seven, the uniform bounds, and the fold methods of Hughes and Wang)”
- `problems/zaremba-bound-five-powers-of-seven/README.md:78` — cites Hughes (odd parts ≤41 and exponents 43,86), Correia (43,45), Komatsu (≤11 at bound 3), Dubno, Shulga, etc.; the paragraph mentions Wang's claim of bound 5 for exponents with odd part at most 73 (and their current record is 23 December 2026), but no inazuma-7 repository.
- `problems/zaremba-bound-five-powers-of-seven/lean/README.md:127-136` — “Cited from the literature” lists Hughes, Correia, Dubno, Komatsu, and Svyable/zaremba-fold; no Wang or inazuma-7 entry.
- `https://github.com/SU-sakana/inazuma-7`: repository `created_at` 2026-12-20T13:43:04Z; first commit `de5c6c7` at 2026-12-20T13:50:31Z. `multiplicity.en.md` states the table: bound 3 for odd `c` 1–41, bound 4 for 1–59, bound 5 for 1–99, with `N_K(7^{c 2^j}) >= 4*2^j`; it cites Wang's Lemma 3. `README.en.md` states: “This research note has not undergone independent peer review or formal verification. We make no claim of priority.”
- Ziheng Wang, Hexagon `2612.03262v1` (2026-12-17): bound 5 for odd `c <= 73`, bound 4 for `c <= 53`, bound 3 for `c <= 39`.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/zaremba-bound-five-powers-of-seven/README.md | sed -n '1,12p;72,80p'
nl -ba problems/zaremba-bound-five-powers-of-seven/lean/README.md | sed -n '127,136p'
git log --reverse --format='%h %ad %s' --date=short -- problems/zaremba-bound-five-powers-of-seven/README.md

# Public source:
# https://github.com/SU-sakana/inazuma-7
# https://hexagonmath.org/2612.03262v1
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The literature list and “literature we searched” statement disclose the public inazuma-7 claim with its date and explicit unrefereed/no-formal-verification/no-priority qualifications, alongside Wang's 73 frontier. |
| **Actual** | The record lists Wang (73) and earlier sources but does not mention inazuma-7 (claimed 99), despite its public repository predating the 23 December record commit. |

## Proposed fix

Add `SU-sakana/inazuma-7` (first public commit 20 December 2026) to the literature paragraph at `README.md:78` and the Lean README's literature list, with the scope `N_K(7^{c 2^j}) >= 4*2^j` for odd `c <= 99/59/41` at bounds 5/4/3 and the qualification that it is an unrefereed computational claim with no formal verification and no priority claim. If line 7 retains “literature we searched,” state that this repository was not included in that search (or update the search scope). Do not alter the structural theorems or Lean code.

## Acceptance criteria

- [ ] Both READMEs disclose `SU-sakana/inazuma-7` with its date, claimed bounds, and unrefereed/no-formal-verification/no-priority qualifications.
- [ ] The “absent from the literature we searched” wording is made accurate with respect to the repository.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

The inazuma-7 claim is explicitly unrefereed and not formally verified; this issue asks only for disclosure and qualification. The record's structural theorems remain distinct. Wang's Hexagon preprint and inazuma-7 both date between the record's initial draft history and the 24 December public snapshot; the record's first commit is 23 December 2026.
