# Chunk 03 audit — 10 records

**Chunk:** `chunk-03` · **Audited:** 2026-12-24 · **Schema:** [AUDIT_SCHEMA.md](../AUDIT_SCHEMA.md) · **Data:** [chunk-03.json](chunk-03.json)
**Source snapshot:** `/Volumes/GitVault/Local/tmp/sota-source` at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` (read-only)
**Methods applied (all 7, each named in finding `method_ids`):** `critical_review.claim_evidence_audit`, `critical_review.citation_integrity_review`, `critical_review.reproducibility_assessment`, `critical_review.logical_coherence_review`, `osint_integrity.claim_provenance_verification`, `research_methods.evidence_grading`, `research_methods.analytic_confidence_assessment`.

## Summary table

| id | verdict | severity | confidence | one-line |
|---|---|---|---|---|
| bcmp-k5-binary-simulation | supported | low | high | Summary matches README Result and 4/4 Lean links resolve; proof and priority framing are transparently scoped; static checks clean but no kernel rebuild. |
| bcmp-k6-profile-tower | supported | low | high | Profile-tower theorem and replacement statements match 4/4 Lean links; priority and outside-Lean reliance are disclosed; only gaps are an unlinked thesis and no kernel rebuild. |
| bcmp-k7-hs-memory | supported | low | high | Exact s+1 memory lower bound for H_s and its binary game matches 3/3 Lean links; source scheme credited and class scoped narrower; no kernel rebuild. |
| bcmp-k8-residual-index | supported | low | high | Residual-index equivalence matches README and 4/4 Lean links; record explicitly does not decide Conjecture 19 and dates its novelty search; no kernel rebuild. |
| big-match-two-horizons | supported_with_caveats | low | high | Summary matches README limits and full-history value; 3/3 Lean links resolve; source PDF resolution status is inconsistent and authors are uncredited in the site map. |
| binary-rota-basis-ranks-four-five | supported_with_caveats | medium | high | Ranks <=4 and rank-5 reduction match 86 Lean links, but no CI success evidence exists for its 36k-line root and the catalogue summary understates conditionality and omits ranks <=4. |
| binary-tree-minors-in-bipartite-doubles | supported_with_caveats | low | high | Two theorems match 2/2 Lean links and proof outline; scope limited to symmetric doubles vs broader conjecture; no Statement.lean, site attribution missing, no kernel rebuild. |
| bipartite-three-moves | minor_issues | low | high | Theorems 1-3 match 4/4 Lean links and source attribution, but the catalogue summary mischaracterizes the criterion's roof/zigzag tests and omits the declared-round cost definition. |
| bipyramid-fuglede | supported_with_caveats | low | high | Three-part theorem matches 4/4 Lean links and certificate identities; companion-result and source dependencies disclosed; site attribution map lacks credited names and no kernel rebuild. |
| block-jacobi-lieb-thirring | supported_with_caveats | low | high | Four-part block inequality and sharp constants match 4/4 Lean links; prior scalar work and bounded novelty search disclosed; source link resolution skipped and site attribution missing. |

**Totals:** 10 records; verdicts: 4 supported, 5 supported_with_caveats, 1 minor_issues, 0 material_issues/unverifiable. Severity: 1 medium, 9 low. All 10 summary-accuracy checks are `match` except `binary-rota-basis-ranks-four-five` (`partial`) and `bipartite-three-moves` (`partial`).

## Notable issues

1. **No kernel re-build for any record at the pinned commit.** CI coverage marks 9/10 roots `ancestor-reused` (successful run 48877345746 at `7ee92fc`) and `binary-rota-basis-ranks-four-five/lean` `no_success_evidence` (added in `00d8007` where run 51430986641 failed; pinned `fa9259a` run cancelled, group 1 cancelled). Local audit tools are Lean v4.35/v4.36, not v4.33.1, and `kernel_recheck_performed=false`. All Lean links/static checks are therefore static-source evidence only.
2. **`binary-rota-basis-ranks-four-five` — medium.** 107 files / 36,421 lines with 3,367 `decide` occurrences and **no successful CI build ever recorded for its root**; the "proved in Lean / kernel checked" claim is uncorroborated by execution. Separately, the catalogue title omits the proved ranks <=4 result, and the catalogue summary turns a conditional reduction (two open occupancy hypotheses `DoublyOccupiedStatement`/`SinglyOccupiedStatement`) into "suffice to settle ... hence the binary rank-five case". README is transparent (lines 3, 20, 36, 69).
3. **`bipartite-three-moves` — low.** Catalogue summary says "interval and greatest-feasible-set tests", but Theorem 1 uses interval, four roof tests and two zigzag tests (README:15), with greatest-feasible-set as the fixed-point computation. Also `46|V|^4` counts "declared rounds", a nonstandard cost model defined only at README:21 (excludes in-round work, set ops and storage; returns no sequence); the summary repeats the term without the definition.
4. **Citations and attributions.**
   - Source arXiv metadata resolved and matched README attributions for 2611.10136 (Bojańczyk, Casares, Manthe, Parys — k5/k6/k7/k8), 1602.08912 (Le Roux, Pauly — k8), 2604.24132 (Cardinal et al. — bipartite-three-moves), 1611.01593 (Aleksandrov, Peller — bipyramid), 2612.11136 (E. Ercan), 2612.13854 (M. Kühn) and Zenodo DOIs (Correia; Uyar) — binary-rota.
   - CV skipped resolution for `math/0702388v2` (block-jacobi) and `arxiv.org/html/1610.03766v1` (binary-tree-minors); manual arXiv API checks confirmed Damanik/Killip/Simon and de Berg/Jansen/Mukherjee titles/authors respectively.
   - `big-match-two-horizons`: CV/CP-06 marks the pure.au.dk PDF unresolved, while `citation_cache.json` shows HEAD 200 (`application/pdf`); PDF content (title/authors/§5.2) not read. Inconsistency should be reconciled.
   - **CP-04 author_mismatch on `binary-rota-basis-ranks-four-five` → arXiv:2612.11136v1 is a sentence-window false positive**: README correctly attributes Theorem A to E. Ercan at lines 20 and 69; the flagged names (Chan, Cheung, Kirchweger, Scheucher) belong to the sentence about ranks 3/4.
   - **Site attribution gap (CI-04):** 5/10 records (big-match, binary-rota, binary-tree-minors, bipyramid, block-jacobi) have no credited name in the site evidence/authors map despite naming external authors in README.
   - Cited-not-read items are explicitly disclosed where present (binary-rota 1 sentence, bipartite 2, block-jacobi 1); all others report 0 cited-not-read mentions.

## Per-record notes

- **bcmp-k5-binary-simulation** — Binary simulation (arbitrary `D`, `Q`, `k`, memory equivalence for both players) and Prop 41 on binary tree match 4 Lean links (`Main.lean:25,34,46`, `Memory.lean:378`); both theorems no sorry/admit/axiom/native_decide. Companion BCMPK2 modules copied (disclosed README:27); source's exact "without proof" sentence not verified. Priority framed as "a precise form stated by us".
- **bcmp-k6-profile-tower** — `W3'(σ) ⊆ W3 ∈ Bool_{2|Q|+2}` and replacement theorems match 4 links (`Main.lean:62`, `Next.lean:29,113,151`); open replacement question explicitly stated as proposition, not asserted. Manthe thesis cited without URL/DOI (README:35) is the remaining locator gap.
- **bcmp-k7-hs-memory** — H_s + binary game lower bound `c(n)≥n` matches 3 links (`Main.lean:14`, `Bound.lean:27,43`). Scope narrower than source Remark 20 and lower-bound scheme credited to Lemma 42; companion BCMPK5 modules copied.
- **bcmp-k8-residual-index** — Theorem 3, Corollary 4, Proposition 5 and Prop 15 equivalence match 4 links (`Backward.lean:209,221`, `Consequences.lean:23,56`); record states it does not decide Conjecture 19 and dates its novelty search (4 Dec 2026). Repeated URLs flagged CP-09 (cosmetic).
- **big-match-two-horizons** — No `## Result` heading (editorial condensation), but values `(3−√5)/2` and `−(M−1)/(3M+1)` match README:5-11 and 3 Lean links (`History.lean:202`, `TwoHorizons.lean:247,414`). Minor summary wording mixes loss (positive) and payoff (negative) sign; Formal scope honestly separates result from source recall question. No `Statement.lean`; source PDF status inconsistent (see above).
- **binary-rota-basis-ranks-four-five** — 86/86 declaration links (67 theorems + 19 defs) resolve, no forbidden tokens, extensive credits/outside-Lean reading. But no CI success evidence and 3,367 `decide`; catalogue summary/title imprecision (see Notable issue 2).
- **binary-tree-minors-in-bipartite-doubles** — `1+pw(H)` side buffer (`Tar.lean:125`) and hereditary `2t−3` bound (`TarWidth.lean:101`) match 2 links; scope limited to symmetric doubles vs broader hereditary conjecture (README:17). No `Statement.lean`; 42 `decide`, 1 `maxHeartbeats`; arXiv metadata manually verified.
- **bipartite-three-moves** — Criterion/greatest-feasible-sets/procedure/polytope match 4 links (`Main.lean:141`, `Greatest.lean:284`, `Decision.lean:232`, `Polytope.lean:571`); source §6 quote and cited-not-read items disclosed. Summary partial (Notable issue 3).
- **bipyramid-fuglede** — Exact constant `(1+√33)/4`, order-5 lower bound, Möbius/conjugation invariance match 4 links (`Main.lean:66`, `Upper.lean:26,175`, `Haagerup.lean:60`) plus explicit certificate identities. Companion five-eigenvalue/four-point files copied (disclosed README:31); Alexandrov-Peller quoted not formalized; c5=t left open.
- **block-jacobi-lieb-thirring** — Four-part block inequality and sharp constants match 4 links (`Main.lean:13`, `Finite.lean:154`, `Line.lean:403`, `Poisson.lean:26`). Prior scalar/block literature credited; cited-not-read monotonicity proofs disclosed; source §13 topic confirmed via search snippet but exact quote/constants not line-checked.

## Strengths across the chunk

- Every record provides README, research PDF, guide PDF, Lean project, pinned toolchain `v4.33.1`, mathlib revision, and build instructions; all 10 Lean projects have zero `sorry`/`admit`/`axiom`/`native_decide` tokens.
- Every declaration link in the chunk (118 total: 86 in binary-rota, 32 across other nine) was found at the stated file/line as a theorem (or statement `def` in binary-rota), line-in-range, with no body `sorry`.
- The bcmp and operator-theory records are unusually transparent about self-framed "precise form stated by us" novelty claims, outside-Lean cited passages, and companion-result dependencies; binary-rota likewise credits prior rank-3/4/5 work and cited-not-read items.

## Gaps across the chunk

- No record was kernel-rebuilt at `fa9259a`; CI evidence is ancestor-reused for 9/10 and absent for binary-rota. All proof-validity verdicts are therefore static/source-level, not kernel-checked.
- Exact source passages (numbered propositions/conjectures/section quotes) were generally not verified against paper full text; citations were checked for existence/author/title only.
- Five records lack credited authors in the site evidence map (CI-04); two records lack `Statement.lean`; two bin/PDF links had unresolved CV status (one contradicted by HTTP cache; one html-URL skip).
- Summary precision issues in binary-rota (conditionality/omitted ranks <=4) and bipartite-three-moves (test families/declared rounds) should be corrected in catalogue text.

## Cross-cutting next check

Run a kernel build at `fa9259a` with Lean `4.33.1` for the 10 roots (priority: `binary-rota-basis-ranks-four-five/lean`, then the nine ancestor-reused roots), print `#print axioms` for the top-level theorem in each, and separately reconstruct the CI group mapping for `fa9259a` and run 51430986641 to confirm the `no_success_evidence` disposition for binary-rota.
