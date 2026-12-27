---
id: ISSUE-134
title: "zaremba-two-seven-family omits December 2026 Wang and inazuma-7 bounds on the powers-of-seven frontier"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/zaremba-two-seven-family/README.md:19,52"
  - "problems/zaremba-two-seven-family/lean/README.md:61-88"
  - "https://hexagonmath.org/2612.03262v1"
  - "https://github.com/SU-sakana/inazuma-7"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/zaremba-two-seven-family/README.md:19` summarizes the state of the powers-of-seven problem as: Hughes proves bound five when the largest odd divisor is at most 41 or the exponent is 43 or 86, Correia handles odd parts 43 and 45, and Komatsu proved bound three through odd part 11. It does not mention two later public sources that extend this frontier.

Ziheng Wang's Hexagon preprint `2612.03262v1` (dated 17 December 2026) proves for odd `c <= 73` and `7^{c 2^j}` at least `4 * 2^j` reduced fractions with partial quotients at most five; it also proves bound four for `c <= 53` and bound three for `c <= 39` (`https://hexagonmath.org/2612.03262v1`; also `https://hexagonmath.org/pdf/2612.03262v1`). Separately, the public repository `https://github.com/SU-sakana/inazuma-7` (first commit 20 December 2026) reports a computational/proof claim of bound five for odd `c <= 99`, bound four for `c <= 59`, and bound three for `c <= 41`, with explicit Python checks.

The record was first committed on 11 December 2026, so the Wang preprint and inazuma-7 postdate that commit; the current catalogue snapshot is 24 December 2026 and its stated powers-of-seven status is now stale. The inazuma-7 repository is not peer reviewed or formally verified and makes no priority claim; the issue asks for dated disclosure, not acceptance of its claims as established fact.

## Impact

A reader of the powers-of-seven literature paragraph is told that Hughes/Correia's odd-part ranges are the latest bound-5 frontier, while public sources six to nine days old move that frontier to 73 (Wang) and claim 99 (inazuma-7). The record's own theorem on the family `2^{5K-n} 7^n` is unaffected, and its Lean project does not depend on this literature summary.

## Evidence

- `problems/zaremba-two-seven-family/README.md:19` — “For the powers of seven themselves, Hughes proves the bound five when the largest odd divisor of $`n`$ is at most $`41`$ or $`n\in\{43,86\}`$, and Correia for $`7^{c\cdot2^j}`$ with $`c\in\{43,45\}`$; both texts are announced as not refereed. Komatsu ... bound three ... odd $`c\le11`$.”
- `problems/zaremba-two-seven-family/README.md:52` — the literature/citation paragraph lists Dubno, Zhang, Shulga, Hughes, and Correia, but not Wang or inazuma-7.
- `problems/zaremba-two-seven-family/lean/README.md:61-88` — “Cited from the literature” and “Reading of the sources” list Hughes Edition 5, Correia v2, Zhang, Dubno, Shulga, Moshchevitin–Shkredov, Niederreiter, Komatsu, Mendès France, and Bourgain–Kontorovich/Huang; no Wang or inazuma-7 entry.
- Wang, *Bounded continued fractions for powers of seven*, Hexagon `2612.03262v1`, page metadata dated 2026-12-17: “for every ... at least `4 * 2^j` distinct reduced fractions ... with all partial quotients at most five, whenever `n = c 2^j` with `c` odd and `c <= 73`. We obtain the same count with bound four for `c <= 53` and with bound three for `c <= 39`.”
- `SU-sakana/inazuma-7`: repository created 2026-12-20; first commit `de5c6c7` dated `2026-12-20T13:50:31Z`; `multiplicity.en.md` claims bound 5 through odd part 99, bound 4 through 59, and bound 3 through 41, while `README.en.md` states the work “has not undergone independent peer review or formal verification. We make no claim of priority.”
- Target history: `git log` shows the record README first committed in `13e636e` on 2026-12-11; the public catalogue snapshot is `d4a06d4` (2026-12-24).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/zaremba-two-seven-family/README.md | sed -n '1,22p;48,55p'
nl -ba problems/zaremba-two-seven-family/lean/README.md | sed -n '59,88p'
git log --reverse --format='%h %ad %s' --date=short -- problems/zaremba-two-seven-family/README.md

# Public prior records:
# https://hexagonmath.org/2612.03262v1
# https://github.com/SU-sakana/inazuma-7
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The powers-of-seven literature paragraph and citation lists are dated through the catalogue snapshot and disclose Wang's 17 December preprint and the unrefereed inazuma-7 computational claim. |
| **Actual** | The record lists Hughes (odd parts ≤41, plus 43/86) and Correia (43/45) as the latest bound-5 frontier and omits both Wang (`c <= 73`, with bounds 4/3 through 53/39) and inazuma-7 (claimed 99/59/41). |

## Proposed fix

1. Add a dated literature-status sentence at `problems/zaremba-two-seven-family/README.md:19` citing Wang (`https://hexagonmath.org/2612.03262v1`, 17 December 2026) with the bound-5 frontier `c <= 73`, bound-4 `c <= 53`, and bound-3 `c <= 39`, noting that the preprint is unrefereed.
2. Separately disclose `SU-sakana/inazuma-7` (first public commit 20 December 2026) as an unrefereed, non-formally-verified computational claim through odd parts 99/59/41, with its explicit no-priority disclaimer.
3. Mirror the additions in `README.md:52` and the literature list in `lean/README.md:61-88`; do not alter any theorem, Lean source, or proof.

## Acceptance criteria

- [ ] The record README and Lean literature list cite Wang `2612.03262v1` and `SU-sakana/inazuma-7` with correct dates, bounds, and unrefereed/priority qualifications.
- [ ] The record's theorem on `2^{5K-n} 7^n` and its Lean code remain unchanged.
- [ ] No claim is made that the inazuma-7 or Wang claims were independently verified here.

## Notes / uncertainty

Both sources postdate the record's initial commit (11 December 2026) but are public before the 24 December catalogue snapshot. Wang's preprint and inazuma-7 are unrefereed; the inazuma-7 repository explicitly states it has not been independently peer reviewed or formally verified and makes no priority claim. The mathematical theorem of the target record is cumulative and not affected.
