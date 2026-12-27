---
id: ISSUE-176
title: "harmonic-interval-connected and harmonic-interval-comparable state the same Erdős 288 frontier without cross-linking the companion's localization reduction"
severity: minor
priority: P3
category: docs
labels: ["documentation", "provenance", "lean"]
confidence: high
submit_ready: true
affected:
  - "problems/harmonic-interval-connected/lean/README.md:79-81"
  - "problems/harmonic-interval-connected/README.md:3,22"
  - "problems/harmonic-interval-connected/lean/HarmonicConnected/Statement.lean:33-49"
  - "problems/harmonic-interval-comparable/README.md:17-29"
  - "problems/harmonic-interval-comparable/lean/README.md:27-29,103-107"
  - "problems/harmonic-interval-comparable/lean/HarmonicComparable/Next.lean:125-127"
  - "README.md:395-396,407-408"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/harmonic-interval-connected/lean/README.md:79-81` states the next question as finiteness of separated intervals `(c, d, e, B)` with `1 ≤ c ≤ d`, `d + 1 < e ≤ B`, and `∑_{m=c}^{d} 1/m + ∑_{m=e}^{B} 1/m ∈ ℕ`. `problems/harmonic-interval-comparable/lean/README.md:103-107` and `problems/harmonic-interval-comparable/lean/HarmonicComparable/Next.lean:125-127` state the next question as finiteness of `Q K` for some `K`, with `finite_iff_exists_Q` proving `SolSet.Finite ↔ ∃ K, (Q K).Finite`; comparable's Theorem 2 (`problems/harmonic-interval-comparable/README.md:19`) localizes all but finitely many pairs of `erdos_288` to the `K`-local form.

These are equivalent remaining finiteness questions: intersecting and adjacent disjoint pairs are finite by connected Theorem 1(a) at `k = 2` (`StatementConnected`; intersecting pairs are also part (b), `StatementTwo`), so finiteness of connected's separated set is equivalent to finiteness of the whole solset and hence to finiteness of some `Q K` by comparable's `finite_iff_exists_Q`. Neither record's READMEs nor Lean READMEs cross-link the other, and the root catalogue entries (`README.md:396,408`) do not mention the companion relation, localization, or the equivalent frontier. Connected `README.md:22` notes only that part (b) follows from part (a) with `k = 2`.

## Impact

Readers comparing the two records may think their next questions are different open problems and miss that comparable's localization theorem and `finite_iff_exists_Q` reduce the Erdős 288 frontier to the same separated-intervals finiteness question; conversely, connected's record does not point readers to the localization reduction and `Q K` formulation. This is a documentation/cross-link defect; no theorem or proof is wrong.

## Evidence

- `problems/harmonic-interval-connected/lean/README.md:79-81` — “### Next question” / “Two separated intervals: is the set of `(c, d, e, B)` with `1 ≤ c ≤ d`, `d + 1 < e ≤ B` and `∑_{m=c}^{d} 1/m + ∑_{m=e}^{B} 1/m ∈ ℕ` finite? Stated in Section 5 of the note.”
- `problems/harmonic-interval-connected/README.md:22` — “Part (b) follows from part (a) with $`k=2`$, since two intersecting intervals have an interval as their union.”
- `problems/harmonic-interval-comparable/README.md:19,29` — “**Theorem 2.** For every $`K\ge0`$, all but finitely many pairs of $`\mathcal S`$ are $`K`$-local.” / “Then $`\mathcal S`$ is finite exactly when $`\mathcal Q_K`$ is finite for some $`K`$, and then $`\mathcal Q_K`$ is finite for every $`K`$. Whether some $`\mathcal Q_K`$ is finite is the next question.”
- `problems/harmonic-interval-comparable/lean/README.md:104-107` — “Is there `K` such that the set of `(c, d, a, B)` with `1 ≤ c ≤ d < a ≤ B`, `2c ≤ d`, `2 (B - a + 1) < d`, `B > d ^ K` and `H(c, d) + H(a, B) ∈ ℕ` is finite? By `localization` and the definition of `LocalForm`, the set of `erdos_288` is finite exactly when this set is finite for some `K`, and then it is finite for every `K` (`finite_iff_exists_Q`, `finite_Q_of_finite`; the set is `Q K`).”
- `problems/harmonic-interval-comparable/lean/HarmonicComparable/Next.lean:125-127` — `theorem finite_iff_exists_Q : SolSet.Finite ↔ ∃ K, (Q K).Finite := by`; `SolSet` and `Q K` are defined at lines 23-32, and `Localization.lean:149` proves `localization K`.
- `README.md:396,408` — catalogue entries for comparable and connected; neither mentions localization, the companion relation, or the equivalent frontier.
- Cross-record link search: grep of `problems/harmonic-interval-connected/README.md` and its `lean/README.md` finds no mention of comparable/localization/`Q_K`; grep of `problems/harmonic-interval-comparable/README.md` and its `lean/README.md` finds no mention of harmonic-interval-connected (apart from copied `StatementConnected` declaration names in the Lean file table); `pdftotext` of both note PDFs finds no cross-mention.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/harmonic-interval-connected/lean/README.md | sed -n '79,81p'
nl -ba problems/harmonic-interval-connected/README.md | sed -n '3p;22p'
nl -ba problems/harmonic-interval-comparable/README.md | sed -n '19p;29p'
nl -ba problems/harmonic-interval-comparable/lean/README.md | sed -n '27,29p;103,107p'
nl -ba problems/harmonic-interval-comparable/lean/HarmonicComparable/Next.lean | sed -n '23,32p;125,127p'
nl -ba README.md | sed -n '395,396p;407,408p'
rg -n 'comparable|localization|Q_K|Q K' problems/harmonic-interval-connected/README.md problems/harmonic-interval-connected/lean/README.md || true
rg -n 'harmonic-interval-connected' problems/harmonic-interval-comparable/README.md problems/harmonic-interval-comparable/lean/README.md || true
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Connected's Lean README Next question (lines 79-81) and root catalogue entries (`README.md:395-396,407-408`) note that companion harmonic-interval-comparable proves localization and that its `Q_K` finiteness question (`finite_iff_exists_Q`) is equivalent to the separated-intervals question via connected Theorem 1(a)-(b) at `k = 2` (`StatementConnected`/`StatementTwo`). Comparable's README, Lean README Next question (lines 103-107), and root catalogue state that the remaining `Q_K` question is the same Erdős 288 frontier as connected's separated-intervals question and link the connected record; the link is reciprocal. |
| **Actual** | Both records present their next questions separately with no cross-reference in the READMEs, Lean READMEs, notes, or root catalogue; root catalogue line 396 mentions Erdős Problem 288 but not the companion relation, localization, or equivalent frontier. |

## Proposed fix

In `problems/harmonic-interval-connected/lean/README.md` (Next question, lines 79-81) and the root/site catalogue entries (`README.md:395-396,407-408`), add a note that companion `harmonic-interval-comparable` proves localization (all but finitely many Erdős 288 pairs are `K`-local) and that its `Q_K` finiteness question (`finite_iff_exists_Q`) is equivalent to the separated-intervals question: intersecting and adjacent disjoint pairs are finite by connected Theorem 1(a)-(b) at `k = 2` (`StatementConnected`/`StatementTwo`, also copied as `two_finite` in comparable), so finiteness of connected's separated set is equivalent to finiteness of the whole solset and hence to finiteness of some `Q_K`. In `problems/harmonic-interval-comparable/README.md`, `problems/harmonic-interval-comparable/lean/README.md` (Next question lines 103-107), and the root/site catalogue, state that the remaining `Q_K` question is the same Erdős 288 frontier as connected's separated-intervals question and link the connected record; add the reciprocal link in `problems/harmonic-interval-connected/README.md` and its Lean README. Do not change theorem statements, proofs, or Lean declarations.

## Acceptance criteria

- [ ] Connected's Lean README Next question (lines 79-81) and root catalogue entries explain the equivalence with comparable's localization and `Q_K` question, using connected Theorem 1(a)-(b) at `k = 2` (`StatementConnected`/`StatementTwo`) plus comparable's `finite_iff_exists_Q`.
- [ ] Comparable's README (lines 19,29), Lean README Next question (lines 103-107), and root catalogue entry state that the remaining `Q_K` question is the same Erdős 288 frontier as connected's separated-intervals question and link connected.
- [ ] Reciprocal links appear in both records' README/Lean README surfaces (including connected's README), and no theorem statement, proof, or Lean source changes.

## Notes / uncertainty

Checked at commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` against both READMEs, both Lean READMEs, `Next.lean`, and `pdftotext` extracts of both research-note PDFs. The equivalence uses connected Theorem 1(a) at `k = 2` (which covers both intersecting and adjacent disjoint pairs whose union is an interval; intersecting pairs are also part (b)/`StatementTwo`), not Theorem 1(b) alone, together with comparable's localization and `finite_iff_exists_Q`. No claim is made that either finiteness question is settled; the issue is only missing cross-links and the missing statement of equivalence. No Lean declaration or proof changes are requested.
