# Wave-17 scientific audit — newest 2026-12-23/24 records (2026-12-27)

## Scope and method

Five read-only slices audited all 18 records dated 2026-12-23/24 at
`continuable-intelligence-mathematical-results` commit
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`: root README, `lean/README.md`,
note PDF, `Statement`/`Main` Lean declarations, key proof declarations, and
external primary literature. Every candidate was checked against existing
issues and prior candidate waves to avoid duplicates. No target repository
was edited and no builds/tests were run during these slices.

## Result

**7 net-new issues** (1 medium/P2, 6 minor/P3) were validated and submitted
live as math-results `#243–#249` (`ISSUE-187`–`ISSUE-193`). No critical or
major false theorem, vacuous Lean statement, or proof-trust defect was
confirmed. The comprehensive local rebuild remains 210/210 math Lake roots
successful, and RNT-LIGHT checks remain green.

| Issue | Live | Severity | Finding |
|---|---|---:|---|
| ISSUE-187 | [#243](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/243) | minor | `binary-rota-basis-ranks-four-five` README Proposition 7(d) drops `c ≠ d` and `x_j(c)=0`, making the column-law equivalence false as written; note/Lean include both hypotheses. |
| ISSUE-188 | [#244](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/244) | medium | `depolarizing-threshold-bracket` README and Lean README omit Goel's claimed `0.22139222` positive-capacity bound used by the record's note/guide and omit December finite-use quadratic thresholds; expands the prior lower-bound issue. |
| ISSUE-189 | [#245](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/245) | minor | `exact-query-all-gaps` omits Xu–Xue–Zhang–Wu `arXiv:2612.09507` (6 Dec), the earlier independent proof of the symmetric-function lower bound; expands the prior December attribution issue. |
| ISSUE-190 | [#246](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/246) | minor | `hadwiger-matching-reduction-plane-seven` still calls `t ≤ 6` the known cases and `t ≥ 7` the question, omitting Dvořák–Norin–Turcotte `arXiv:2612.22338` (t=7) and Norin `arXiv:2612.26943` (3t−2 bound); extends the prior Hadwiger issue. |
| ISSUE-191 | [#247](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/247) | minor | `ppt-squared-four-cptp-bridge` omits the September–December 2026 high-dimensional refutations of the unrestricted PPT-squared conjecture while presenting the unrestricted questions as open. |
| ISSUE-192 | [#248](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/248) | minor | `pair-mortality-rational-parameters` cites Quartz et al. only for Section 5.1 valuation invariants and leaves the 1999 `Mortality(2)` question unqualified although the cited preprint resolves general `Mortality(2)`. |
| ISSUE-193 | [#249](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/249) | minor | `mub-ten-six-parity-classes` README Lemma 7 asserts complementary supports without the kernel-2, `c ∤ 4`, and entry-norm hypotheses of note Lemma 7(b) and `split_support`. |

## No-issue records

The remaining 11 newest records were checked without net-new issues:
`bordered-horn-copositive-six-parrilo`, `casas-alvero-support-f1`, `g1-stability-and-zames-falb`, `hamiltonian-cayley-p-times-two`, `harmonic-interval-value-two-count`, `harmonic-valence-quadratic-pencils`, `lieb-thirring-sum-three`, `thrackle-pattern-laws-even-eight`, `tridisc-tetrablock-least-size-three`, `zaremba-bound-five-powers-of-seven`, and the previously covered `borcea-one-variance-degree-four` (existing citation pin issue only).

## Fix PRs

- Updated PRs `#90` (Hadwiger December literature status), `#101` (binary-rota Proposition 7(d) hypotheses), `#123` (depolarizing Goel/finite-use status), `#124` (MUB Lemma 7 hypotheses), `#125` (exact-query lower-bound credits), and `#166` (exact-query Lean README credits).
- Opened `#250` for the PPT-squared and pair-mortality documentation status updates.
- All checked PRs report `MERGEABLE`; documentation-only changes, no theorem statements or Lean proof logic changed.

## Verification

- `checks/validate_audit.py`: 108 passed, 0 failures.
- `checks/validate_dataset.py`: 45 passed, 0 failures.
- deep dataset validator: 54 passed, 0 failures.
- All seven live issue bodies passed private-path/internal-ID hygiene checks.
- Local rebuild archive: `audits/wave12-lean-rebuild-results.jsonl` (210/210 roots, zero failures).
