# Wave-18 formal adversarial audit (2026-12-27)

## Scope and method

Five read-only adversarial slices audited 20 additional high-risk records at
`continuable-intelligence-mathematical-results` commit
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`. Each record was checked against
its root README, `lean/README.md`, note PDF/GUIDE, `Statement`/`Main` Lean
definitions and theorem declarations, and primary literature where needed.
The goal was specifically to locate major/critical scientific errors:
false formal statements, definitional mismatches, missing essential
hypotheses, vacuity, wrong quantifiers/constants, proof-trust defects, or
contradictions. Existing issues and prior candidate waves were checked for
deduplication. No target repositories were edited and no builds/tests were
run during these slices.

## Result

**No critical or major scientific error was confirmed.** One minor/P3
statement-fidelity issue was validated and submitted live as math-results
`#251` (`ISSUE-194`):

| Issue | Live | Severity | Finding |
|---|---|---:|---|
| ISSUE-194 | [#251](https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/issues/251) | minor | `toeplitz-splitting-explicit` README item (iii) omits the `gamma_0 = 0` convention when `s = 0` or `sum_{m != 0}|c_m| = 0`; the note, GUIDE, and Lean statement include the zero-denominator convention. |

The remaining 19 audited records were clean for net-new major/critical
formal or statement defects: `four-point-fuglede`,
`hyperplane-cells-circumradius`, `harmonic-cubic-chebyshev-four`,
`sector-three-by-three-excess`, `sector-two-by-two-constant`,
`toeplitz-splitting-explicit` (formal theorem), `sinkhorn-uniform-contraction`,
`triangular-two-paving-limit`, `block-jacobi-lieb-thirring`,
`commuting-dilation-lower-bound`, `quantum-reset-speed-limit`,
`fixed-signal-realization`, `bipartite-three-moves`,
`vertex-cover-reconfiguration-kernel`, `two-colour-rado-numbers`,
`lattice-irreducible-transference`, `balanced-nyman-positive-gain`,
`barrier-degree-margin`, `harmonic-interval-connected`, and
`wigner-dilation-bounds`.

## Fix PR

- Updated **PR #207** to add the `gamma_0 = 0` convention to
  `problems/toeplitz-splitting-explicit/README.md:11`, matching the note,
  GUIDE, and Lean statement. Documentation-only change; no theorem
  statements or Lean proof logic changed.

## Verification

- `checks/validate_audit.py`: 108 passed, 0 failures.
- `checks/validate_dataset.py`: 45 passed, 0 failures.
- deep dataset validator: 54 passed, 0 failures.
- `ISSUE-194` live issue body passed private-path/internal-ID hygiene checks.
- Local comprehensive rebuild remains 210/210 math Lake roots succeeded,
  0 failures; RNT-LIGHT checks remain green.
