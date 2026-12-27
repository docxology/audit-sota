---
id: ISSUE-135
title: "switched-observability-conjecture misstates whether Engelaar Example 5.4.3 already refutes the extended-range if direction"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/switched-observability-conjecture/README.md:21"
  - "https://fse.studenttheses.ub.rug.nl/25519/1/mAppM_2021_EngelaarM.pdf"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/switched-observability-conjecture/README.md:21` says that Engelaar's thesis Example 5.4.3 refutes the “if” direction of Conjecture 5.4.9 only “with the printed range,” and that the thesis has “none against the ‘if’ part with the range `0 <= i <= l`.” That characterization is incorrect for Example 5.4.3 itself.

In Engelaar's Example 5.4.3 (thesis pp. 44–45, PDF pp. 51–52), the two fixed switched systems have `l=1`; both systems are observable, and the scalar second-mode systems are individually observable (`N_1^1=(1,2,1,0)` and `N_1^2=(1,0,1,0)`). Thus the tails `Σ^0` and `Σ^1` are observable, while the two systems are signal-input-output equivalent and one is nonminimal. Example 5.4.3 therefore already contradicts the “if” direction with the extended range `0 <= i <= l` (for `l=1`), not only with the printed range. The record's own part (b) remains valid as a simpler example with a zero first-mode state dimension.

## Impact

The record's attribution paragraph overstates the novelty of its explanation of the thesis's existing counterexample and inaccurately reports that no thesis example covers the extended range. The main theorem and Lean proof are unaffected.

## Evidence

- `problems/switched-observability-conjecture/README.md:21` — “The thesis refutes Conjectures 5.4.1 and 5.4.4 by examples, and for $`l=1`$ its Example 5.4.3 already contradicts the ‘if’ part with the printed range. It has no example against the ‘only if’ part, and none against the ‘if’ part with the range $`0\le i\le l`$.”
- Engelaar, *Minimal Realization Theory for Fixed Switched Linear Systems* (2021), Example 5.4.3, pp. 44–45 (PDF pp. 51–52; `https://fse.studenttheses.ub.rug.nl/25519/1/mAppM_2021_EngelaarM.pdf`): the two systems are signal-input-output equivalent; the thesis states “Using Theorem 3.2.4, it can be shown that the linear systems ... are observable” and “both fixed switched linear systems are observable”; the second modes are scalar observable systems with `N_1^1=(1,2,1,0)` and `N_1^2=(1,0,1,0)`.
- Since Example 5.4.3 has `l=1`, `Σ^0` is the full system and `Σ^1` is the tail; both are observable. Therefore its counterexample to the “if” part also satisfies the extended-range hypothesis `0 <= i <= 1`.
- `problems/switched-observability-conjecture/README.md:11` already states that part (b) refutes the “if” direction even when the range is extended to `0 <= i <= l`; the only needed correction is the literature description at line 21.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/switched-observability-conjecture/README.md | sed -n '1,25p'

# Read Engelaar Example 5.4.3 (pp. 44-45 / PDF pp. 51-52):
# https://fse.studenttheses.ub.rug.nl/25519/1/mAppM_2021_EngelaarM.pdf
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The attribution paragraph states that Example 5.4.3 already provides a counterexample to the “if” direction even with the range extended to `0 <= i <= l`, and presents the record's part (b) as an additional or simpler example (with zero state dimension in mode 0). |
| **Actual** | The paragraph says the thesis has no example against the “if” part with range `0 <= i <= l`, overlooking that Example 5.4.3 has `l=1` and both its full system and tail are observable. |

## Proposed fix

Revise `problems/switched-observability-conjecture/README.md:21` to state that Example 5.4.3 already contradicts the “if” direction even when the range is `0 <= i <= l` (for `l=1`), and present part (b) as a simpler example with a zero first-mode state dimension. Do not change the theorem, Lean code, or the claim that the thesis has no counterexample against the “only if” direction (unless independently verified).

## Acceptance criteria

- [ ] Line 21 no longer asserts that the thesis has no example against the “if” part with the extended range.
- [ ] Example 5.4.3 is described accurately (l=1, observable full system and tail, signal-input-output equivalent systems, one nonminimal).
- [ ] The record's own theorem and Lean sources are unchanged.

## Notes / uncertainty

The text is an attribution/literature correction, not a change to the counterexample theorem. The thesis constructs Example 5.4.3 to refute Conjecture 5.4.1 (printed range); the observation that its tails are also observable follows from the explicitly scalar observable second modes and `l=1`.
