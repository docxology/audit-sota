---
id: ISSUE-146
title: "five-point-fuglede Lean README keeps the bipyramid constant as a next question"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/five-point-fuglede/lean/README.md:100-101"
  - "problems/five-point-fuglede/GUIDE.pdf (p. 5, Section 8(b))"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/five-point-fuglede/lean/README.md:100-101` lists as the next question whether `(1 + √33) / 4` is also an upper bound for the eigenvalues `0, 1, -1, i√3, -i√3`:

> * Whether `(1 + √33) / 4` is also an upper bound for the eigenvalues `0, 1, -1, i√3, -i√3` is the next
>   question.

`problems/five-point-fuglede/GUIDE.pdf` p. 5, Section 8(b), repeats the same question as a further question: “Is (1+√33)/4 also an upper bound for the single set {0, ±1, ±i√3}, that is, is it in K({0, ±1, ±i√3}, n) for all n?”

The same-collection companion record `bipyramid-fuglede` settles exactly this constant: `problems/bipyramid-fuglede/README.md:3` states that for normal matrices of every order with eigenvalues among `S = {0, 1, -1, i√3, -i√3}`, the least `c` with `‖A*X − XA*‖ ≤ c‖AX − XA‖` is `t = (1+√33)/4`, and order five already needs it. Its Lean theorem `BipyramidFuglede.least` (`problems/bipyramid-fuglede/lean/BipyramidFuglede/Main.lean:42`) proves `IsLeast {c : ℝ | ∀ n, c ∈ spectrumConstants bipyramidSet n} t`. The S-specific question in the five-point Lean README and GUIDE is therefore already answered; only the universal question `c₅ = (1+√33)/4` (whether every five-point spectrum has least constant at most `t`) remains open, which is also what the research note's scope section asks.

## Impact

A reader of `five-point-fuglede/lean/README.md` or `GUIDE.pdf` is told that an explicitly named spectrum's upper-bound question is “the next question,” when the same collection's `bipyramid-fuglede` record already proves the exact least constant for that spectrum (and attains it in order five). The five-point record's own bracket theorems and Lean proofs are unaffected; this is a stale state-of-the-question and attribution disclosure.

## Evidence

- `problems/five-point-fuglede/lean/README.md:100-101` — “* Whether `(1 + √33) / 4` is also an upper bound for the eigenvalues `0, 1, -1, i√3, -i√3` is the next question.”
- `problems/five-point-fuglede/GUIDE.pdf` p. 5, Section 8(b) — “Further questions. … (b) Is (1+√33)/4 also an upper bound for the single set {0, ±1, ±i√3}, that is, is it in K({0, ±1, ±i√3}, n) for all n?”
- `problems/bipyramid-fuglede/README.md:3` — “for normal matrices $`A`$ of every order with eigenvalues among $`S=\{0,1,-1,i\sqrt3,-i\sqrt3\}`$, the least $`c`$ with $`\|A^*X-XA^*\|\le c\|AX-XA\|`$ for all $`X`$ is $`t=\tfrac{1+\sqrt{33}}4`$, order five already needs it”.
- `problems/bipyramid-fuglede/lean/BipyramidFuglede/Main.lean:42` — `theorem least : IsLeast {c : ℝ | ∀ n, c ∈ spectrumConstants bipyramidSet n} t :=`.
- `problems/bipyramid-fuglede/README.md:17` — “Whether $`c_5=t`$, that is, whether every five-point set has least constant at most $`t`$, is the next question.” This confirms that only the universal `c₅` question is still open in the companion record.
- The companion `bipyramid-fuglede` record is in the same public collection and dated 11 December 2026 (same day as the five-point record).

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/five-point-fuglede/lean/README.md | sed -n '98,104p'
nl -ba problems/bipyramid-fuglede/README.md | sed -n '3p;17p'
nl -ba problems/bipyramid-fuglede/lean/BipyramidFuglede/Main.lean | sed -n '42,43p'
pdftotext -f 5 -l 5 -raw problems/five-point-fuglede/GUIDE.pdf - | grep -n -A9 'Further questions'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The five-point Lean README and GUIDE cite the companion `bipyramid-fuglede` exact-constant theorem for the spectrum `{0, 1, -1, i√3, -i√3}` and retain only the universal `c₅` question as open. |
| **Actual** | Both the Lean README at lines 100-101 and `GUIDE.pdf` p. 5 Section 8(b) present the already-settled single-spectrum upper-bound question as a next/further question and do not cite `bipyramid-fuglede`. |

## Proposed fix

In `problems/five-point-fuglede/lean/README.md`, replace the `S`-specific next-question bullet at lines 100-101 with a citation to the companion `bipyramid-fuglede` record and its exact-constant theorem (`BipyramidFuglede.least` / `problems/bipyramid-fuglede/README.md:3`), noting that the least constant for `{0, 1, -1, i√3, -i√3}` is `t = (1+√33)/4` in every order. Retain only the universal question “the value of `c₅` is the next question” (line 99) as open. Update `GUIDE.pdf` p. 5 Section 8(b) accordingly to remove or mark the `S`-specific question as resolved. No theorem, proof, or Lean source change is required.

## Acceptance criteria

- [ ] `five-point-fuglede/lean/README.md` no longer lists the `{0, 1, -1, i√3, -i√3}` upper-bound question as open and cites the companion `bipyramid-fuglede` exact-constant result.
- [ ] `GUIDE.pdf` Section 8(b) is consistent and only the universal `c₅` question (and other genuinely open items) remain.
- [ ] No theorem, proof, or Lean source is changed.

## Notes / uncertainty

The companion `bipyramid-fuglede` record is in the same public collection and predates or matches the five-point record's date; this is a state-of-the-question/attribution correction, not a priority dispute. The five-point record's own bracket and bordering theorems remain valid. Only the universal `c₅ = (1+√33)/4` question should remain open in the scope list.
