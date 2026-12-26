---
id: ISSUE-099
title: "tridisc-tetrablock-least-size-three must cite Pal-Tomar (arXiv:2612.40098v1), which proves rational dilation fails on G_d for every d ≥ 3 including 6 | d"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected: ["problems/tridisc-tetrablock-least-size-three/README.md:3,20", "https://arxiv.org/abs/2612.40098", "https://arxiv.org/pdf/2612.40098", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) states in README.md:3 that rational dilation fails on the closed symmetrized polydisc for every `n >= 3` not divisible by `6`, and that for `6 | n` "the question is the statement `(E_n)` of Section 10 of the note"; README.md:20 repeats that for `n >= 3` rational dilation is "still an open question" in the cited 2021 literature. It omits Sourav Pal and Nitin Tomar, 'Failure of rational dilation on the symmetrized d-disc for d ≥ 3 and generalization', arXiv:2612.40098v1 [math.FA], submitted 24 December 2026. Pal and Tomar prove in Theorem 1.2 that rational dilation fails on the symmetrized polydisc `G_d` for every `d >= 3`, including `6 | d`, using unital contractive algebra homomorphisms `H^∞(D^d) -> M_4(C)` that are not completely contractive; their commuting counterexamples act on `C^4` (Theorem 3.5). Thus Section 10's `(E_n)` — existence of some finite-size commuting tuple `T in M_m(C)^n` for which `Γ_n` is a spectral set but not a complete spectral set — is now true for every `n >= 3`, including `6 | n`. The preprint appeared one day after the 23 December catalogue snapshot, so its omission is expected of the snapshot but must be corrected in the current record.

## Impact

Readers of README.md:3 and :20 may believe that rational dilation on `Γ_n` remains open for `n` divisible by `6`, and may not know that Pal and Tomar settled failure for all `n >= 3` on `C^4`. The record's own `3×3` results for `6 ∤ n`, and its least-size-3 claims, are distinct and remain unaffected: Pal and Tomar do not prove the least size is `3` (the lower bound `m >= 3` is already Theorem 4) and do not construct a `3×3` example for `6 | n`. What Pal and Tomar resolve is existence at size `4`, hence `(E_n)` for all `n >= 3`; what remains open for `6 | n` is whether a `3×3` failure exists.

## Evidence

- `problems/tridisc-tetrablock-least-size-three/README.md:3` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — Quotes Pal's Example 5.11 that whether every `Γ_n`-contraction of commuting matrices dilates remains open, says "For every `n\ge3` not divisible by `6` the answer is no, already with `3\times3` matrices, and `3` is the least size. For `6\mid n` the question is the statement `(\mathrm E_n)` of Section 10 of the note." No mention of arXiv:2612.40098 or a finite-matrix resolution for `6 | n`.
- `problems/tridisc-tetrablock-least-size-three/README.md:20` — Reviews arXiv:1712.05707 versions 1–3, Bisai–Pal and Mandal–Pal, noting Mandal and Pal (arXiv:2108.10635v1, 2021) say that for `n ≥ 3` it is "still an open question", and gives Pal arXiv:1610.00425v2 for `Γ_3`; no mention of the 24 December 2026 resolution.
- Section 10 of the research note (same commit) defines `(E_n)` as `∃m ∃T ∈ M_m(C)^n : ∀i,j T_i T_j = T_j T_i ∧ Γ_n spectral for T ∧ ¬ Γ_n completely spectral for T`, and notes `m ≥ 3` by Theorem 4 and that the smallest case is `n = 6`. Pal–Tomar establish this formula with `m = 4` for every `n ≥ 3`.
- `https://arxiv.org/abs/2612.40098` — Authors Sourav Pal and Nitin Tomar; title 'Failure of rational dilation on the symmetrized d-disc for d ≥ 3 and generalization'; submitted 24 December 2026. Abstract: "we show by a family of counter examples that rational dilation fails on the closure of the symmetrized polydisc `G_d` for every `d ≥ 3`", and the same for the generalized family `Θ(m,p,d)`.
- `https://arxiv.org/pdf/2612.40098` — Theorem 1.2: "Rational dilation fails on the symmetrized polydisc `G_d` for `d ≥ 3`." The proof constructs unital contractive algebra homomorphisms `ρ_{r,d}: H^∞(D^d) → M_4(C)` that are not completely contractive, and Theorem 3.5 exhibits the resulting commuting `d`-tuple on `C^4` for which `Γ_d` is a spectral set but not a complete spectral set. It gives no `3×3` example and makes no least-size claim.

## Reproduction

RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2; curl -sL "$RAW/problems/tridisc-tetrablock-least-size-three/README.md" | nl -ba | sed -n '3p;20p'; curl -sL https://arxiv.org/abs/2612.40098 | grep -oE 'Submitted on [^]]+|citation_author" content="[^"]+"|citation_date" content="[^"]+"'; curl -sL https://arxiv.org/pdf/2612.40098 | pdftotext - - 2>/dev/null | grep -n -iE 'Theorem 1\.2|M4 ?\(C\)|every d ≥ 3' | head -12

## Expected vs actual

| | |
|---|---|
| **Expected** | README.md:3 and :20 should cite Pal and Tomar, arXiv:2612.40098v1 (24 December 2026), Theorem 1.2, for failure of rational dilation on `Γ_d` for every `d >= 3`, including `6 | d`, with the `M_4(C)` contractive non-completely-contractive homomorphisms and `C^4` counterexamples. The text should note that this establishes `(E_n)` for all `n >= 3`, while the `3×3` least-size question for `6 | n` (and whether the least size is `3` there) remains separate from the record's `3×3` results for `6 ∤ n`. |
| **Actual** | README.md:3 says the answer is known only for `6 ∤ n` and points `6 | n` to `(E_n)` in Section 10 without citing Pal–Tomar; README.md:20's historical discussion ends with the 2021 "still an open question" framing and omits the 24 December 2026 preprint. |

## Proposed fix

Update `problems/tridisc-tetrablock-least-size-three/README.md` line 3 to add Pal and Tomar, 'Failure of rational dilation on the symmetrized d-disc for d ≥ 3 and generalization', arXiv:2612.40098v1 (24 December 2026), Theorem 1.2, showing rational dilation fails on `Γ_d` for every `d >= 3` (including `6 | d`) by `M_4(C)`-valued contractive non-completely-contractive homomorphisms and commuting `4×4` tuples (Theorem 3.5); state that this makes `(E_n)` true for every `n >= 3` and that the record's claim for `6 ∤ n` is the stronger one with `3×3` matrices and least size `3`. Clarify that for `6 | n` the remaining open question is the least size (`3`?) rather than existence. Update line 20's literature paragraph to cite arXiv:2612.40098v1 alongside Pal Example 5.11, Bisai–Pal and Mandal–Pal, noting the 2021 "still open" statements predate the resolution and that the record's `3×3` results for `6 ∤ n` remain distinct. If citation metadata or derived text is generated, regenerate it; do not alter the Lean files or PDFs, and do not alter the record's theorems or priority claims.

## Acceptance criteria

- [ ] README.md:3 cites Pal and Tomar, arXiv:2612.40098v1 (24 December 2026), Theorem 1.2, for failure of rational dilation on the symmetrized polydisc for every `d >= 3`, including `6 | d`, with the `M_4(C)` / `4×4` scope noted.
- [ ] README.md:3 states that `(E_n)` of Section 10 holds for all `n >= 3`, and distinguishes the remaining least-size question for `6 | n` from the record's `3×3` least-size result for `6 ∤ n`.
- [ ] README.md:20 updates the open-question literature discussion to cite arXiv:2612.40098v1 and mark the 2021 statements as predating the resolution.
- [ ] The record's theorems, `3×3` results, least-size claims for `6 ∤ n`, and tetrablock results are unchanged; no Lean or PDF files are modified.
