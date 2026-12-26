---
id: ISSUE-108
title: "pentablock-rational-dilation omits Pal-Tomar (arXiv:2612.14194v1, 9 December 2026), an independent proof of the failure of rational dilation on the pentablock and hexablock"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/pentablock-rational-dilation/README.md:3", "problems/pentablock-rational-dilation/pentablock-rational-dilation.pdf", "problems/pentablock-rational-dilation/lean/README.md:86", "README.md:60-61", "https://arxiv.org/abs/2612.14194", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record (catalogue date 4 December 2026) states at `problems/pentablock-rational-dilation/README.md:3` that its triple "answers the question of Pal and Tomar, whether every pentablock contraction dilates to a pentablock isometry, exactly as they posed it, with the answer no", quoting only Pal and Tomar's earlier arXiv:2309.15080v3. The research note (`problems/pentablock-rational-dilation/pentablock-rational-dilation.pdf`) opens "We answer a question of S. Pal and N. Tomar" and its bibliography ends at arXiv:2309.15080v3, arXiv:2507.14589v2 and arXiv:2610.17729.

Five days later, on 9 December 2026, Sourav Pal and Nitin Tomar posted *On rational dilation on two domains associated with the `μ`-synthesis*, arXiv:2612.14194v1 [math.FA], which establishes the failure of rational dilation on both the hexablock and the pentablock by a separate argument. The record's 4 December date predates that paper, so its own theorem and its answer to the Pal-Tomar question are not in question here; what is stale is the literature framing, which presents the answer as though only the 2023 question existed. The sibling record already credits the same 9 December paper: `problems/tetrablock-parrott-four-by-four/lean/README.md:88-89` lists Pal and Tomar, arXiv:2612.14194v1, for "Explicit counterexamples on the hexablock and the pentablock", so the omission is local to `pentablock-rational-dilation`.

This is a literature-status attribution issue, not a priority claim: the recommendation is to cite the 9 December paper as a later independent confirmation and to make clear that this record predates it.

The record's proof uses a `3×3` commuting triple with a rational spectral-set argument and no normal dilation, and Lean verifies that theorem. Nothing in the later Pal-Tomar paper changes those statements or the obstruction; the requested change is a citation and dating clarification in the prose, not a mathematical revision.

## Impact

Readers of `problems/pentablock-rational-dilation/README.md:3`, the research note's Section 1, `problems/pentablock-rational-dilation/lean/README.md:86,97` and the catalogue summary at `README.md:60-61` ("as Pal and Tomar guessed") are not told that Pal and Tomar themselves later proved failure of rational dilation on the pentablock (and the hexablock) in arXiv:2612.14194v1 (9 December 2026). The record's `3×3` witness, its rational spectral-set theorem, its Lean formalization, and its obstruction all remain valid and are untouched; the issue is the incomplete state of the literature and the unqualified "exactly as they posed it" wording. A reader comparing the pentablock and tetrablock records may also notice that only the tetrablock Lean notes cite the 9 December paper, which can suggest the pentablock claim is not covered by that result.

## Evidence

- `problems/pentablock-rational-dilation/README.md:3` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — "this answers the question of Pal and Tomar, whether every pentablock contraction dilates to a pentablock isometry, exactly as they posed it, with the answer no. They write that "it is unclear at this point if it succeeds on the pentablock" and that "our wild guess is that rational dilation fails on the pentablock" [Source paper, §1 and §7](https://arxiv.org/abs/2309.15080v3)". No mention of arXiv:2612.14194.
- `problems/pentablock-rational-dilation/pentablock-rational-dilation.pdf` — Abstract: "We answer a question of S. Pal and N. Tomar." Section 1 quotes Pal and Tomar [13] (arXiv:2309.15080v3), [14] (arXiv:2507.14589v2) and [12]; the reference list contains no 9 December 2026 entry. The PDF carries no date in its text.
- `problems/pentablock-rational-dilation/lean/README.md:86` — cites "Lemma 2.15, Theorems 7.5, 7.6 and Proposition 7.8 of Pal and Tomar" and Pal and Tomar, arXiv:2507.14589v2 (and lines 87 and 97 the hexablock propositions and resulting pentablock reading), with no reference to arXiv:2612.14194v1.
- `README.md:60-61` — "so rational dilation fails on the pentablock, as Pal and Tomar guessed." No citation to the 9 December 2026 proof.
- `problems/tetrablock-parrott-four-by-four/lean/README.md:88-89` — same commit: "Explicit counterexamples on the hexablock and the pentablock, and the derivation of the failure on the hexablock from Mandal and Ray's theorem: S. Pal and N. Tomar, arXiv:2612.14194v1." The repository therefore already lists the paper elsewhere.
- `https://arxiv.org/abs/2612.14194` — Sourav Pal and Nitin Tomar, *On rational dilation on two domains associated with the `μ`-synthesis*, submitted 9 December 2026. Abstract: "we establish the failure of rational dilation on the domains `H` and `P`" (hexablock and pentablock); it also gives necessary and sufficient conditions for an `H`-contraction to dilate to an `H`-isometry and recovers known results on `P`-contractions.
- Pal and Tomar's paper treats the hexablock `H` and the pentablock `P` together: its Theorem/result establishes failure of rational dilation on both, then characterizes when an `H`-contraction `(A, X_1, X_2, X_3)` dilates to an `H`-isometry with the last component the minimal isometric dilation of `X_3`, with an explicit construction. This is a different route to the pentablock failure from the record's `3×3` nilpotent witness and `AA^* + (1/4)SS^* = 2E_{11}` obstruction.
- The record's catalogue date is 4 December 2026, five days before arXiv:2612.14194v1, so the omission is a matter of updating literature status rather than correcting the record's own result or claiming priority. The record's own answer and proof are unchanged by the later paper, which is why the fix is a citation and date clarification rather than a change to any theorem statement.
- The note's reference [13] is the published Pal-Tomar pentablock paper, "Operators associated with the pentablock and their relations with biball and symmetrized bidisc", Ann. Fenn. Math. 51 (2026), 287-324 (quoted from arXiv:2309.15080v3); the bibliography also has [12] A. Pal and B. Paul, arXiv:2511.00838v1, [14] Pal and Tomar, arXiv:2507.14589v2, and [17] Su and Tomar, arXiv:2610.17729, but no entry dated after 4 December 2026.

## Reproduction

```sh
RAW=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2
curl -sL "$RAW/problems/pentablock-rational-dilation/README.md" | nl -ba | sed -n '3p'
curl -sL "$RAW/problems/pentablock-rational-dilation/lean/README.md" | nl -ba | sed -n '86p;97p'
curl -sL "$RAW/README.md" | nl -ba | sed -n '60,61p'
curl -sL "$RAW/problems/tetrablock-parrott-four-by-four/lean/README.md" | nl -ba | sed -n '88,89p'
curl -sL https://arxiv.org/abs/2612.14194 | grep -oE '<meta name="citation_(title|author|date)" content="[^"]+"|Submitted on [^<]+'
curl -sL https://arxiv.org/pdf/2612.14194 | pdftotext - - | grep -n -iE 'failure of rational dilation|hexablock|pentablock' | head -12
curl -sL "$RAW/problems/pentablock-rational-dilation/pentablock-rational-dilation.pdf" | pdftotext - - | grep -nE '\[1[2347]\]|2612\.14194|9 December|answer a question'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record should cite Pal and Tomar, *On rational dilation on two domains associated with the `μ`-synthesis*, arXiv:2612.14194v1 (9 December 2026), as a later independent proof of the failure of rational dilation on the pentablock and hexablock, and should state that the record (catalogue date 4 December 2026) predates it. The record's own `3×3` witness, rational spectral-set theorem, Lean statements and obstruction remain as stated. |
| **Actual** | `README.md:3`, the research note, `lean/README.md:86` and root `README.md:60-61` present the answer only against the 2023 question and the earlier Pal-Tomar papers, with no mention of arXiv:2612.14194v1; "exactly as they posed it" reads as if no later publication addressed the question. |

## Proposed fix

- In `problems/pentablock-rational-dilation/README.md:3`, keep the statement of the record's own theorem and obstruction, and add after the Pal-Tomar quotation a sentence such as: "The question was settled independently by S. Pal and N. Tomar, *On rational dilation on two domains associated with the `μ`-synthesis*, arXiv:2612.14194v1 (9 December 2026), who establish the failure of rational dilation on both the hexablock and the pentablock; this record (catalogue date 4 December 2026) predates that paper." Soften "exactly as they posed it" so it does not imply no later resolution exists.
- In `problems/pentablock-rational-dilation/lean/README.md`, add arXiv:2612.14194v1 to the literature list around line 86 (and update the "readings of the source" at line 97 if it discusses the transfer to the hexablock), and note that the reference is external context, not part of the Lean development.
- In the root `README.md:60-61`, keep the summary unchanged in substance and, if a citation is added, mention that Pal and Tomar also independently proved failure on the pentablock and hexablock (arXiv:2612.14194v1, 9 December 2026). Keep the existing sentence that the obstruction is the one known for the Euclidean ball, and do not add a priority claim for either work.
- In `problems/pentablock-rational-dilation/pentablock-rational-dilation.pdf` (or its source, which is not in this repository), add a dated note or reference entry for arXiv:2612.14194v1 stating that the note's answer predates the paper; do not alter the theorem statements, proofs or the obstruction.
- Do not change the record's theorem, its `3×3` witness, its rational spectral-set result, the Lean declarations, or the claim that the answer to the 2023 question is no.
- Once the README and note are updated, make sure the sibling record's existing reference to arXiv:2612.14194v1 (`problems/tetrablock-parrott-four-by-four/lean/README.md:88-89`) and the new pentablock reference use the same title and identifier, so the repository cites the paper consistently.
- Attribute the paper to Sourav Pal and Nitin Tomar with the exact title *On rational dilation on two domains associated with the `μ`-synthesis*, arXiv:2612.14194v1, 9 December 2026, and keep the record's existing 2023-question citations (arXiv:2309.15080v3, arXiv:2507.14589v2) in place.
- In the note's Section 1, a short dated footnote or endnote is sufficient: it should say that the question was answered in this note (4 December 2026) and independently by Pal and Tomar (arXiv:2612.14194v1, 9 December 2026), without changing the body's proof.

## Acceptance criteria

- [ ] `problems/pentablock-rational-dilation/README.md:3` cites Pal and Tomar, arXiv:2612.14194v1 (9 December 2026), for the independent proof of failure of rational dilation on the pentablock (and hexablock), and states that the record's 4 December 2026 date predates the paper.
- [ ] `problems/pentablock-rational-dilation/pentablock-rational-dilation.pdf` (or its source build) carries the same citation/dated note, with theorem claims and proofs unchanged.
- [ ] `problems/pentablock-rational-dilation/lean/README.md:86` (and the related scope/readings at line 97) mentions arXiv:2612.14194v1 as external literature, marked as not checked in Lean.
- [ ] Root `README.md:60-61` remains consistent with the updated literature status and does not imply that the 2023 question was unanswered after this record.
- [ ] The record's theorem, Lean declarations, and obstruction argument are unchanged; the framing is a later independent result, with no priority claim added.
- [ ] The citation uses the same title and identifier as the sibling tetrablock record's reference to arXiv:2612.14194v1.
