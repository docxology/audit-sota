# Statement Faithfulness Audit — SOTA RESEARCH catalogue

**Audit date:** 2026-12-24. **Pinned source:** `fa9259a13ae1a2f902e2bbe50e4909ff180f4154`. **Source clone (read-only):** `/Volumes/GitVault/Local/tmp/sota-source`. **Scope:** textual/structural comparison of README Result claims with the declared main Lean theorem/`Statement` proposition. No builds, proof checking, or source modification. **JSON mirror:** `data/statement_faithfulness.json`.

## BLUF

In a 45-record sample stratified across all 10 fields (4–5 per field; including 25 of the 76 `precise form`/`stated by us` records and 32 of the 119 `outside Lean` records), **no outright theorem/README contradiction (`mismatch`) was found**, but **3 records have a main `Statement` that is strictly weaker than the prose claim (`weakened_or_restated`)** and **10 have disclosed/auxiliary caveats (`aligned_with_caveat`); 32 are `aligned`**. The dominant risk is statement packaging: in several records the linked `main : Statement` type replaces explicit witnesses/details in the README with existential ones (or encodes only a restricted case), while separate declarations prove the stronger claim. Two records list an **unproved `def Statement : Prop`** (Conway's thrackle conjecture; Conjecture 1 of exact quantum query complexity) inside a "proves every numbered statement / each checked by the Lean kernel" table; the exact-query record also has a project (`ExactGapFamilyTwo`) with no successful build at any commit (GH-02; pinned run group 1 cancelled).

All 76 current records using `precise form` explicitly disclose that the form is the authors' (`stated by us` 66; `precise form that we state` 10); 58 of the 76 also carry outside-Lean notes. Separately, GH-06 records that four re-published READMEs (`borcea`, `bordered-horn`, `ppt-squared`, `casas`) dropped an explicit ownership caveat while Lean statements stayed unchanged.

## Field key

| Code | Field |
|---|---|
| F0 | Operator theory, evolution equations and quantum dynamics |
| F1 | Moment problems and real algebraic geometry |
| F2 | Optimal recovery, approximation and numerical linear algebra |
| F3 | Control, realization and filtering |
| F4 | Games, decisions and memory |
| F5 | Combinatorics, graph reconfiguration and polytopes |
| F6 | Quantum information and computation |
| F7 | Number theory and additive combinatorics |
| F8 | Learning theory and privacy |
| F9 | Polynomials, potential theory and Mahler measure |

## Sample and counts

**Selection.** 45 records: all 10 fields covered (F0–F9 counts 4,4,4,5,5,5,5,5,3,5), with preference for records whose README says `precise form`, `stated by us`, or has outside-Lean notes. Population: 76 records with `precise form`/`stated by us`; 119 with outside-Lean notes; 137 in the union. Sample: 25 phrase records, 32 outside-Lean records, 38 in the union; 45 outside-Lean sentences total.

| Verdict | Count | Meaning |
|---|---:|---|
| `aligned` | 32 | README Result and main Lean declaration/`Statement` match on quantifiers, hypotheses, conclusion and definitions. |
| `aligned_with_caveat` | 10 | Core claim matches, but with disclosed outside-Lean reliance, a weaker `Statement` compensated by a linked aux theorem, or a linkage/build caveat. |
| `weakened_or_restated` | 3 | Linked main `Statement` is strictly weaker than the README's displayed claim (stronger details may exist in separate declarations). |
| `mismatch` | 0 | No direct contradiction found in sample. |
| `not_assessable` | 0 | All sampled records had inspectable README + Lean declarations. |

**Record-level verdicts (45):**

| id | field | verdict | severity | confidence | one-line |
|---|---|---|---|---|---|
| `tridisc-tetrablock-least-size-three` | F0 | aligned | info | high | Theorems 1-4 declarations match README statements; outside-Lean comparison disclosed. |
| `weyl-divisible-not-generated` | F0 | aligned | info | high | Statement=Theorem 1 existence; explicit Phi (Theorem 2) in separate theorems; matches. |
| `five-point-fuglede` | F0 | aligned | info | high | Six-part Statement matches README theorem; cited results explicitly outside Lean. |
| `sectorial-product-eigenvalues` | F0 | aligned | info | high | Seven-part Statement matches README theorem; out-of-Lean list disclosed. |
| `cone-filtrations-general` | F1 | aligned | info | high | Four-part Statement matches README Theorem 1; outside comparison disclosed. |
| `matrix-moments-least-rank` | F1 | aligned | info | high | Statement IsLeast matches rank+excess definition; truncated-subtraction edge disclosed. |
| `ternary-cone-filtrations` | F1 | aligned_with_caveat | low | high | Theorem 1/Corollary 2 statements match; x1^3<x0x2^2 case and count outside Lean disclosed. |
| `atomic-dual-ternary-sextics` | F1 | aligned_with_caveat | low | high | Direct theorem matches locus/atomic-46/separator; no Statement.lean; ideal argument outside Lean disclosed. |
| `barycenter-support-three` | F2 | weakened_or_restated | low | high | Statement drops d=18 and distinct-point requirements of prose; witness lemmas exist but unlinked. |
| `sinkhorn-uniform-contraction` | F2 | aligned | info | high | Statement matches unique t and greatest local/second values; literature outside Lean disclosed. |
| `two-column-equality` | F2 | aligned | info | high | TwoColumnEquality.Statement matches x_2=y_2; companion k=n-2 project is separate. |
| `alternating-projections-quadratic` | F2 | aligned | info | high | All four exponent claims proved by four linked declarations; quantifiers match. |
| `rational-plateau-gap` | F3 | aligned | info | high | Gap/height/exclusion statements and constants match README. |
| `switched-minimal-realization` | F3 | aligned | info | high | Statement and UniformStatement match Theorems 1-2. |
| `kalman-discrete-period-three` | F3 | weakened_or_restated | medium | high | Main Statement replaces explicit phi*, orbit and input with existential witnesses; aux facts exist. |
| `zames-falb-discrete-no-multiplier` | F3 | aligned | info | high | Statement matches Theorem 1; Corollary 2 separate no-margin declaration. |
| `switched-observability-conjecture` | F3 | weakened_or_restated | low | high | Main Statement existential over l,S',i; README's l=2 self, l=1 self claims only in linked witnesses/aux. |
| `bcmp-k3-theorem-r` | F4 | aligned | info | high | Lemma Y.1 and Theorem R match README definitions/quantifiers. |
| `bcmp-k11-landing-ambiguity` | F4 | aligned | info | high | BCMPK11 Statement matches Theorems 3-4; K3/K8 imports are support modules. |
| `bcmp-k14-public-bound` | F4 | aligned | info | high | PublicBoundTwo and HsPubMemory match class bound and exact two-state example. |
| `big-match-two-horizons` | F4 | aligned | info | high | Direct declarations match iterated-limit and full-history horizon-1,M value; no Statement.lean. |
| `bcmp-k8-residual-index` | F4 | aligned | info | high | Statement matches residual-index Theorem 3; other propositions separate. |
| `partition-polytope-diameter` | F5 | aligned | info | high | Diameter/asymptotic statements match; c is natural but bound is real. |
| `thrackle-pattern-laws-even-eight` | F5 | aligned_with_caveat | medium | high | Theorem 1(a-c) proved, but table lists unproved def Statement (Conway conjecture) as Theorem 1 under 'proves every numbered statement'. |
| `path-cover-route-search` | F5 | aligned_with_caveat | low | high | Statement exactly matches tick/reachability/route bounds; tick cost model outside Lean disclosed. |
| `borsuk-projectors-eleven` | F5 | aligned_with_caveat | low | high | Upper-bound statement matches; lower bound b(X)>=11 disclosed outside Lean. |
| `tree-cover-degeneracy` | F5 | aligned_with_caveat | low | high | README general theorem matches linked main_all; Statement.lean only encodes connected case. |
| `divisible-cptp-intrinsic-time` | F6 | aligned | info | high | IntrinsicTime and GKSLCone match Theorem 1(A)(B); Proposition 5 separate. |
| `qubit-ppt-no-symmetric-extension` | F6 | aligned | info | high | Statement matches general n>=6 existence; explicit n=6 state separately proved/linked. |
| `kochen-specker-measure` | F6 | aligned | info | high | Non-KS definition and 24/25 normalized bound match Statement. |
| `ppt-squared-four-cptp-bridge` | F6 | aligned | info | high | Equivalence Statement matches; normalization Proposition proved by normalize; GH-06 caveat removal noted separately. |
| `exact-query-all-gaps` | F6 | aligned_with_caveat | medium | high | Numbered theorems match, but Statement is unproved Definition 1; GH-02 says ExactGapFamilyTwo never built and 'each checked' is overclaim. |
| `harmonic-interval-comparable` | F7 | aligned | info | high | Statement Theorem 1 matches; Theorem 2 localization and Q_K equivalence separate linked; K:ℕ covers real K by monotonicity. |
| `b3-liminf-limsup-block-law` | F7 | aligned | info | high | Block law and divergence match main and main_divergence. |
| `coprime-density-bound` | F7 | aligned | info | high | Three statements match Theorems 1-3; exact rational period definitions. |
| `harmonic-interval-value-two-count` | F7 | aligned_with_caveat | low | high | Statement is O(log log X) form; explicit B bound is main_explicit; Theorem 2/11 separate linked. |
| `zaremba-two-seven-family` | F7 | aligned | info | high | Statement matches 2^(5K-n)7^n 5-Zaremba; corollary separate. |
| `lipsdp-exactness` | F8 | aligned | info | high | Statement captures (i)-(iv); IsGLB=Lipschitz optimum and attainment conditions match. |
| `nuclear-bias-dimension` | F8 | aligned | info | medium | NuclearConjecture formalizes flow/limits; equivalence n<=2 matches Theorem 1. |
| `ridge-depth-separation` | F8 | aligned | info | high | Statement and RidgeStatement match Theorems 1 and 3; corollary separate. |
| `odd-coefficient-lehmer-constant` | F9 | aligned_with_caveat | low | high | Statement only exists c>0.42784 while prose gives 2649/6180; exact theorem main_explicit linked and README discloses both forms. |
| `dual-mean-value-two-critical` | F9 | aligned | info | high | Statement matches non-strict two-critical-point theorem and definitions. |
| `casas-alvero-support-f1` | F9 | aligned | info | high | Statement matches q>=15 three-term exclusion over alg closed char 0; GH-06 caveat removal noted. |
| `borcea-one-variance-degree-four` | F9 | aligned | info | high | Quartic and real-extreme statements match; all-p separate. |
| `bordered-horn-copositive-six-parrilo` | F9 | aligned_with_caveat | low | high | Statement only exists r; level-one and equivalence proved in linked main_explicit/Extras; README discloses. |

## Notable issues and top risks

1. **Main `Statement` props are weaker than README prose (SF-01).** Strongest case is `kalman-discrete-period-three`: README Theorem (1) names the specific `phi*=(73/34)min(max(x-2166,0),3774)`, the orbit `x=(2166,-4383,5940)`, `y=(0,0,8103)` and input `u1=(-2970,1674,0,...)`, but `Statement` (`KalmanPeriodThree/Statement.lean:74-81`) only asserts `exists phi`, some nonzero period-3 solution and some finite-support periodic physically nonzero input. `main : Statement` (`Main.lean:41`) has the weak type; the explicit facts are separate lemmas in `Orbit.lean` (lines 19,31,46,51,94,174), only `not_bounded_phiStar` is linked. Similarly:
   - `barycenter-support-three`: README (ii) specifies `x,y,z in (R^18)^3` with distinct points; `Statement` (`Statement.lean:44-50`) asserts only `exists d x y z` with no dimension/distinctness. The fixed witness `px,py,pz : Fin 3 -> E 18` and injectivity lemmas exist (`Points.lean:38-45,117-131`), but are not linked.
   - `switched-observability-conjecture`: README specifies `l=2` self-minimal with `Sigma^1` unobservable and `l=1` self-nonminimal with `Sigma^0,Sigma^1` observable; `Statement` (`Statement.lean:106-111`) existentially quantifies arbitrary `l`, `S'`, `i`. Linked witnesses `sysA_minimal`, `sysA_tail_not_observable`, `sysB_not_minimal` and `main` do prove the stronger specific facts.
   - `tree-cover-degeneracy`: `Statement.lean:52-54` encodes only connected graphs; README's general theorem is the linked `main_all` (`Disconnected.lean:163`).
   - `odd-coefficient-lehmer-constant`, `bordered-horn-copositive-six-parrilo`, `harmonic-interval-value-two-count`: the main `Statement` is an existential/weaker form, while explicit constant/level/bound is proved by a separately linked `main_explicit` and, in odd-coefficient, explicitly disclosed in the README.
2. **Unproved `def Statement` in a "proves every numbered statement" table (SF-02).** `thrackle-pattern-laws-even-eight` README:59-67 maps "Theorem 1 | Conway's conjecture as a proposition" to `ConwayThrackle.Statement` (`Statement.lean:55`), which is a `def : Prop` and is not proved. README Result Theorem 1 is instead the three heredity/structure clauses, proved by `O6Restrict.restrict` (a `def` constructing a `Thrackle`), `GenRestrict.condK_comap`, `GenBicyclic.bicyclic_of_card`. The formal notes say Conway's conjecture is a proposition/target, but the table plus "Lean proves every numbered statement" creates overclaim risk. `TridiscTetrablockParrott.Statement` is also a `def`, but there `main : Statement` is a theorem, so that pattern is sound.
3. **CI/build claim conflict for exact-query record (SF-03).** `exact-query-all-gaps` README:7 says "Theorems proved here, each checked by the Lean kernel"; the CI audit GH-02 (`audits/github-history-and-ci.md:233`) finds `ExactGapFamilyTwo` has no successful build at any commit, and the pinned run 51438228280 group 1 was cancelled at 350.1 min during `BaseH4` (groups 2–5 succeeded; other two projects built/reused verified). The record README does honestly state Conjecture 1 remains open; `ExactQueryAllGaps.Statement` (`Statement.lean:67`) is a target `def`, not a theorem. Fix the "each checked" claim or build the module.
4. **GH-06 caveat removal on re-publication (SF-04).** `audits/github-history-and-ci.md:237` records that `borcea`, `bordered-horn`, `ppt-squared` and `casas` dropped explicit "this restriction is ours / that we state" caveats between `b520eda` and `fa9259a`; Lean statements unchanged. This does not create a Lean mismatch in our sample (the four statements still match their Lean sources), but a reader of the current README cannot tell which reformulation/scope is the authors' own.
5. **Outside-Lean dependencies are mostly disclosed, not hidden (SF-05).** Sample records with explicit outside-Lean notes: 32/45 (45 notes). Residual non-formalized steps include path-cover's tick cost model (`README:17,29-31`), borsuk's cited lower bound `b(X)>=11` (`README:3,28-32`), atomic-dual's defining-ideal argument (`README:24`), ternary's remaining case/count (`README:19,37-39`), kalman's Kharitenko uniform notion (`README:38`), and thrackle's (T)/(K) literature inputs (`README:121-125`). All are labelled outside Lean in-sample.
6. **Static/linkage hygiene (SF-06).** All sampled declaration links exist and line ranges check; 0 `sorry`/`admit`/`axiom` code tokens in the static scan; 43/45 sampled records have a `Statement.lean`, while `atomic-dual-ternary-sextics` and `big-match-two-horizons` rely on direct theorem declarations. One sampled static anomaly: a `macro` at `ConwayThrackle/RankParitySum.lean:228` (syntax, not a trust token). `run_cmd` exists in `unitary-evolution-dilations` (outside sample). Link integrity does not imply proof validity.

## Findings

| ID | Severity | Confidence | Finding | Evidence | Method(s) |
|---|---|---|---|---|---|
| SF-01 | medium | high | Main `Statement` props weaker than README prose in 7 sampled records (3 `weakened_or_restated`: kalman, barycenter, switched-observability; 4 disclosed weaker forms: tree-cover, odd-coefficient, bordered-horn, harmonic-value-two). Stronger claims exist in aux declarations (often linked) but `main : Statement` alone does not certify them. | kalman `README:15-21` vs `Statement.lean:74-81`, `Main.lean:41`, `Orbit.lean:19,31,46,51,94`; barycenter `README:9-15` vs `Statement.lean:44-50`, `Points.lean:38-45,117-131`; switched-obs `README:9-13` vs `Statement.lean:106-111`, `Main.lean:437,449,594,600`; tree-cover `README:9-13` vs `Statement.lean:52-54`, `Disconnected.lean:163`; odd-coeff `README:15-21` vs `Statement.lean:47-52`, `Certificate.lean:897`; bordered-horn `README:33-37` vs `Statement.lean:71`, `Main.lean:17`; harmonic-value-two `README:27-29` vs `Statement.lean:31-40`, `Main.lean:428`. | claim_evidence_audit; logical_coherence_review; assumption_surfacing_review; evidence_grading |
| SF-02 | medium | high | Thrackle formal verification table lists unproved `def Statement` (Conway's conjecture) as "Theorem 1" while header claims "Lean proves every numbered statement"; actual Theorem 1 clauses (a–c) are proved separately. Static audit marks `Statement` and `restrict` as non-theorems. | `README:59-70`; `ConwayThrackle/Statement.lean:55` (`def`); `O6Restrict.lean:34` (`def`); `data/lean_static_audit.json` (is_theorem false). | claim_evidence_audit; logical_coherence_review; claim_provenance_verification |
| SF-03 | medium | high | exact-query-all-gaps README line 7 claims every theorem kernel-checked, but `ExactGapFamilyTwo` has no successful build at any commit and pinned run group 1 cancelled at 350.1 min; `Statement` is an unproved Definition 1 target. Other two projects built/reused verified. | `README:7,19-65`; `ExactQueryAllGaps/Statement.lean:67`; `audits/github-history-and-ci.md:150-162,233`. | claim_evidence_audit; claim_provenance_verification; evidence_grading |
| SF-04 | medium | high | All 76 current `precise form` records explicitly self-attribute (`stated by us` 66 / `precise form that we state` 10; 58 have outside-Lean notes), but GH-06 shows four re-published READMEs dropped ownership caveats (`borcea`, `bordered-horn`, `ppt-squared`, `casas`), weakening scope provenance. | `data/records.json` (76 phrase records; 58 with outside notes); `audits/github-history-and-ci.md:237`; the four READMEs at lines 3-7. | claim_provenance_verification; claim_evidence_audit; evidence_grading |
| SF-05 | info | high | Outside-Lean scope is disclosed rather than hidden in the sample; residual gaps are literature citations (not read/cited), operational tick cost model, and cited lower bounds. 119/202 records have outside-Lean notes; sample 32/45. | `data/records.json`; path-cover `README:17,29-31`; borsuk `README:3,28-32`; atomic-dual `README:24`; ternary `README:19,37-39`; kalman `README:38`; thrackle `README:121-125`. | evidence_grading; assumption_surfacing_review; analytic_confidence_assessment |
| SF-06 | info | high | Static declaration-link checks are clean in sample (links exist, in range; 0 sorry/admit/axiom code tokens); 2/45 have no `Statement.lean` (atomic-dual, big-match); thrackle has a macro syntax flag. Link integrity is not proof validity. | `data/lean_static_audit.json`; `data/records_summary.md`; `ConwayThrackle/RankParitySum.lean:228`. | claim_evidence_audit; evidence_grading; analytic_confidence_assessment |

## All `precise form` / `stated by us` records (76) and disclosure status

Every one of the 76 current records containing `precise form` or `stated by us` explicitly identifies the precise statement as the authors' (`stated by us` 66; `precise form that we state` 10). The "Outside-Lean notes" column gives count of lexical outside-Lean notes in the record; "Restatement disclosed" is `yes (explicit)` for all 76. The four GH-06 records (`borcea`, `bordered-horn`, `ppt-squared`, `casas`) do not currently contain these phrases; they had ownership caveats removed on re-publication.

| field | id | README line(s) | wording | outside-Lean notes | restatement disclosed |
|---|---|---|---|---|---|
| 0 | `almost-periodic-cesaro` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `bipyramid-fuglede` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `block-jacobi-lieb-thirring` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `commuting-dilation-lower-bound` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `five-point-fuglede` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `foguel-hankel-car-bound` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `four-point-fuglede` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `kuramoto-four-cluster-saddle` | L3 | stated by us | yes (2) | yes (explicit) |
| 0 | `quantum-reset-speed-limit` | L3 | stated by us | yes (1) | yes (explicit) |
| 0 | `sector-three-by-three-excess` | L3 | stated by us | yes (2) | yes (explicit) |
| 0 | `sectorial-product-eigenvalues` | L3 | stated by us | no (0) | yes (explicit) |
| 0 | `tetrablock-parrott-four-by-four` | L3 | stated by us | yes (2) | yes (explicit) |
| 0 | `varopoulos-quadratic-constant` | L3 | stated by us | no (0) | yes (explicit) |
| 0 | `weyl-divisible-not-generated` | L3 | stated by us | no (0) | yes (explicit) |
| 1 | `cone-filtrations-general` | L3 | stated by us | yes (1) | yes (explicit) |
| 1 | `matrix-moments-crossed-lines` | L3 | stated by us | yes (1) | yes (explicit) |
| 1 | `matrix-moments-least-rank` | L3 | stated by us | yes (1) | yes (explicit) |
| 2 | `barycenter-support-three` | L3 | stated by us | yes (1) | yes (explicit) |
| 2 | `gaussian-ridge-approximation` | L3 | stated by us | yes (1) | yes (explicit) |
| 2 | `hyperplane-cells-circumradius` | L3 | stated by us | yes (1) | yes (explicit) |
| 2 | `polyak-target-misspecification` | L3 | stated by us | no (0) | yes (explicit) |
| 2 | `sinkhorn-uniform-contraction` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 2 | `toeplitz-splitting-explicit` | L3 | stated by us | yes (1) | yes (explicit) |
| 2 | `two-column-equality` | L3 | stated by us | yes (1) | yes (explicit) |
| 3 | `adversarial-estimation-radius` | L3 | stated by us | yes (1) | yes (explicit) |
| 3 | `barrier-degree-margin` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `drift-p-minimum-time` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `g1-absolute-stability-interval` | L3 | stated by us | yes (1) | yes (explicit) |
| 3 | `laplacian-signed-forts` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `pointwise-noise-multipliers` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `rational-plateau-gap` | L3 | stated by us | yes (2) | yes (explicit) |
| 3 | `real-complex-output-feedback` | L3 | stated by us | yes (1) | yes (explicit) |
| 3 | `switched-lyapunov-pieces` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `switched-lyapunov-ratio` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `switched-minimal-generic` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `switched-minimal-realization` | L3 | stated by us | no (0) | yes (explicit) |
| 3 | `zames-falb-discrete-no-multiplier` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 3 | `zames-falb-two-frequencies` | L3 | stated by us | no (0) | yes (explicit) |
| 4 | `bcmp-k1-h1` | L3 | stated by us | yes (1) | yes (explicit) |
| 4 | `bcmp-k10-reset-uniformisation` | L3 | stated by us | yes (3) | yes (explicit) |
| 4 | `bcmp-k11-landing-ambiguity` | L3,L16 | stated by us | yes (3) | yes (explicit) |
| 4 | `bcmp-k12-segment-coherence` | L3 | stated by us | no (0) | yes (explicit) |
| 4 | `bcmp-k14-public-bound` | L3 | stated by us | no (0) | yes (explicit) |
| 4 | `bcmp-k2-gs-memory` | L3 | stated by us | yes (1) | yes (explicit) |
| 4 | `bcmp-k3-theorem-r` | L3 | stated by us | yes (3) | yes (explicit) |
| 4 | `bcmp-k4-compressed-gs` | L3 | stated by us | yes (1) | yes (explicit) |
| 4 | `bcmp-k5-binary-simulation` | L3 | stated by us | yes (1) | yes (explicit) |
| 4 | `bcmp-k6-profile-tower` | L3 | stated by us | yes (2) | yes (explicit) |
| 4 | `bcmp-k7-hs-memory` | L3 | stated by us | yes (2) | yes (explicit) |
| 4 | `bcmp-k8-residual-index` | L3 | stated by us | yes (3) | yes (explicit) |
| 5 | `partition-polytope-diameter` | L3 | stated by us | no (0) | yes (explicit) |
| 6 | `divisible-cptp-intrinsic-time` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 6 | `isoholonomic-mixed-tightness` | L3 | stated by us | yes (1) | yes (explicit) |
| 6 | `kochen-specker-measure` | L3 | precise form that we state | no (0) | yes (explicit) |
| 6 | `pauli-layer-t-count` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 6 | `qubit-ppt-no-symmetric-extension` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 6 | `qutrit-superactivation-certificate` | L3 | stated by us | no (0) | yes (explicit) |
| 6 | `stabilizer-rank-galois` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 7 | `aliquot-smooth-totients` | L3 | stated by us | yes (2) | yes (explicit) |
| 7 | `b3-liminf-limsup-block-law` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 7 | `b3-lower-limit` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `balanced-nyman-positive-gain` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `chowla-cosine-doubling` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `harmonic-interval-comparable` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `harmonic-interval-connected` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `harmonic-interval-region` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `harmonic-interval-second-floor` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `harmonic-interval-unit-fraction` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `harmonic-interval-value-two` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `lattice-irreducible-transference` | L3 | stated by us | yes (2) | yes (explicit) |
| 7 | `totient-pair-omega` | L3 | stated by us | yes (1) | yes (explicit) |
| 7 | `zaremba-two-seven-family` | L3 | precise form that we state | yes (1) | yes (explicit) |
| 8 | `lipsdp-exactness` | L3 | stated by us | yes (1) | yes (explicit) |
| 8 | `nuclear-bias-dimension` | L3 | stated by us | yes (1) | yes (explicit) |
| 8 | `nuclear-bias-pairs` | L3 | stated by us | yes (1) | yes (explicit) |
| 9 | `odd-coefficient-lehmer-constant` | L3 | precise form that we state | yes (3) | yes (explicit) |

## Method application log

All seven methods were applied to every sampled record; concrete method IDs are attached to findings.

| Method ID | Application |
|---|---|
| `critical_review.logical_coherence_review` | Compared README premise/conclusion structure with Lean Statement; separated formal-claim implication validity from proof truth (no proof checking). Flagged cases where Statement weakens but doesn't contradict prose. |
| `critical_review.assumption_surfacing_review` | Surfaced implicit assumptions: ambient dimension/distinctness, self-realization, specific witness function/input, tick cost model, cited literature. Rated critical/supporting and disclosed/undisclosed. |
| `critical_review.claim_evidence_audit` | Bound each README claim to declaration links, formal-scope/outside notes and static link data; flagged overclaims (thrackle row, exact-query kernel-checked) and under-linkage (barycenter/kalman aux facts). |
| `critical_review.research_design_critique` | Assessed whether the formalization design (single `Statement` vs separate theorem pack, existential packaging, source model translation) supports the README's claimed inferential reach. |
| `osint_integrity.claim_provenance_verification` | Traced claims to source-clone declarations and README self-attribution; distinguished self-stated "precise form" from source wording; checked GH-06 scope-ownership removal. |
| `research_methods.evidence_grading` | Graded evidence directness (formal theorem vs auxiliary theorem vs def Prop vs cited literature vs outside-Lean computation); no low-quality source was treated as proof of a theorem. |
| `research_methods.analytic_confidence_assessment` | Confidence high for textual/structural comparisons grounded in exact lines; medium for proof/definition equivalence (nuclear); weakest-dimension discipline noted in limitations. |

## Limitations and next checks

**Limitations**
- Textual/structural only: no Lean builds, proof checking, independent kernel re-check, or PDF reading. A matching statement may still be false or unproved; specialist proof validity is `not_assessable` here.
- Sample 45/202; 25/76 phrase records; 32/119 outside-Lean records; counts are descriptive, not population estimates.
- `aligned_with_caveat` vs `weakened_or_restated` is a judgment about packaging; mathematical equivalence of definitions was not proved.
- CI status is taken from `audits/github-history-and-ci.md` (GH-01/GH-02, pinned run 51438228280); no rerun/log re-inspection.
- For multi-project problem dirs (two-column-equality, bcmp-k11, harmonic-interval-value-two-count, casas) we compared the project linked from the README main declaration, not every support project.
- Evidence paths `problems/...` refer to the read-only source clone; `audits/...` and `data/...` to this audit repo. Line numbers reflect pinned extraction.

**Next checks**
1. Strengthen/re-link main `Statement` declarations for `kalman`, `barycenter`, `switched-observability`, `tree-cover`, `odd-coefficient`, `bordered-horn`, `harmonic-interval-value-two-count` (SF-01), or make the main declaration a conjunction of the explicit witness theorems.
2. Fix thrackle table wording (SF-02) and exact-query CI/kernel claim (SF-03); obtain a green build for `exact-query-all-gaps/ExactGapFamilyTwo` or label it CI-unverified.
3. Restore GH-06 ownership caveats for `borcea`, `bordered-horn`, `ppt-squared`, `casas` and add a machine-readable scope field.
4. Expert-review statement/definition equivalence and proof validity for the three `weakened_or_restated` records and outside-Lean-dependent records (`path-cover`, `borsuk`, `atomic-dual`, `ternary`, `rational-plateau`).
5. Compare the 76 self-attributed precise forms with their cited source papers for scope drift beyond what README self-attribution records.
6. Run independent `lean4checker`/fresh builds on a sample to test reuse claims and detect unbuilt declaration roots.
