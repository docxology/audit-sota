---
id: ISSUE-104
title: "e8-classical-bound omits Pokutta's 22 November 2026 Lean proof of the 6104/9240 values and 165/109 ratio"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/e8-classical-bound/README.md:3,32", "problems/e8-classical-bound/lean/README.md:79-81,86-87", "https://lemmata.iol.berlin/modified-e8-bell", "https://github.com/ZIB-IOL/lemmata/commit/bd73f94ac4181d47c5500ed97927a27bbec041d9", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (dated 23 December 2026) presents its Theorem 1 as determining the classical bound "exactly as Marton, Diviánszky, Bene and Vértesi posed the question" at `problems/e8-classical-bound/README.md:3`, without citing any prior exact proof. Its formal-verification paragraph at `problems/e8-classical-bound/README.md:32` lists only J. Butler's repository as another claim of `L_1(U_120) = 6104`, and `problems/e8-classical-bound/lean/README.md:79-81,86-87` sets side by side only Butler's first commit with the claim (26 November 2026) and the record's own kernel check of `thm:main` (24 November 2026).

Sebastian Pokutta's Lemmata entry *Exact Bell values and local visibility for the E₈ root correlations* (v1, 22 November 2026, https://lemmata.iol.berlin/modified-e8-bell, commit `bd73f94ac4181d47c5500ed97927a27bbec041d9`) already proves the same classical value 6104, the eight-dimensional vector value 9240, and the ratio 9240/6104 = 165/109, with a Lean formalization. Its Theorem 1 states that `|a^T U b| <= 6104` for all sign vectors and that equality is attained; Theorem 2 states that `|sum_{i,j} U_{ij} <x_i, y_j>| <= 9240` in every dimension, attained in dimension eight by `x_i = y_i = v_i/sqrt(2)`, giving `SDP_8(U)/L(U) = 165/109` and hence `K_G(8) >= 165/109`. The entry's Lean declarations are `Lemmata.ModifiedE8Bell.exact_classical_value` and `Lemmata.ModifiedE8Bell.exact_vector_value`. Pokutta's v1 predates both the record's kernel check (24 November 2026) and Butler's first commit with the claim (26 November 2026).

This issue is attribution and priority/state-of-the-art only. The record's independent Lean proof of `L_1(P - (13/6)I) = 3052/3` and `Q_d(P - (13/6)I) <= 1540` (equivalently the 6104 and 9240 values) remains valid and independent, and its kernel-checked `decide +kernel` argument without `native_decide` is a distinct formalization.

## Impact

Readers relying on `README.md:3` may believe the record is the first exact determination of the E₈ classical and vector values, and readers relying on `README.md:32` and `lean/README.md:79-81,86-87` may believe the only prior Lean claim is Butler's 26 November 2026 repository. The chronology presented in the record is therefore incomplete: Pokutta's Lemmata entry establishes the classical value 6104, the vector value 9240 and the ratio 165/109 in Lean on 22 November 2026, before the record's own 24 November kernel check. The record's theorem statements, proof, Lean code and its "not a record" note about the larger `K_G(8)` lower bound due to Davie and Reeds are unaffected.

## Evidence

- `problems/e8-classical-bound/README.md:3` — "We determine the classical bound of the $`120\times120`$ Bell matrix of the root system $`E_8`$ exactly as Marton, Diviánszky, Bene and Vértesi posed the question ... The matrix and its heuristic ratio $`165/109`$ are from [Table I of Designolle, Vértesi and Pokutta](https://arxiv.org/abs/2409.03739v4). The ratio of the vector value to the classical bound is $`165/109`$, so the matrix certifies $`K_G(8)\ge165/109`$; this is not a record, since a larger lower bound due to Davie and Reeds (cited, not read) is printed in [Table I of Bene and Vértesi](https://arxiv.org/abs/2609.35399v1)." No prior exact proof is cited.
- `problems/e8-classical-bound/README.md:32` — "Cited from the literature: the sentences of Marton, Diviánszky, Bene and Vértesi; Table I of Designolle, Vértesi and Pokutta with the heuristic ratio; Table I of Bene and Vértesi; and the public repository of J. Butler, which also claims $`L_1(U_{120})=6104`$ with a Lean 4 proof." Pokutta's Lemmata proof is omitted, and the cited wording does not distinguish the record's own kernel check date from the prior literature.
- `problems/e8-classical-bound/lean/README.md:79-81` — "* The claim `L_1(U_120) = 6104` with a Lean 4 proof in the public repository of J. Butler, grothendieck-constant-certificates (MIT licence; first commit with the claim 3b92bef, 26 November 2026) (remark after the proof of `thm:main`)." This is the only prior Lean proof listed.
- `problems/e8-classical-bound/lean/README.md:86-87` — "* The dates set side by side in the remark after the proof of `thm:main`: the first commit of Butler's repository with the claim (26 November 2026) and the kernel check of `thm:main` (24 November 2026)." Pokutta's 22 November 2026 date is absent.
- `https://lemmata.iol.berlin/modified-e8-bell` — Sebastian Pokutta (ORCID 0000-0001-7365-3000), "Exact Bell values and local visibility for the E₈ root correlations", Lemmata, v1 2026-11-22, last commit `bd73f94ac4181d47c5500ed97927a27bbec041d9` (GitHub `ZIB-IOL/lemmata`, commit date 2026-11-22T11:49:33Z). Abstract: "The $120\times120$ modified $E_8$ Bell matrix has classical value exactly 6104. A symmetry reduction and a complete enumeration of $38\,549$ chamber points prove the upper bound, and explicit signs attain it. Its eight-dimensional vector value is 9240, giving the ratio $165/109$." The page states "The construction and this candidate ratio appear in Designolle et al. (2026). The missing classical upper bound is listed as an open problem in Márton et al. (2026)."
- Lemmata Theorems 1 and 2 — Theorem 1 ("Exact classical value"): "For every $a,b\in\{-1,1\}^{120}$, $|a^{\mathsf T}Ub|\le6104$. There are sign vectors attaining equality. Thus the classical value of $U$ is exactly 6104." Theorem 2 ("Exact vector value"): "For every dimension $n$ and unit vectors $x_i,y_j\in\mathbb R^n$, $|\sum_{i,j}U_{ij}\langle x_i,y_j\rangle|\le9240$. Equality is attained in dimension eight by $x_i=y_i=v_i/\sqrt2$." The proof concludes "$\mathrm{SDP}_8(U)/\mathrm{L}(U)=9240/6104=165/109$, which implies $K_G(8)\ge165/109$."
- Lemmata formal verification — Theorems 1 and 2 are marked "checked by computation (Lean v4.35.0)" for `Lemmata.ModifiedE8Bell.exact_classical_value` and `Lemmata.ModifiedE8Bell.exact_vector_value`; the page lists 11 assumed `native_decide` computations (10 used by the displayed results) and notes that `tools/check.sh` re-runs them. The record's own formalization instead uses `decide +kernel` and no `native_decide`.
- `https://raw.githubusercontent.com/ZIB-IOL/lemmata/bd73f94ac4181d47c5500ed97927a27bbec041d9/lean/Lemmata/ModifiedE8Bell/Main.lean` — line 29: `theorem exact_classical_value : ExactClassicalValue := by`; `VectorProof.lean` at the same v1 commit line 133: `theorem exact_vector_value : ExactVectorValue :=`. Both are present at the v1 commit dated 22 November 2026.

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/e8-classical-bound/README.md" | nl -ba | sed -n '3p;32p'
curl -sL "$RAW/problems/e8-classical-bound/lean/README.md" | nl -ba | sed -n '79,81p;86,87p'

# Pokutta Lemmata v1 entry metadata and statements
curl -sL https://lemmata.iol.berlin/modified-e8-bell | grep -oE 'v1 2026-11-22|bd73f94ac4181d47c5500ed97927a27bbec041d9|classical value exactly 6104|9240|165/109' | sort | uniq -c
curl -sL https://lemmata.iol.berlin/modified-e8-bell | sed -n '/Exact classical value/,/attaining equality/p'

# v1 commit date in the ZIB-IOL/lemmata repository
curl -sL https://api.github.com/repos/ZIB-IOL/lemmata/commits/bd73f94ac4181d47c5500ed97927a27bbec041d9 | jq -r '.sha, .commit.author.date, .commit.message'

# Lean declarations at the v1 commit
curl -sL https://raw.githubusercontent.com/ZIB-IOL/lemmata/bd73f94ac4181d47c5500ed97927a27bbec041d9/lean/Lemmata/ModifiedE8Bell/Main.lean | grep -n 'theorem exact_classical_value'
curl -sL https://raw.githubusercontent.com/ZIB-IOL/lemmata/bd73f94ac4181d47c5500ed97927a27bbec041d9/lean/Lemmata/ModifiedE8Bell/VectorProof.lean | grep -n 'theorem exact_vector_value'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | README.md:3 and README.md:32 should credit Sebastian Pokutta's Lemmata v1 entry *Exact Bell values and local visibility for the E₈ root correlations* (22 November 2026, https://lemmata.iol.berlin/modified-e8-bell, commit `bd73f94ac4181d47c5500ed97927a27bbec041d9`) as a prior Lean proof of the classical value 6104, the vector value 9240 and the ratio 165/109, while preserving the record's independent-proof claim and its "not a record" note based on the larger `K_G(8)` lower bound. Lean README lines 79-81 and 86-87 should add Pokutta's 22 November 2026 entry ahead of the 24 November kernel check and Butler's 26 November commit, and note that Pokutta's formal verification relies on computations (`native_decide`) under Lean v4.35.0 whereas the record's proof is kernel-evaluated with `decide +kernel`. |
| **Actual** | README.md:3 presents the determination as the record's own answer "exactly as Marton, Diviánszky, Bene and Vértesi posed the question" with no prior proof; README.md:32 cites only Butler's repository as another claim of 6104; `lean/README.md:79-81,86-87` lists only Butler's 26 November commit and the record's 24 November kernel check. |

## Proposed fix

Update `problems/e8-classical-bound/README.md` and `problems/e8-classical-bound/lean/README.md`; leave all theorem statements, proofs, Lean code, build instructions, and the "not a record" sentence about Davie and Reeds unchanged.

1. At `problems/e8-classical-bound/README.md:3`, add a priority/attribution sentence after the question statement and before or after the `K_G(8) >= 165/109` discussion: Sebastian Pokutta's Lemmata entry *Exact Bell values and local visibility for the E₈ root correlations*, v1, 22 November 2026, https://lemmata.iol.berlin/modified-e8-bell (commit `bd73f94ac4181d47c5500ed97927a27bbec041d9`), already proves the classical value 6104, the eight-dimensional vector value 9240 and the ratio 165/109 in Lean (Theorems 1-2), before the record's 24 November 2026 kernel check and before Butler's 26 November 2026 commit. State that the record gives an independent proof, kernel-evaluated with `decide +kernel` and without `native_decide`. Retain the sentence that the matrix certifies `K_G(8) >= 165/109` and is not a record because of the larger Davie and Reeds lower bound.
2. At `problems/e8-classical-bound/README.md:32`, add Pokutta's Lemmata entry to "Cited from the literature", citing the URL, v1 date (22 November 2026) and commit, and stating that its Lean formalization uses Lean v4.35.0 with `native_decide` computations while this record's formalization uses `decide +kernel`. Keep the bullets and dates for Marton et al., Designolle/Vértesi/Pokutta, Bene/Vértesi and Butler.
3. At `problems/e8-classical-bound/lean/README.md:75-81`, add a bullet under "Cited from the literature" for Pokutta's Lemmata entry `modified-e8-bell` (v1, 22 November 2026, commit `bd73f94ac4181d47c5500ed97927a27bbec041d9`; theorems `Lemmata.ModifiedE8Bell.exact_classical_value` and `exact_vector_value`; checked by computation under Lean v4.35.0 with `native_decide`; not run here), alongside the existing Butler bullet.
4. At `problems/e8-classical-bound/lean/README.md:86-87`, update the "dates set side by side" sentence to include Pokutta's v1 entry (22 November 2026), the record's kernel check of `thm:main` (24 November 2026) and Butler's first commit with the claim (26 November 2026), making clear that Pokutta's entry predates both.

## Acceptance criteria

- [ ] `problems/e8-classical-bound/README.md:3` cites Sebastian Pokutta, *Exact Bell values and local visibility for the E₈ root correlations*, Lemmata v1 (22 November 2026), https://lemmata.iol.berlin/modified-e8-bell, commit `bd73f94ac4181d47c5500ed97927a27bbec041d9`, as a prior Lean proof of the classical value 6104, the vector value 9240 and the ratio 165/109.
- [ ] README.md:3 states that Pokutta's 22 November 2026 proof predates both the record's 24 November 2026 kernel check and Butler's 26 November 2026 commit, while preserving the record's independent-proof claim and the "not a record" note about the larger Davie and Reeds lower bound.
- [ ] `problems/e8-classical-bound/README.md:32` lists Pokutta's Lemmata entry in the cited literature with its v1 date/commit and notes its Lean v4.35.0 `native_decide` computations versus the record's `decide +kernel` formalization.
- [ ] `problems/e8-classical-bound/lean/README.md:79-81` and `:86-87` include Pokutta's Lemmata entry and 22 November 2026 date alongside the Butler 26 November 2026 commit and the record's 24 November 2026 kernel check, with the date order clear.
- [ ] The record's theorem statements, proof text, Lean declarations, build instructions and independence claims remain unchanged.
