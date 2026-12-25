# Deep scientific and critical audit (2026-12-25)

**Target:** `continuable-intelligence/continuable-intelligence-mathematical-results` at pinned commit
`fa9259a13ae1a2f902e2bbe50e4909ff180f4154`; RNT-LIGHT at `db2a296…`.
**Mode:** private, read-only against target clones; no live GitHub writes.
**Outputs:** 15 JSON files under `red-team/candidates/deep-*.json` plus Markdown mirrors
(`scripts/render_candidates_v2.py`), collected into `issues/candidates-deep.json` and
`issues/candidates-all-v2.json`.

## Verdict

**20 new candidates — 0 critical, 4 major, 14 medium, 2 minor — all targeting
`continuable-intelligence-mathematical-results`; 0 new candidates in RNT-LIGHT.**

No disproved or vacuous Lean theorem was verified, and the comment/string-stripped scan of all
4,232 Lean files found **0** `sorry`, `admit`, custom `axiom`/`constant`/`opaque`/`unsafe`,
`implemented_by`, `extern`, `native_decide`, `ofReduceBool`, `addDecl`, or `#eval`/`#exit`
proof-escape constructs in code. The major findings are **scientific priority/attribution
conflicts** and an **unverified per-project axiom-profile claim**, not a proof-kernel rejection.

## Coverage

| Surface | Coverage | Evidence files |
|---|---|---|
| README theorem vs Lean Statement/main | **202/202** catalogue records; 0 missing IDs | `deep-sci-01` (42), `deep-sci-c03` (20), `deep-sci-c04` (20), `deep-sci-03` (40), `deep-sci-04` (40), `deep-sci-c09` (20), `deep-sci-c10` (20); fallback closure `deep-sci-c03c04-resume` rechecked chunk-03/04 |
| Catalogue/site summary vs README | **202/202** summaries, root README and `results.js` | `deep-summary-drift.json` |
| Lean trust surface / proof-escape scan | **4,232** `.lean` files, 202 problems, 210 roots | `deep-trust.json` |
| Guide/README axiom claims | **202/202** `GUIDE.pdf`; 43 markdown claims across 34 problems | `deep-trust.json` |
| Note PDF / GUIDE vs README/Lean | **43** high-risk records across all 10 fields (including all prior statement-caveat records) | `deep-pdf-drift.json` |
| Mathematical definitions | **51** high-complexity records' `Statement`/model definitions | `deep-defs.json` |
| Outside-Lean dependencies & priority language | **202/202** READMEs scanned; 30 high-profile claims checked against live literature | `deep-outside-lean.json`, `deep-priority.json` |
| RNT-LIGHT core proofs/artifacts | 39 README/Lean/artifact files checked; no new mathematical/verification defect found | `deep-rnt-light.json` |

**Failed-slice closure:** `DeepSciSlice2` (chunk-03 + chunk-04, 40 records) hit the OpenRouter key
limit; `DeepSciC03` and `DeepSciC04` covered the same 40 records, and the fallback-model second
pass `DeepSciSlice2Fallback` (`deep-sci-c03c04-resume.json`) rechecked all 40 and confirmed the
coverage (`candidates: []`; `DEEP-C03-01` remains valid). `DeepSciSlice5` was likewise replaced
by `DeepSciC09` and `DeepSciC10` (40 records).

## Major findings (4)

| ID | Record / scope | Finding |
|---|---|---|
| DEEP-TRUST-01 | All 202 GUIDE PDFs + 43 READMEs (34 problems) | Every guide asserts the proof uses only `propext`/`Classical.choice`/`Quot.sound` and says `lake build` checks it, but only **2/210** Lake roots have any axiom mechanism (`isoholonomic-exact-minimum`: informational `#print axioms`; `unitary-evolution-dilations`: one `run_cmd` over 9 declarations). `lake build` does not fail on an added axiom/native_decide proof. Expands ISSUE-008. |
| DEEP-OUT-01 | `golomb-ruler-distribution` (first added 4 Dec 2026) | Claims a fixed-triple proof of Carter–O'Bryant–Tao Conjecture 4.1 and calls uniformity "the next question", omitting Bado and Cintioli (`arXiv:2612.00687` v1 1 Dec 2026), which establishes Conjecture 4.1 in its stated **uniform** form. Also corrects the earlier NS-04 reading (see `audits/citations-and-provenance.md`). |
| DEEP-PRIO-01 | `root-lines-grothendieck` (11 Dec 2026) | Opens "We prove the conjecture … exactly as they posed it" without citing Pokutta's Lemmata note (v1 **22 Nov**, last **29 Nov 2026**), which already proves the exact classical/vector values and `(3d-5)/(2d-3)` ratio for all $d\ge2$ with a kernel-checked `fixed_shift`, and proves non-optimality of the `2/3` shift for $d\ge7$. |
| DEEP-PRIO-02 | `coprime-density-bound` (4 Dec 2026) | Claims to settle Problem 4 of Harrington–Klein–Lowrance–Trifonov without citing Majchrzak (Zenodo 24408596, **20–21 Nov 2026**), which already gives a negative answer and complete coverings with $F(M)\to-\infty$; the record's Theorem 3 duplicates that negative result while presenting the remaining question as only other eight-prime sets. |

## Medium and minor findings (14 medium, 2 minor)

**Priority / literature-status (8 medium):**
- `DEEP-OUT-04` — `kuramoto-four-cluster-saddle`, `e8-classical-bound` use 24/26 Nov 2026 proof/kernel-check dates to claim priority before the repository's first public commit (2 Dec 2026) (expands ISSUE-016).
- `DEEP-OUT-05` — `graph-complement-nu` opens "We settle the case" while acknowledging later in the same README that Holden's 14 Sep 2026 manuscript has the equivalent minimum-semidefinite-rank forms of (A) and Corollary 3(a).
- `DEEP-PRIO-03` — `borsuk-projectors-eleven` opens "We settle … the question that OpenAI leave open" after `erdosproblemaday.com` day 505 certified $b(X)=11$ on 20 Oct 2026 (admitted later in the same paragraph).
- `DEEP-PRIO-04` — `thrackle-pattern-laws-even-eight` state-of-question omits Filković's own `5n/4` theorem in the cited `arXiv:2612.01414v1` and the same-day `arXiv:2612.39642` (`6n/5`; excludes eight even figure-eights on 17–21 vertices).
- `DEEP-PRIO-05` — `harmonic-cubic-chebyshev-ratio` (11 Dec) omits Zixuan He's 10 Dec proof of the same $n=3$ clause and says no proof was found (the collection's 4 Dec companion already had it).
- `DEEP-PRIO-06` — `hadwiger-matching-reduction-plane-seven` intro presents Hadwiger $t\ge7$ and $5\le\chi(\mathbb R^2)\le7$ as the state of the question although the cited OpenAI preprints already disprove Hadwiger and prove $\chi(\mathbb R^2)\ge6$; also misattributes upper bound 7 to de Grey.
- `DEEP-C09-002` — `harmonic-interval-unit-fraction` claims bounded-gcd/counting results are "ours" and "found in no source" while sibling records cite 1–2 Dec 2026 Left to Solve notes on the same value-1 bounded-gcd problem.
- `DEEP-OUT-02` — `zaremba-bound-five-powers-of-seven` Corollary 2 induction and `hadwiger` Theorem 7(c) refutation are completed outside Lean despite blanket "every numbered statement/theorem is Lean-checked" claims.
- `DEEP-OUT-03` — `foguel-hankel-car-bound` catalogue summary says "row-bounded" while the theorem requires an $\ell^2$-contractive family; Lean's own `IsRow` docstring says it is not the row condition.

**Statement/quantifier/hypothesis fidelity (6 medium, 2 minor):**
- `DEEP-SCI3-001` — `binary-rota-basis-ranks-four-five`: README says Lean proves the binary matroid case of rank $\le4$, but Lean proves the vector form in dimensions $\le4$ and the global bridge; the rank-restricted binary-matroid derivation is explicitly "Argued outside Lean".
- `DEEP-SCI3-002` — `hadwiger-matching-reduction-plane-seven` README Theorems 9/10 omit Lean's $2\le n$, $1\le t<n$, nonempty/outer-direction hypotheses; as written the odd-weight and threshold bounds are false at $n=1,S=\{1\}$.
- `DEEP-C03-01` — `orthonormal-bases-dimensions` README falsely calls $d=2$ "one basis taken twice"; that gives coherence $1$, not $1/((d-1)m)$ for $m>1$.
- `DEEP-C09-001` — `prescribed-rates-range` abstract/catalogue summary say "any positive coefficients" while Theorem 1 and Lean quantify only over positive integers.
- `DEEP-SUM-01` — `chebyshev-center-regularization` summary omits Theorem 2's scaled-projection requirement on the fixed observation map $\Lambda$.
- `DEEP-SCI1-001` (minor, expands ISSUE-028) — `varopoulos-quadratic-constant` attainment sentence and `copositive-hierarchy-strictness` literal `diag(a,1,1,1,1)` clause are proved in side declarations but absent from main `Statement`/root proof table.
- `DEEP-SUM-02` (minor) — `sectorial-product-eigenvalues` summary drops "positive" from Theorem (vi); $c=0$ is trivially a lower constant.

## Corrections integrated into prior audit artifacts

- `audits/citations-and-provenance.md` §CP-09 NS-04 and interpretation corrected: Cintioli v1 (1 Dec 2026) establishes Conjecture 4.1 in uniform form; it is a prior proof, not merely related parallel work; the Golomb record and its "uniformity is the next question" wording are superseded.
- `data/citation_verification.json` NS-04 `web_check` and `interpretation` updated consistently.
- `scripts/check_citations.py` `WEB_CHECKS['golomb-ruler-distribution']` updated so regenerated citation artifacts retain the corrected assessment.
- `README.md`, `METHODOLOGY.md`, `issues/README.md`, `issues/COVERAGE.md`, `red-team/README.md`, and `red-team/SUMMARY.md` updated with deep-run tally and links.

## Residual gaps / limits

1. **No local Lean 4.33.1 kernel rebuild.** Host has Lean v4.35/v4.36 and no cloned `.lake` Mathlib caches; Lean audits are static source/CI-log evidence. `exact-query-all-gaps/lean/ExactGapFamilyTwo` remains the one root with no completed build at any commit (ISSUE-005); no new false theorem was established.
2. **Proof-body coverage is not line-by-line.** Statement/definition slices compared README theorems with `Statement.lean`/main declarations and spot-checked definitions; they did not re-check every proof line. `deep-defs` covers 51 high-complexity records, not all 202.
3. **PDF coverage is 43/202.** Note PDF/GUIDE vs README/Lean comparison covered 43 high-risk records (all prior caveat/headline cases), not all 404 PDFs.
4. **Priority evidence is live/time-sensitive.** Cintioli, Pokutta Lemmata, Majchrzak Zenodo, Filković arXiv, OpenAI preprints and erdosproblemaday are external artifacts as of 2026-12-25; some are preprints/unrefereed. The Zixuan He Zenodo record (25039178) was deleted 2026-12-18 (HTTP 410/blocked-user tombstone); its synopsis/DOI and creation timestamp remain evidence, not a retrievable full text.
5. **Deep candidates are not yet curated into `ISSUE-NNN` drafts.** They live in `issues/candidates-deep.json` with `relationship`/`related_issue_id`; the 57 active issue drafts and 16 wave-2 candidates are unchanged.
6. **`checks/validate_dataset.py --deep`** requires the source clone path; pass `--source /Volumes/GitVault/Local/tmp/sota-live` when `/Volumes/GitVault/Local/tmp/sota-source` is absent.

## Reproduce

```sh
cd /Volumes/GitVault/Username/docxology/Private/audit-sota
python3 scripts/collect_candidates_v2.py      # 23 files -> 16 wave2 + 20 deep candidates, 0 errors
python3 scripts/render_candidates_v2.py       # .md mirrors for deep candidates
python3 checks/validate_audit.py
python3 checks/validate_dataset.py
python3 checks/validate_dataset.py --deep --source /Volumes/GitVault/Local/tmp/sota-live
```
