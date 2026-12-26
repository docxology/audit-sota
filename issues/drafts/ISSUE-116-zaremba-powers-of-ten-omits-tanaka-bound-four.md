---
id: ISSUE-116
title: "zaremba-powers-of-ten omits Tanaka's 21 December 2026 Hexagon claim of the bound-4 improvement"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/zaremba-powers-of-ten/README.md:3,13,26", "README.md:412", "https://hexagonmath.org/2612.05671v1", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record settles the cases $q=10^n$ ($n\ge1$) and $q=2\cdot10^n$ ($n\ge0$) of the strong form of Zaremba's conjecture with bound $5$: for every such $q$ there is an integer $a$ coprime to $q$ with all partial quotients of $a/q$ at most $5$. At `problems/zaremba-powers-of-ten/README.md:3`, `:13` and `:26`, and in the root summary at `README.md:412`, bound $5$ is presented as the record's result and the only earlier comparison for $10^n$ is Shulga's bound $9$; nothing about a bound-$4$ improvement appears.

That state-of-the-question framing is stale as of 21 December 2026. Toru Tanaka's preprint *The 4-Zaremba Bound on 5-Smooth Cones and Composite Power Sequences via Half-Integer Continuant Pair Folding* (Hexagon `hexagon:2612.05671v1`, <https://hexagonmath.org/2612.05671v1>, version 1 dated 21 December 2026; published timestamp `2026-12-21T22:38:22.457Z`; 15 pages) claims, building on the unrefereed bound-$5$ construction for powers of $10$ from this record (Continuable Intelligence, 2026), that $K(10^n)\le4$ and $K(2\cdot10^n)\le4$ for all $n\ge0$, improving the unrefereed bound $5$. Its reference 2 cites the Continuable Intelligence note pinned at commit `7ee92fce9b747dcb22562c5665475d63b4ad2e0e`. Tanaka's preprint is unrefereed, and its proof was not independently verified; the Hexagon page states that the text is primarily AI-generated, that no parts were checked or understood by any human, and claims Lean 4 kernel verification with 27,864 lines, standard axioms, no `sorry` or `native_decide`, and an MIT license at commit `c9e3c39`. The record's own bound-$5$ theorems remain true, predate Tanaka's claimed improvement, and are directly credited by it.

## Impact

Readers of `README.md:3,13,26` and the root summary at `README.md:412` will take bound $5$ to be the current best known bound for partial quotients of fractions with denominators $10^n$ and $2\cdot10^n$, will see Shulga's bound $9$ as the only earlier comparison, and will miss Tanaka's claimed bound-$4$ improvement and its direct reliance on this record. The defect is attribution and current-status framing, not correctness: this record's bound-$5$ theorem, its kernel-checked proof, and its historical position are unaffected.

## Evidence

- `problems/zaremba-powers-of-ten/README.md:3` — "We settle the case of the denominators $`q=10^n`$, $`n\ge1`$, and $`q=2\cdot10^n`$, $`n\ge0`$, of Zaremba's conjecture in its strong form: for each such $`q`$ there is an integer $`a`$ coprime to $`q`$ such that every partial quotient of $`a/q`$ is at most $`5`$."
- `problems/zaremba-powers-of-ten/README.md:13` — "The strong form is known for the powers of $`2`$, $`3`$, $`5`$ ... and of $`12`$ and $`18`$, as surveyed by Dubno; for $`10^n`$ the bound $`9`$ in place of $`5`$ follows from a theorem of Shulga." No bound-$4$ claim is cited.
- `problems/zaremba-powers-of-ten/README.md:26` — "The statements about the literature lie outside Lean. Cited: the known cases of the strong form as listed by Dubno, the theorem of Shulga, the algorithm of Dubno and the exponents of Komatsu." Tanaka is not cited.
- Root `README.md:412` — "For every $`n\ge1`$ some $`a`$ coprime to $`10^n`$ has all partial quotients of $`a/10^n`$ at most $`5`$, and the same holds for $`2\cdot10^n`$, $`n\ge0`$..." No mention of a bound-$4$ improvement.
- `https://hexagonmath.org/2612.05671v1` — Hexagon preprint `hexagon:2612.05671v1`, *The 4-Zaremba Bound on 5-Smooth Cones and Composite Power Sequences via Half-Integer Continuant Pair Folding*, Toru Tanaka, version 1 dated `2026-12-21`, published `2026-12-21T22:38:22.457Z`, 15 pages.
- Verified abstract: the paper says it builds on the unrefereed bound-$5$ construction for powers of $10$ (Continuable Intelligence, 2026) and proves $K(10^n)\le4$ and $K(2\cdot10^n)\le4$ for all $n\ge0$, improving the unrefereed bound $5$. Its reference 2 cites the Continuable Intelligence note pinned at commit `7ee92fce9b747dcb22562c5665475d63b4ad2e0e`.
- Hexagon page metadata for the preprint: primarily AI-generated text; human understanding: no parts; none checked or understood by any human; claimed Lean 4 kernel verification of 27,864 lines with standard axioms, zero `sorry`/`native_decide`, MIT license, commit `c9e3c39`.
- This is an unrefereed preprint claim, and its proof and claimed formal verification were not independently verified. The record's own bound-$5$ theorems and Lean proofs are independent of it.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git record
cd record
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/zaremba-powers-of-ten/README.md | sed -n '3p;13p;26p'
nl -ba README.md | sed -n '412p'

curl -sL https://hexagonmath.org/2612.05671v1 | grep -inE '2612\.05671|Toru Tanaka|2026-12-21|4-Zaremba|K\(10|Continuable|AI-generated|27,864|human' | head -30
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/zaremba-powers-of-ten/README.md:3,13,26` and the root summary at `README.md:412` should disclose that Tanaka's 21 December 2026 Hexagon preprint claims the bound-$4$ improvement $K(10^n)\le4$ and $K(2\cdot10^n)\le4$ for all $n\ge0$, building on this record's bound-$5$ construction. The disclosure should identify the preprint, date and Hexagon URL, characterize it as an unrefereed, primarily AI-generated preprint whose proof was not independently verified, and present the record's own bound-$5$ theorem as earlier, independent and valid. |
| **Actual** | `README.md:3,13,26` and root `README.md:412` state the bound $5$ without mentioning Tanaka's bound-$4$ claim; `README.md:13` mentions only Shulga's bound $9$ as an earlier bound for $10^n$, and `README.md:26` lists only the earlier literature. |

## Proposed fix

Update only status and literature prose in `problems/zaremba-powers-of-ten/README.md` (and, if the root summary is synchronized in the same change, `README.md:412`); preserve Theorems 1 and 2, the bound-$5$ statements, all Lean declarations, the base pairs, and the proof.

1. **`README.md:3`** — Keep the bound-$5$ theorem and scope sentence. Add a dated status note that Tanaka's unrefereed Hexagon preprint of 21 December 2026 (`hexagon:2612.05671v1`) claims $K(10^n)\le4$ and $K(2\cdot10^n)\le4$ for all $n\ge0$, building on this record's unrefereed bound-$5$ construction, and that the proof, described on the Hexagon page as primarily AI-generated with no human-checked parts, was not independently verified here.
2. **`README.md:13`** — Keep the historical comparison with Shulga's bound $9$ for $10^n$ and the small-exponent examples. After that sentence, add a dated note that Tanaka's 21 December 2026 preprint claims bound $4$ for both $10^n$ and $2\cdot10^n$, explicitly crediting this record's bound-$5$ construction, and qualify it as unrefereed and not independently verified.
3. **`README.md:26`** — Under the statements outside Lean, keep the existing cited list unchanged and add a dated bullet for Tanaka's Hexagon preprint, including title, identifier, URL, the claimed $K(10^n)\le4$ and $K(2\cdot10^n)\le4$, the direct credit to this record's bound-$5$ note at commit `7ee92fce9b747dcb22562c5665475d63b4ad2e0e`, and the unrefereed/AI-generated/not-independently-verified qualification. Do not present Tanaka's claimed Lean verification as checked here.
4. **Root `README.md:412`** — If the root catalogue summary is updated in the same pass, append one dated sentence noting Tanaka's unrefereed claimed bound-$4$ improvement and retaining bound $5$ as this record's theorem; otherwise leave the root summary unchanged and rely on the record README as the primary status.
5. Do not change Theorems 1 and 2, the bound-$5$ claim, the induction, the base pairs, any Lean statement or proof, or the historical statements about Shulga, Dubno and Komatsu.

## Acceptance criteria

- [ ] `problems/zaremba-powers-of-ten/README.md:3,13,26` cites Toru Tanaka, *The 4-Zaremba Bound on 5-Smooth Cones and Composite Power Sequences via Half-Integer Continuant Pair Folding*, Hexagon `hexagon:2612.05671v1`, 21 December 2026, with its URL.
- [ ] The text states Tanaka's claims $K(10^n)\le4$ and $K(2\cdot10^n)\le4$ for all $n\ge0$, including $n=0$ for $2\cdot10^n$, and notes that the preprint credits this record's unrefereed bound-$5$ construction (reference 2, commit `7ee92fce9b747dcb22562c5665475d63b4ad2e0e`).
- [ ] Every mention qualifies Tanaka's work as an unrefereed preprint whose proof was not independently verified, and records the Hexagon page's statement that the text is primarily AI-generated and no parts were human-checked; no wording presents its claimed Lean verification as independently checked.
- [ ] The record's bound-$5$ Theorems 1 and 2 and their kernel-checked proof remain unchanged and are still presented as valid for $q=10^n$ and $q=2\cdot10^n$; Shulga's bound $9$ remains as a historical comparison.
- [ ] If the root summary is edited, `README.md:412` preserves the record's bound-$5$ theorem and adds only a dated, qualified reference to Tanaka's claimed bound-$4$ improvement; no Lean file is changed.

## Notes / uncertainty

The source existence, title, author, Hexagon identifier, 21 December 2026 version date, publication timestamp, page count, abstract claims, reference 2 commit, and page metadata on AI generation, human checking, and claimed Lean verification were verified from the Hexagon page. The bound-$4$ proof, the equality or sharpness of the bound, and the claimed Lean kernel verification were not independently verified; the issue asks only for a dated, qualified citation, not for endorsement of Tanaka's claim.
