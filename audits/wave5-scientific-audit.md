# Wave-5 scientific audit (2026-12-26)

**Targets:** `continuable-intelligence/continuable-intelligence-mathematical-results` at
`d4a06d49ec8641a3e308f8447216cdc5d2685bb2`; `continuable-intelligence/RNT-LIGHT` at
`db2a296f6ef853bbe250fe3136a0d1a35d7607ba`.
**Mode:** Six read-only scientific scouts (proof disclosure, boundary cases, RNT-LIGHT claims,
statement risk, and two priority/literature slices), one failed-slice recovery split into two
smaller scouts, and edit-only PR workers. No local Lean kernel rebuild was run.

## Verdict

**10 net-new validated issues:** seven math-results (2 medium, 5 minor) and three RNT-LIGHT
(minor). All ten were public-sanitized and submitted live (#115–#121; RNT-LIGHT #16–#18). No
false or vacuous Lean theorem, no falsified mathematical statement, and no critical finding was
established. The main new results are priority/literature-status omissions and two RNT verification
traceability issues.

## New math-results issues (7)

| Issue | Live | Record / finding |
|---|---|---|
| ISSUE-092 | #115 | `barrier-degree-margin`: README:3 says no source asks for lower bounds on barrier degree vs margin, while Zhao–Zhao–Gan arXiv:2612.07542v1 (4 Dec 2026) proves sharp barrier-degree vs additive-disturbance bounds, with arXiv:2612.03890v1 (2 Dec 2026) providing adjacent Lyapunov degree complexity. The record's planar irrational-slope theorem remains distinct; the blanket claim is false. |
| ISSUE-093 | #116 | `depolarizing-threshold-bracket`: README:3,13 present 0.2029161 as the latest lower end; Yi Yu (Zenodo 10.5281/zenodo.25136213, 12 Dec 2026) proves positive capacity below 0.2196699141 and Ahmed et al. arXiv:2612.35474v1 (21 Dec 2026) reports the improvement from 0.2029161 to 0.2196699, both before the 23 Dec record. |
| ISSUE-094 | #117 | `hadwiger-matching-reduction-plane-seven`: README:16-17 compares Proposition 4 only to Chen–Deng's t<=22 verification, omitting Ankan Sadhu's t<=42 verification (Zenodo 10.5281/zenodo.22896747, 22 Sep 2026). |
| ISSUE-095 | #118 | `thrackle-pattern-laws-even-eight`: state of question omits intervening Oct–Dec 2026 bounds: Scoppetto arXiv:2610.17508 (13 Oct, 1.385(n-1)), Simon arXiv:2610.31589 (22 Oct, 4(n-1)/3), Song arXiv:2612.06932 (4 Dec, (87n-90)/70). Existing #25 covers Filkovic's 5n/4 and 6n/5. |
| ISSUE-096 | #119 | `mub-ten-six-parity-classes`: omits OpenAI's 24 Sep 2026 preprint proving N(6)=3 (public 6 Oct) and cites item 266 only as a five-member Lean bound; OpenAI's accompanying preprint proves the stronger N(6)=3 result later independently treated by Cárdenes Wuttig–Tindall on 4 Nov 2026. |
| ISSUE-097 | #120 | `binary-rota-basis-ranks-four-five`: rank-five status omits Samuil Petkov's Hexagon preprint 2612.01721 (11/13 Dec 2026) covering non-3-connected rank-five matroids and 2-sums in ranks 5–7 in Lean/LRAT, plus Correia's 5 Dec companion record. |
| ISSUE-098 | #121 | `exact-query-all-gaps`: omits Ye, Huang, Li and Zheng, arXiv:2612.12924v1 (8 Dec 2026): Q_E(f)>=ceil(n/2) for symmetric total functions (D(f)<=2Q_E(f), answering AIN's question) and Q_E>=floor(N/2) for partial functions. Does not prove Conjecture 1 for EXACT. |

## New RNT-LIGHT issues (3)

| Issue | Live | Finding |
|---|---|---|
| RNT-013 | #16 | `docs/PRIOR_ART.md:81` and `scripts/check_docs.py:62` attribute "Quotients of association schemes" to W. Godsil; Crossref metadata gives C. D. Godsil and W. J. Martin. The incorrect string is pinned by the docs checker and digest-bound metadata. |
| RNT-014 | #17 | README.md:355-356 splits the center-compliance/ledger claim and the three unbounded-ratio theorems into separate rows, while the manifest claim `star-radial-center-compliance` and `scripts/check_provenance.py:310-349` lock seven anchors omitting `radialOccupationFiberEquiv` and including the ratio theorems. Traceability divergence; the theorem itself is exported and axiom-guarded. |
| RNT-015 | #18 | `benchmarks/response_jet_reference.py:830-832` checks `linear_inverse_residual >= 1e6 * quadratic_inverse_residual`; the correct residual is exactly 0.0, making the gate `2.0 >= 0.0` vacuous. The absolute gate at 826-829 still rejects the wrong inverse and docs/TECHNICAL_VALIDATION.md:211-213 discloses the exact zero. |

## Rejected candidate and negative audit results

- **Rejected:** `mub-ten-six-parity-classes` "Butson matrix" scope complaint. The theorem's matrices
  are normalized (`H` unbiased to identity, so `sqrt(d) H` has entries in `Q(sqrt(-3))`); every
  sixth-root-of-unity Butson matrix scaled by `1/sqrt(d)` lies in that class, so the parenthetical
  is accurate under the record's stated convention. Not submitted.
- **Proof-disclosure scan:** all 202 READMEs/lean READMEs reviewed; no new blanket-claim
  contradiction beyond already-filed ISSUE-073/DEEP-OUT-02, ISSUE-026 and ISSUE-074.
- **Boundary-case slice:** 12 quantitative records checked; no net-new false statement or
  hypothesis/constant mismatch. The `depolarizing` Proposition 4 "any" wording was judged
  ambiguous rather than a definite false statement and was not submitted.
- **Statement-risk recovery:** the first 12-record scout failed on output length; the gap was closed
  by two 6-record scouts. One was clean; the other found only an ambiguous parametrization reading
  in `chebyshev-center-regularization` (the regularizer set equality is correct), not submitted.
- **RNT scientific audit:** core algebra, star physics chain, exact four-site oracle, 64-site jet
  constants, README numbers, sensitivity formula, and PRIOR_ART citations checked; no theorem or
  numerical defect found.
- **`lieb-thirring-sum-three` update:** the record already cites a stronger unrefereed 1.13 claim
  than the OpenRSI 1.1546764 report; the new arXiv:2612.37724 high-dimension preprint does not
  directly settle the 3-D constant. Not submitted.

## New PRs and updated PRs

- **#114** `fix/pin-mathlib-commit` (ISSUE-044/#70): pin Mathlib v4.33.1 tag to immutable commit
  `0df444a...` in 25 lakefiles and 25 manifests. 50 files, static parse/pin verification only.
- **#122** `fix/barrier-degree-prior-art` (ISSUE-092/#115).
- **#123** `fix/depolarizing-lower-bound-status` (ISSUE-093/#116).
- **#124** `fix/mub-openai-credit` (ISSUE-096/#119).
- **#125** `fix/exact-query-symmetric-bound-citation` (ISSUE-098/#121).
- **PR #102** updated with ISSUE-095/#118 Oct–Dec thrackle bounds (superseded wording corrected).
- **RNT PR #15** updated with the RNT-013/#16 Godsil author correction and refreshed
  PRIOR_ART/check_docs/manifest/release-stats digests; provenance and release-integrity tests
  24/24 PASS, `check_provenance.py` PASS, fast docs checks PASS.

## Verification

- All new drafts: public-path/forbidden-string scan clean; required sections present; preflight
  passed for all seven math and three RNT issues; live creation returned #115–#121 and #16–#18.
- Barrier/depolarizing/mub/exact-query/thrackle PR branches: `git diff --check` clean; public
  primary sources retrieved 2026-12-26 from arXiv, Zenodo, Crossref and openai/math.
- PR #114: 25 TOML lakefiles + 1 lean lakefile parse/value checks; 25 manifests JSON parse and
  mathlib rev/inputRev match; no v4.33.1 remains in touched files; diff check clean.
- RNT #15: `generate_stats.py --check` PASS; `check_provenance.py` PASS; fast `check_docs`
  validations PASS (14 local links); `test_provenance.py` + `test_release_integrity.py`
  24 tests OK; diff check clean.
- No local Lean build or kernel check was run; all open PRs remain `MERGEABLE` (recheck after
  final push).

## Residual gaps

- Local Lean 4.33.1 kernel rebuild and full RNT `check_docs.py` (needs lake env) remain unavailable.
- RNT-014 and RNT-015 are filed but not fixed (manifest/checker alignment and gate semantics need
  coordinated code/artifact changes); RNT-002/004/005/009 remain as previously filed.
- ISSUE-094 (`hadwiger`), ISSUE-097 (`binary-rota`) and the remaining priority/attribution issues
  were submitted but not given separate new PRs where open PRs #90/#101 already touch those files.
- Primary-source priority evidence is time-sensitive; several cited results are unrefereed
  preprints/records and were labelled as such in the drafts.
