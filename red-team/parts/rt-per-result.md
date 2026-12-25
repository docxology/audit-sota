# Red-team: per-result audit layer (`rt-per-result`)

## BLUF

The per-result layer's **structure and headline statistics are sound**: 202/202 records are covered exactly once across 20 chunks and consolidated JSON; all required keys and claim/finding method IDs are valid; the reported distributions recompute exactly (28 supported / 158 supported-with-caveats / 16 minor-issues; 52 info / 142 low / 8 medium; 764 claims; 787 findings; 191 match / 11 partial); all 1,270 README declaration links match `readme_links` with 0 broken; `result-flags.json` mirrors `result-audits.json`; chunk Markdown tables have 202 matching rows.

The **evidence layer is materially stale and has several factual inversions**. Chunk JSON mtimes precede the final `citation_verification.json` snapshot (generated 2026-12-25T01:58:50Z), and many per-record CI notes ignore the final `lean_static_audit.json` coverage. The most important defects are:

1. **Citation resolution staleness:** 114 records (14 chunks) say link resolution was `not attempted` although final citation verification resolves **352/360 scholarly mentions** (6 failed HTTP-429 Zenodo DOIs; 2 arxiv-html not attempted) and all **53/53 other-URL mentions** (42 unique URLs: 41 2xx, 1 3xx). At least 11 further records falsely call reachable links unresolved/HTTP 429 (plus `big-match-two-horizons` and the inverted `borcea`/`binary-rota` statuses noted below).
2. **Missed/inverted unresolved links:** final failures are 4 Zenodo DOIs (`10.5281/zenodo.24865975`, `25252842`, `23509172`, `23539836`; 6 mentions) plus 2 arxiv-html links not attempted. `borcea`'s statuses are reversed (audit says 3/6 resolved; final is 5/6, Li DOI failed), `binary-rota` hides the failed Correia DOI, and `exact-query-all-gaps` / `inexact-gradient-worst-case` hide failed Zenodo DOIs.
3. **CI coverage misreported:** 5 records omit direct pinned-HEAD job successes (`lieb-thirring-sum-three`, `pair-mortality-rational-parameters`, `ppt-squared-four-cptp-bridge`, `mub-ten-six-parity-classes`, `harmonic-valence-quadratic-pencils`); 2 records with successful identical-input group builds at `00d8007` are called "no success evidence" (`binary-rota-basis-ranks-four-five`, `depolarizing-threshold-bracket`); 29 records in chunks 09/16/19 are called "not inspected/no per-record evidence" despite mapped successful ancestor builds (run 7 `7ee92fce`; run 10 `e7d8a147` for `harmonic-interval-value-two-count`).
4. **Missed medium provenance issues:** `harmonic-interval-value-two-count` (info) and `ppt-squared-four-cptp-bridge` (absent) share the 21 Dec add → withdrawal (`e18ec6c`) → 23 Dec re-add history rated medium for `borcea`, `casas-alvero`, and `bordered-horn` (CI-02 / XR-03 list all five).
5. **Markdown output bug + schema gaps:** `result-audits.md:33-37` shows an empty "Records with material issues" table despite 16 `minor_issues`; `consolidate_results.py:320` compares hyphen-normalized verdicts to underscore literals. One invalid `citations.kinds` value (`publisher`), 14 `info` records with low findings, 4 `supported` records with low severity/findings, 4 `not_read_mentions` count mismatches, and stale CP finding references are also present.

Corrected CI accounting: **210 roots = 191 ancestor-reused + 6 recovered at `00d8007` + 12 direct pinned successes + 1 cancelled (ExactGapFamilyTwo)**; 209/210 roots have success evidence; all 202 records have at least one successful root. Per record: 12 direct-pinned, 3 recovered-only (`binary-rota`, `depolarizing`, `hamiltonian-cayley-p-times-two`), 187 ancestor-only; only `ExactGapFamilyTwo` inside `exact-query-all-gaps` lacks any success evidence.

## Claims checked: non-CONFIRMED summary

| ID | Claim | Verdict | Correction head |
|---|---|---|---|
| PR-03 | All schema enums/counters coherent; validation PASS | CORRECTED | `big-match-two-horizons` kind `publisher` invalid; 14 info-with-low; 4 supported-with-low; 4 `not_read_mentions` mismatches; underscore/hyphen labels mixed |
| PR-04 | `result-audits.md` mirrors JSON | CORRECTED | Material-issues table empty due `norm()` vs underscore-set bug; 16 minor-issues missing (22 if medium included) |
| PR-05 | Citations not attempted / unresolved | CORRECTED | 114 records stale vs final 352/360 scholarly ok; 3 of 117 partly correct; full-text caveats remain valid |
| PR-06 | Specific unresolved/429 link claims | CORRECTED | `triangular-two-paving(+limit)`, `affine-recovery`, `arborescence-exchange`, `b3-*`, `aliquot`, `chowla`, `borsuk`, `chebyshev-center-regularization`, `casas-alvero` links now resolve |
| PR-07 | Resolution failures accurately represented | CORRECTED | `borcea` inverted; `binary-rota` Correia DOI failed; `exact-query-all-gaps`/`inexact-gradient` Zenodo failed; `guarded-forest` PMLR is 200; `big-match` PDF 200 |
| PR-08 | CP finding/flag references correct | CORRECTED | CP-04/06/09 misreferences; b3 "author_mismatch" flag absent in final data |
| PR-09 | Direct pinned CI success reflected | CORRECTED | 5 records omit group 2–5 direct job success; `hadwiger` / `exact-query-all-gaps` need job-level wording only |
| PR-10 | `binary-rota` & `depolarizing` have no CI success | REFUTED | Group 2 run 12 (`00d8007`) succeeded on identical input tuple; no pinned direct / overall green only |
| PR-11 | 29 records no per-record CI evidence | CORRECTED | All 29 map to successful ancestor run 7 (28) or run 10 (1); findings in 15 records repeat the false claim |
| PR-17 | Severity calibration correct | CORRECTED | Missed medium provenance for `harmonic-interval-value-two-count` and `ppt-squared`; CI medium findings for `lieb`/`depolarizing`/`binary-rota` over-severe |

All other claims (PR-01, 02, 12–16, 18–20) are **CONFIRMED** (10 CONFIRMED / 9 CORRECTED / 1 REFUTED total).

## Notable confirmations

- **Coverage/schema invariants:** 202 unique IDs in chunks, consolidated JSON, and catalogue; 20 chunk files with 11,11,10…10 records; all 202 records have 3–8 claims and 3–7 findings; every finding has valid `method_ids` among the 7 core methods.
- **Reported statistics:** all recompute exactly (see BLUF); by-field counts match after label normalization.
- **Declaration links:** 1,270/1,270 per-problem links match `data/lean_static_audit.json readme_links` (1,207 theorem + 61 def + 1 abbrev + 1 lemma); zero broken; all 202 records have ≥1 link.
- **Summary accuracy:** all 11 partial records are substantiated against fresh READMEs (binary-rota conditional reduction, bipartite-three-moves roof/zigzag omission, chebyshev-center-regularization scaled-projection condition, cone-filtrations nonnegativity, depolarizing headline bracket, exact-query-unbalance-four starting subroutines, foguel row-bounded mislabel, g1 full-block label, lieb conditional Theorem 1, orthonormal-bases-sharpness block vectors, zaremba Theorem-5 narrowing). No missed material summary mismatch found; borderline note: `wigner-dilation-bounds` summary includes a note/Lean formula absent from README Result, and `hadwiger` says "all but two" where README:44 says "at most two".
- **Overclaim/unsupported verdicts:** the three flagged claims are correct: `binary-rota` summary presents two unproved occupancy hypotheses (`OccupancySplit.lean:41,50` defs; `:60,:79` arguments) as settling rank five; `graph-complement-nu` "we settle" conflicts with README:17,27 disclosures; `harmonic-valence` README:11 literal "SOTA PROJECT". No additional claim-level overclaims found.
- **Author/attribution flags:** all checked credit/no-credit claims match the 132/202 carded catalogue authors/evidence maps (70 uncredited); root-lines missing S. Pokutta and the SOTA placeholder are confirmed. Note: only 17 of the 70 uncredited records are called out per record; global CI-04 covers the rest.
- **Overclaim claims / priority:** graph-complement-nu is the only `priority_claims.assessment=overclaim`; harmonic-valence is `unsupported` attribution with `unverified` priority.
- **Chunk Markdown tables:** row counts/verdict/severity/confidence match JSON all 202 rows (3 punctuation-only `one_line` diffs); `result-flags.json` exactly mirrors `result-audits.json`.

## Method / evidence

- Deterministic Python re-derivation over `audit-sota` files:
  - coverage, keys/enums, claim/finding counters, per-field counts, one-line lengths, method IDs;
  - join of 202 audit records to `data/lean_static_audit.json ci.coverage` (per problem/root; `match_commits` includes `fa9259a`) and `ci.runs` job conclusions;
  - join to `data/citation_verification.json` link `checks.resolution`/`http_status` and `data/citation_cache.json` DOI/HTTP entries; text scan for `not attempted`/`unresolved`/`HTTP 429`;
  - Markdown table parser vs chunk JSON; comparison of result-audits.md statistics and material table.
- Fresh README line checks in `/Volumes/GitVault/Local/tmp/sota-live/problems/<id>/README.md` for the 11 partial summaries, overclaims, SOTA placeholder, and key statement lines.
- Checked all 16 `minor_issues` records and 8 medium-severity records; keyword scan across all 202 records for withdrawal/copy/overclaim/unverified/CI phrases.

## Corrected counts (concrete)

- **Citation resolution:** 416 total link mentions → 405 ok, 6 failed, 5 not attempted (3 self + 2 arxiv-html). Scholarly (arxiv+doi) 360 → 352 ok, 6 failed, 2 not attempted. Other URLs 53 mentions → 52 2xx + 1 3xx; 42 unique URLs → 41 2xx + 1 3xx. Failed links: Zenodo `24865975` (3 mentions, binary-rota), `25252842` (borcea), `23509172` (exact-query-all-gaps), `23539836` (inexact-gradient-worst-case); not attempted: `arxiv.org/html/1610.03766v1` (binary-tree-minors), `arxiv.org/html/2610.13569v1` (guarded-forest), plus self links in bordered-horn (1) and exact-query-all-gaps (2).
- **Stale citation claims:** 114 records across 14 chunks (chunk-03 1, chunk-04 1, chunk-05 10, chunk-06 8, chunk-07 10, chunk-08 9, chunk-10 10, chunk-11 9, chunk-12 10, chunk-13 10, chunk-15 9, chunk-16 10, chunk-19 10, chunk-20 7); 3 of 117 not-attempted records remain partly correct. Full ID lists are in `rt-per-result.json` PR-05 / RT-PER-01.
- **CI roots:** 210 = 191 ancestor-reused + 6 recovered at `00d8007` + 12 direct pinned successes + 1 cancelled (ExactGapFamilyTwo). Records: 12 direct, 3 recovered-only, 187 ancestor-only; 202/202 have ≥1 successful root; 209/210 roots have success evidence. Direct pinned problems: borcea, bordered-horn, exact-query-all-gaps, hadwiger, harmonic-valence-quadratic-pencils, lieb-thirring, mub-ten-six, pair-mortality, ppt-squared, thrackle, tridisc, zaremba-bound.
- **CI corrections:** 5 direct-pinned misreported; 2 recovered misreported; 29 ancestor-reused misreported; 15 findings repeat false CI absence.
- **Severity after recommended patches:** record totals remain `{info: 52, low: 142, medium: 8}` by paired swaps, but medium set becomes `{binary-rota, exact-query-all-gaps, harmonic-valence, borcea, casas-alvero, bordered-horn, harmonic-interval-value-two-count, ppt-squared}` (removing lieb-thirring and depolarizing). Findings (adding one ppt provenance finding and downgrading 3 medium CI findings): `{info: 488, low: 292, medium: 8}`, total 788.
- **Summary accuracy:** unchanged 191 match / 11 partial.
- **Declaration links:** 1,270/1,270 checked, 0 broken.
- **Schema:** 1 invalid citation kind; 14 info-with-low; 4 supported-with-low; 4 `not_read_mentions` mismatches (pentablock 1→2, barycenter 2→1, polyak 0→1, witte 2→4); material table should list 16 minor-issues (or 22 with medium).

## Patch list for the audit layer

1. **Refresh content against final snapshots:** regenerate `results/result-audits.json`, `result-flags.json`, `result-audits.md`, and chunk JSON/Markdown after applying final `citation_verification.json` (2026-12-25T01:58:50Z) and `lean_static_audit.json` (01:50:05Z). Do not leave chunk-audit notes claiming resolution `not attempted`.
2. **Citation fixes:** apply the 114-record stale-status rewrite; fix the specific stale unresolved records (triangular-two-paving(+limit), affine-recovery-gap, arborescence-exchange-distances, b3-liminf/b3-lower, aliquot-smooth-totients, chowla-cosine-doubling, borsuk-projectors-eleven, chebyshev-center-regularization, big-match-two-horizons, casas-alvero-support-f1); add actual failures (4 Zenodo DOIs) and not-attempted arxiv-html/self links; fix `borcea` inversion and `binary-rota` missed Correia DOI; fix `big-match` CP-06→CP-03, `bcmp-k8`/`bordered` CP-09→CP-05, `binary-rota` CP-04/CP-09 references, and b3 author_mismatch wording.
3. **CI fixes:** update `ci_note` and findings for 5 direct-pinned records (lieb, pair-mortality, ppt-squared, mub-ten-six, harmonic-valence), 2 recovered records (binary-rota, depolarizing), and 29 ancestor records (chunk-09 9, chunk-16 10, chunk-19 10; include run/group, e.g., run 7 groups or run 10 group 5 for harmonic-interval-value-two-count). Keep `exact-query-all-gaps` medium for ExactGapFamilyTwo; clarify hadwiger/exact-query mixed job-level success.
4. **Severity/provenance fixes:** add/upgrade the 21 Dec withdrawal/republication finding to medium for `harmonic-interval-value-two-count` and `ppt-squared-four-cptp-bridge`; downgrade CI findings for `lieb-thirring`, `depolarizing`, `binary-rota` from medium to low; keep `binary-rota` record medium for summary overclaim; update `depolarizing` record severity to low (or restate a medium summary reason explicitly); update finding/record stats as above.
5. **Output/generator fixes:** change `scripts/consolidate_results.py:320` material-issues set to `{"material-issues", "minor-issues"}` (optionally include `severity == "medium"`), regenerate `result-audits.md`; normalize underscore/hyphen verdict labels in meta, records, and Markdown; add schema validation for `citations.kinds` and severity coherence; fix `big-match-two-horizons` kind to `url`; reconcile `not_read_mentions` and document `count_external` semantics.
6. **Clean-up:** reconcile 28 `statement_file` vs inventory `statement_present` heuristic differences (e.g., `ExactLengthStatement.lean`); check root-lines-grothendieck derived `cited_author_mentions` mislink to `2611.22893v1` (should reference `2409.03739v4` for Designolle/Vertesi/Pokutta) and confirm whether site evidence map omission of Pokutta is intended.

## Limitations

Mathematical theorem truth was not re-proved and no Lean kernel rebuild/#print axioms was performed. Final citation checks resolve metadata/HTTP only, not quoted passages. Link resolution snapshots may change after the captured 01:58Z audit. `statement_file` differs from the inventory heuristic for 28 records and was not counted as an error. Record-level coverage counts in the JSON (58 confirmed / 144 corrected) treat any stale citation/CI/schema item as corrected; the claims table verdicts (10 CONFIRMED / 9 CORRECTED / 1 REFUTED) are the granular audit.
