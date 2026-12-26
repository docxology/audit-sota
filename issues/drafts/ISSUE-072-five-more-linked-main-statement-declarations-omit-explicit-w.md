---
id: ISSUE-072
title: "Five more linked main `Statement` declarations omit explicit witnesses, attainment, or a displayed one-parameter clause from their README theorems"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "lean", "documentation"]
confidence: high
submit_ready: true
affected: ["problems/varopoulos-quadratic-constant/README.md:15,33", "problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Statement.lean:78-81", "problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Main.lean:13", "problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Sanity.lean:93", "problems/varopoulos-quadratic-constant/lean/README.md:42", "problems/copositive-hierarchy-strictness/README.md:19,44,46", "problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Statement.lean:47-49", "problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Orbit.lean:265", "problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Extras.lean:33", "problems/copositive-hierarchy-strictness/lean/README.md:36", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2", "varopoulos-quadratic-constant", "problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Main.lean:13-16", "problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Sanity.lean:93-96", "pentablock-rational-dilation", "problems/pentablock-rational-dilation/README.md:15,33,35", "problems/pentablock-rational-dilation/lean/PentablockDilation/Statement.lean:159-161,167-169", "problems/pentablock-rational-dilation/lean/PentablockDilation/Main.lean:56-60", "problems/pentablock-rational-dilation/lean/PentablockDilation/Contraction.lean:214-216", "pointwise-noise-multipliers", "problems/pointwise-noise-multipliers/README.md:18,35", "problems/pointwise-noise-multipliers/lean/PointwiseNoise/Statement.lean:81-88", "problems/pointwise-noise-multipliers/lean/PointwiseNoise/Main.lean:39-41,43,48,59,87,165,175,187,233,265-269", "prescribed-rates-range", "problems/prescribed-rates-range/README.md:9,27,29", "problems/prescribed-rates-range/lean/PrescribedRates/Statement.lean:34-37", "problems/prescribed-rates-range/lean/PrescribedRates/Main.lean:16,133,233,240-243"]
source_finding_ids: []
source_candidate_ids: ["DEEP-SCI1-001", "DEFREM-01"]
---

## Summary

Five additional records repeat the statement-packaging pattern: a README theorem displays an explicit witness/data/function, an attainment clause, or the one-parameter diagonal clause `diag(a,1,1,1,1)`, while the linked main `Statement` declaration is existential or weaker; the exact clauses are proved in separate Lean declarations and are sometimes mapped only in `lean/README.md`. Affected records: `varopoulos-quadratic-constant` (attainment), `copositive-hierarchy-strictness` (the one-parameter diagonal clause), `pentablock-rational-dilation` (explicit triple), `pointwise-noise-multipliers` (explicit data), and `prescribed-rates-range` (explicit function `f`).

## Impact

Readers and verifiers following the advertised main theorem links see weaker existential or three-part statements than the displayed README theorems, and may conclude that explicit witnesses or attainment clauses are unproved or not formalized. No theorem-falsity is alleged; the omitted facts are proved in auxiliary declarations in the same projects.

## Evidence

- `problems/varopoulos-quadratic-constant/README.md:15,33 and lean/VaropoulosConstant/Statement.lean:78-81, Main.lean:13, Sanity.lean:93, lean/README.md:42` — README Theorem ends 'The maximum ... exists and equals c_*'; Statement contains only three IsLeast clauses; main proves only those; isGreatest_norm : IsGreatest {...} cStar proves the maximum/attainment; lean/README maps the last sentence to isGreatest_norm.
- `problems/copositive-hierarchy-strictness/README.md:19,44,46 and lean/CopositiveHierarchy/Statement.lean:47-49, Orbit.lean:265, Extras.lean:33, lean/README.md:36` — README Theorem 1(b) states D=diag(a,1,1,1,1); :44 says Lean proves it; :46 footer links main_orbit; StatementOrbit quantifies over arbitrary positive diagonal d; main_orbit proves StatementOrbit; orbit_one_parameter proves exists a>0 with diag ![a,1,1,1,1] and least level s; lean/README maps Theorem 1(b) to both orbit_one_parameter and main_orbit.
- `problems/varopoulos-quadratic-constant/README.md:15 vs lean/VaropoulosConstant/Statement.lean:78-81` — README Theorem sentence says: 'The maximum of ||p(T_{x_1},T_{x_2},T_{x_3})|| over the data of (a) with ||p||<=1 exists and equals c_*.' Statement is only the conjunction of three IsLeast clauses (over all m, over m=2, and polarizationConstants), with no maximum-existence/attainment conjunct.
- `problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Main.lean:13-16; Sanity.lean:93-96; README.md:33` — main : Statement proves only the three IsLeast clauses. isGreatest_norm : IsGreatest {c | ...} cStar is proved separately in Sanity.lean:93 and the root README footer line 33 links main, gram_bound, three_pairs and extremal_boundedBy, not isGreatest_norm.
- `problems/pentablock-rational-dilation/README.md:15 vs lean/PentablockDilation/Statement.lean:159-169` — README Theorem says 'On C^3 let T=(A,S,P)=(E_{12},2E_{13},0)' and states (i)/(ii) for that T. Both Statement and StatementStrong begin `exists T : Fin 3 -> ...`, existentially quantifying T; StatementStrong is not a statement about the named triple.
- `problems/pentablock-rational-dilation/lean/PentablockDilation/Main.lean:56-60; Contraction.lean:214-216; README.md:35` — main_strong : StatementStrong and main : Statement are existential types; the proof of main_strong uses the explicit `triple` defined at Contraction.lean:215 (E12, 2E13, 0), and explicit facts such as triple_commute and not_hasDilationIn_triple are separate declarations. The README footer links only main and main_strong.
- `problems/pointwise-noise-multipliers/README.md:18 vs lean/PointwiseNoise/Statement.lean:81-88` — README Theorem 2 displays explicit data (a) T=2, x=(1,-1/2,-3/4), u=(0,0) and (b) T=m+2, x(t)=(-1/4)^{m-t}, x(m+1)=-1/2, x(m+2)=-3/4, u=e_t, etc. GapStatement is `forall m, (exists D : Data m 2, ...) and (exists D : Data m (m+2), ...)` and does not mention dataTwo or dataFull.
- `problems/pointwise-noise-multipliers/lean/PointwiseNoise/Main.lean:39-41,87,265-269; README.md:35` — gap_main : GapStatement proves the existential statement using dataTwo m and dataFull m (lines 266-269); explicit data definitions are at Main.lean:39 and :87 and explicit facts compatible_two/informative_two/not_hasMultipliers_two/compatible_full/informative_full/not_hasMultipliers_full/span_full are separate theorems (lines 43,48,59,165,175,187,233). Root README footer links gap_main and not_hasMultipliers_two only.
- `problems/prescribed-rates-range/README.md:9 vs lean/PrescribedRates/Statement.lean:34-37` — README Theorem 1 defines f(x)=x^(beta+gamma sin(log log x)) for x>1 with beta=3001/(2000h) and gamma=999/(2000h), and f=1 for x<=1, then states properties of that f. Statement is `forall h>=3, exists f, Continuous f and InRange h f and Regular f and forall b A, not Prescribes A b f`, quantifying f existentially.
- `problems/prescribed-rates-range/lean/PrescribedRates/Main.lean:16,133,233,240-243; README.md:29` — main : Statement is proved by passing fOf h (defined at Main.lean:16) to separate lemmas continuous_fex, inRange_fOf, regular_fex and not_prescribes_fOf; the root README footer at line 29 links main and other declarations but no theorem type carries the explicit f formula.

## Reproduction

git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git; cd continuable-intelligence-mathematical-results; git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2; nl -ba problems/varopoulos-quadratic-constant/README.md | sed -n '15p;33p'; nl -ba problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Statement.lean | sed -n '72,82p'; grep -n 'theorem main\|theorem isGreatest_norm' problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Main.lean problems/varopoulos-quadratic-constant/lean/VaropoulosConstant/Sanity.lean; nl -ba problems/copositive-hierarchy-strictness/README.md | sed -n '16,20p;44,47p'; nl -ba problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Statement.lean | sed -n '45,50p'; grep -n 'theorem main_orbit\|theorem orbit_one_parameter' problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Orbit.lean problems/copositive-hierarchy-strictness/lean/CopositiveHierarchy/Extras.lean

base=https://raw.githubusercontent.com/continuable-intelligence/continuable-intelligence-mathematical-results/d4a06d49ec8641a3e308f8447216cdc5d2685bb2/problems
curl -sL "$base/varopoulos-quadratic-constant/README.md" | sed -n '15p;33p'
curl -sL "$base/varopoulos-quadratic-constant/lean/VaropoulosConstant/Statement.lean" | sed -n '78,81p'
curl -sL "$base/varopoulos-quadratic-constant/lean/VaropoulosConstant/Main.lean" | sed -n '13,16p'
curl -sL "$base/varopoulos-quadratic-constant/lean/VaropoulosConstant/Sanity.lean" | sed -n '93,96p'
curl -sL "$base/pentablock-rational-dilation/README.md" | sed -n '15p;35p'
curl -sL "$base/pentablock-rational-dilation/lean/PentablockDilation/Statement.lean" | sed -n '159,169p'
curl -sL "$base/pentablock-rational-dilation/lean/PentablockDilation/Main.lean" | sed -n '56,60p'
curl -sL "$base/pentablock-rational-dilation/lean/PentablockDilation/Contraction.lean" | sed -n '214,216p'
curl -sL "$base/pointwise-noise-multipliers/README.md" | sed -n '18p;35p'
curl -sL "$base/pointwise-noise-multipliers/lean/PointwiseNoise/Statement.lean" | sed -n '81,88p'
curl -sL "$base/pointwise-noise-multipliers/lean/PointwiseNoise/Main.lean" | sed -n '39,41p;43p;48p;59p;87p;165p;175p;187p;233p;265,269p'
curl -sL "$base/prescribed-rates-range/README.md" | sed -n '9p;29p'
curl -sL "$base/prescribed-rates-range/lean/PrescribedRates/Statement.lean" | sed -n '34,37p'
curl -sL "$base/prescribed-rates-range/lean/PrescribedRates/Main.lean" | sed -n '16p;133p;233p;240,243p'

## Expected vs actual

| | |
|---|---|
| **Expected** | Either the main Statement/theorem type includes every README theorem clause and the problem README footer links it, or the footer links the separate declaration proving the omitted clause (isGreatest_norm for varopoulos; orbit_one_parameter for copositive) alongside main. Each record's linked main theorem/Statement includes the explicit data, witness, function, or attainment clause displayed in its README theorem, or the README identifies the linked declaration as an existential core and links the stronger declaration that states the displayed theorem. |
| **Actual** | Varopoulos Statement/main omit the attainment sentence and the footer links only main; copositive StatementOrbit is the general arbitrary-diagonal statement and the footer links only main_orbit, while orbit_one_parameter proves the displayed diag(a,1,1,1,1) clause and is referenced only in lean/README. The linked main declarations are existential or three-part statements: VaropoulosConstant.main proves only the three IsLeast clauses; PentablockDilation.main/main_strong quantify T existentially; PointwiseNoise.gap_main quantifies D existentially; PrescribedRates.main quantifies f existentially. The stronger explicit witnesses/attainment facts live in separate declarations not named by the root README theorem link. |

## Proposed fix

For varopoulos, add the attainment clause to Statement (or a full statement theorem) and link Sanity.isGreatest_norm in README.md:33 alongside main. For copositive, link Extras.orbit_one_parameter in README.md:46 for Theorem 1(b) (and optionally add the one-parameter form to StatementOrbit or a named statement). Keep lean/README mappings consistent. Add or rename a full-statement theorem for each affected record whose type contains the displayed explicit witness/data/function or attainment clause (or make the linked main use it), and update the root README formal-verification footer to label the existential core and link the stronger declaration when both are retained.

## Acceptance criteria

- [ ] Varopoulos README/main theorem or footer link exposes the attainment/existence clause and the declaration proving it.
- [ ] Copositive README footer links orbit_one_parameter (or a main statement with the literal diag(a,1,1,1,1) restriction) for Theorem 1(b).
- [ ] lean/README and README theorem mappings remain consistent.
- [ ] Each affected record's displayed main theorem maps to a Lean declaration whose type includes the named witness/data/function or attainment clause, or the README explicitly qualifies the linked main theorem as existential and links the stronger full-statement declaration.
- [ ] No root README theorem footer maps a displayed theorem to a weaker main declaration without a nearby stronger link.
- [ ] The strengthened declarations build under the record's pinned Lean toolchain without changing mathematical claims.

## Notes / uncertainty

All omitted clauses are proved in auxiliary Lean declarations; this is a statement-packaging and link-fidelity issue, not a proof error. Line references checked at commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2.
