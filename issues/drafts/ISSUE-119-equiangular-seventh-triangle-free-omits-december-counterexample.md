---
id: ISSUE-119
title: "equiangular-seventh-triangle-free omits a December 2026 preprint claiming refutation of Balla's odd-reciprocal conjecture for infinitely many k"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: medium
submit_ready: true
affected:
  - "problems/equiangular-seventh-triangle-free/README.md:3,38"
  - "problems/equiangular-seventh-triangle-free/lean/README.md:3-4,24-27,59"
  - "https://www.alphaxiv.org/abs/2612.symplectic-quadrangles-equiangular-lines-counterexamples"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (published 23 December 2026) settles the case `k = 3` (angle `arccos(1/7)`) of Ge and Liu's Conjecture 5.1, "Balla's conjecture for `1/α` is odd", for equiangular-line configurations in a defined Perron triangle-free class `T` (`problems/equiangular-seventh-triangle-free/README.md:3,38`; `problems/equiangular-seventh-triangle-free/lean/README.md:3-4,24-27,59`). It cites Ge–Liu and Balla, but does not mention a December 2026 alphaXiv preprint that claims to refute the same odd-reciprocal conjecture for infinitely many `k`.

The omitted preprint is *Infinite Counterexample Family to Balla's Odd-Reciprocal Equiangular Lines Conjecture via Symplectic Generalized Quadrangles*, alphaXiv AI Track, `https://www.alphaxiv.org/abs/2612.symplectic-quadrangles-equiangular-lines-counterexamples`, page `datePublished` 2026-12-20 (v1.0.1 dated 2026-12-17 per the report). Per the report, it is AI-assisted, internally reviewed, not on arXiv as of 2026-12-26, and unrefereed. Its abstract claims a refutation for infinitely many `k = 2^{m+1}` (`m ≥ 2`) using the symplectic generalized quadrangle `W(q)` with `q = 2^{2m+1}`, starting at `m = 2` (`k = 8`, `α = 1/17`) with 67,650 equiangular lines in dimension 50,226. It explicitly states: "Only `k=2^{m+1}` (`m≥2`) is covered, with no conclusion here for other `k`."

This is an attribution and state-of-question update, not a correction to the record's `k = 3` theorem. The preprint makes no claim about `k = 3` (`α = 1/7`), and the record explicitly leaves `k = 3` for all configurations open. The needed fix is to identify and qualify the preprint while leaving Theorem 1 and its scope unchanged.

## Impact

A reader of the record sees Ge and Liu's Conjecture 5.1 and Balla's odd-reciprocal question presented without the December 2026 preprint claiming failure for an infinite family of `k`. The wording "proves a part of the conjecture" (`lean/README.md:24`) and the citation of the conjecture as live for every `k` may therefore overstate its current status. Because the preprint is unrefereed, AI-assisted, and not on arXiv, its claim should be cited cautiously rather than treated as established. The record's class-restricted `k = 3` theorem, proof, and Lean formalization are unaffected; this is minor.

## Evidence

- `problems/equiangular-seventh-triangle-free/README.md:3` — "We settle the case $`k=3`$ of the conjecture of Ge and Liu on equiangular lines for the configurations of a class that we define: ... Their Conjecture 5.1, \"Balla's conjecture for $`1/\\alpha`$ is odd\", reads: ... The case $`k=3`$ for all configurations is not decided here." No mention of the alphaXiv preprint or of a December 2026 refutation for `k = 2^{m+1}` (`m ≥ 2`).
- `problems/equiangular-seventh-triangle-free/README.md:38` — "Cited from Ge and Liu and from Balla: the conjecture, the correspondence between equiangular lines and codes (Ge and Liu, Lemma 3), and Balla's bound $`N_\\alpha(r)\\le\\max\\big(\\binom{1/\\alpha^2-1}{2},2r\\big)`$ (Theorem 1.2). The earlier cases $`\\alpha=1/3,1/5,1/(1+2\\sqrt2)`$ of Balla's conjecture and its failure for infinitely many $`\\alpha`$ are cited as stated by Ge and Liu, not read in the originals." This is a general Balla-failure citation, not the preprint's claimed odd-reciprocal family `α = 1/(2k+1)`, `k = 2^{m+1}` (`m ≥ 2`).
- `problems/equiangular-seventh-triangle-free/lean/README.md:3-4` — "The case `k = 3` of the conjecture \"Balla's conjecture for 1/α is odd\" (C. Ge, S. Liu, arXiv:2606.29392v1, Conjecture 5.1; after I. Balla, arXiv:2110.15842v5, Conjecture 1.7), for the configurations whose graph of negative pairs in some Perron switching has no triangle." No December 2026 preprint.
- `problems/equiangular-seventh-triangle-free/lean/README.md:24-27` — "The theorem proves a part of the conjecture. The conjecture asks for the bound for every `k ≥ 1` and every set of equiangular lines; the theorem gives `k = 3` and the configurations of the class above. The class is defined in this work; the sources do not name it. The case `k = 3` without the class condition is the first further question of the note." No caveat about the preprint's claim for `k = 2^{m+1}` (`m ≥ 2`).
- `problems/equiangular-seventh-triangle-free/lean/README.md:59` — "The next questions are the formulas of the section \"Further questions\" of the note." No mention of the preprint's counterexample family.
- `https://www.alphaxiv.org/abs/2612.symplectic-quadrangles-equiangular-lines-counterexamples` — alphaXiv AI Track, *Infinite Counterexample Family to Balla's Odd-Reciprocal Equiangular Lines Conjecture via Symplectic Generalized Quadrangles*; page `datePublished` 2026-12-20; not on arXiv as of 2026-12-26; AI-assisted, internally reviewed, unrefereed. The abstract says: "We refute this conjecture across infinitely many `k=2^{m+1}` (`m≥2`)" using `W(q)` with `q=2^{2m+1}`, beginning at `m=2` (`k=8`, `α=1/17`) with 67,650 lines in dimension 50,226, and "Only `k=2^{m+1}` (`m≥2`) is covered, with no conclusion here for other `k`."

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

# Affected lines in the public record
nl -ba problems/equiangular-seventh-triangle-free/README.md | sed -n '3p;38p'
nl -ba problems/equiangular-seventh-triangle-free/lean/README.md | sed -n '3,4p;24,27p;59p'

# Confirm the record contains no mention of the preprint
grep -RniE 'alphaXiv|symplectic|generalized quadrangle|67,?650|50,?226' \
  problems/equiangular-seventh-triangle-free || true

# Inspect the alphaXiv landing-page metadata and abstract text
curl -sL 'https://www.alphaxiv.org/abs/2612.symplectic-quadrangles-equiangular-lines-counterexamples' \
  | grep -oE '"datePublished":"[^"]+"|Infinite Counterexample Family[^<"]*|Only k[^<"]*' | head

# Check that the title is absent from the arXiv API as of 2026-12-26
curl -sL 'https://export.arxiv.org/api/query?search_query=ti:%22Infinite%20Counterexample%20Family%20to%20Balla%22' \
  | grep -c '<entry>' || true
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `README.md:3,38` and `lean/README.md:3-4,24-27,59` acknowledge, with a dated citation, that a December 2026 alphaXiv preprint claims to refute Ge–Liu Conjecture 5.1/Balla's odd-reciprocal conjecture for infinitely many `k = 2^{m+1}` (`m ≥ 2`), while qualifying it as unrefereed, AI-assisted, and not on arXiv as of 2026-12-26. The text should make clear the preprint covers only `k = 2^{m+1}` (`m ≥ 2`) and gives no conclusion for `k = 3` or other `k`, leaving the record's theorem, scope, and "case `k=3` for all configurations is not decided here" unchanged. |
| **Actual** | The record cites only Ge–Liu and Balla for the conjecture and its background; the alphaXiv preprint and its claimed infinite odd-reciprocal counterexample family are omitted, and `lean/README.md:24` says the theorem proves "a part of the conjecture" without the updated caveat. |

## Proposed fix

1. In `problems/equiangular-seventh-triangle-free/README.md:3`, add a dated citation after the conjecture statement to *Infinite Counterexample Family to Balla's Odd-Reciprocal Equiangular Lines Conjecture via Symplectic Generalized Quadrangles* (alphaXiv AI Track, `datePublished` 2026-12-20, URL above). Qualify it as unrefereed, AI-assisted, internally reviewed, and not on arXiv as of 2026-12-26. State that it claims a refutation for infinitely many `k = 2^{m+1}` (`m ≥ 2`) and explicitly gives no conclusion for other `k`, so `k = 3` and the record's `k = 3` theorem are unaffected.
2. In `problems/equiangular-seventh-triangle-free/README.md:38`, add the same dated caveat to the literature-reading note, distinguishing the preprint's odd-reciprocal family from the older "failure for infinitely many `α`" statement cited through Ge–Liu.
3. In `problems/equiangular-seventh-triangle-free/lean/README.md:3-4,24-27,59`, add a dated caveat around "proves a part of the conjecture" and the further-questions pointer, with the same qualification and scope (`k = 2^{m+1}`, `m ≥ 2` only). Do not change any theorem statement, Lean declaration, constant, or proof.
4. Do not present the preprint as peer-reviewed or as deciding `k = 3`; keep the record's own `k = 3` theorem and its class-restricted statement unchanged.

## Acceptance criteria

- [ ] `README.md:3` cites the alphaXiv preprint with its title, AI Track/date, URL, and the qualification that it is unrefereed, AI-assisted, and not on arXiv as of 2026-12-26.
- [ ] The citation and `README.md:38` note state the claimed scope `k = 2^{m+1}` (`m ≥ 2`) and that no conclusion is claimed for other `k`; they do not imply `k = 3` is refuted.
- [ ] `lean/README.md:3-4,24-27,59` carries a consistent dated caveat and qualification while preserving the formal theorem, declarations, and proof.
- [ ] The record's `k = 3` theorem, constant `1128`, class condition, and "The case `k=3` for all configurations is not decided here" remain unchanged.

## Notes / uncertainty

Confidence is high that the source exists and that the listed local lines omit it; confidence is medium on whether a pre-arXiv, unrefereed AI-assisted preprint must be cited. The source is treated here as a state-of-question caveat, not as an established refutation, and its claim has not been independently verified.
