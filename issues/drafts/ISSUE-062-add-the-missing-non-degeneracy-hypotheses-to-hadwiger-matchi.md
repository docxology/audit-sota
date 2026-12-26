---
id: ISSUE-062
title: "Add the missing non-degeneracy hypotheses to hadwiger-matching-reduction-plane-seven Theorems 9 and 10"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "documentation", "mathematics"]
confidence: high
submit_ready: true
affected: ["problems/hadwiger-matching-reduction-plane-seven/README.md:27,54-63", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapWeight.lean:74-77,89-94", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapThresholdUnion.lean:72-77", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapGraph.lean:320-327", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CliqueMatching.lean:198-201", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapCount.lean:82-85", "problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapWeightThree.lean:27-32,118-128", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: ["DEEP-SCI3-002"]
---

## Summary

README Theorems 9 and 10 state 2^n <= 4 cm(Gamma_S) and 2^n <= 8 cm(Gamma_S) laws without the small-dimension/threshold hypotheses the Lean theorems require. For example, README:58-59 says nonempty sets of odd-weight vectors and sets above a weight threshold with 2n <= 3t+2 satisfy 2^n <= 4 cm, with no n >= 2 or 1 <= t < n, and README:55 says |S| <= 2 cm with no outer-direction condition. Lean requires 2 <= n for odd sets, 1 <= t < n for weight thresholds, 1 <= t < n and cap for threshold subsets, nonempty {Q=1} and 4 <= |V| for quadrics, 3 <= n and cap for the 8cm card bound, 1 <= t and t+2 <= n for the 8cm weight bound, 2 <= t, t < n and 3t+1 <= 2n <= 3t+2 for the 8cm threshold-subset bound, and d != 0 with d not in S for |S| <= 2 cm. As written the README claims are false at n=1.

## Impact

Readers checking small dimensions see counterexamples to the displayed README theorems and cannot tell what hypotheses Lean actually uses; the formal theorems remain true but the README does not state them faithfully.

## Evidence

- `problems/hadwiger-matching-reduction-plane-seven/README.md:27,54-63` — Theorem 9 says |S| <= 2 cm and |S| >= 2^(n-3) gives 2^n <= 8 cm without outer-direction or n>=3 hypotheses; Theorem 10 says odd-weight sets, weight-threshold sets with 2n <= 3t+2, threshold-subset caps with 3t+2=2n, etc. satisfy 2^n <= 4 cm with no non-degeneracy hypotheses.
- `problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapWeight.lean:74-77,89-94` — two_pow_le_four_mul_cm_of_odd requires h2 : 2 <= n; two_pow_le_four_mul_cm_of_weight requires ht1 : 1 <= t and htn : t < n.
- `problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapThresholdUnion.lean:72-77 and CapWeightThree.lean:27-32,118-128` — 4cm threshold-subset requires cap, 1 <= t, t < n, 3t+2=2n; 8cm weight requires 1 <= t and t+2 <= n; 8cm threshold-subset requires cap, 2 <= t, t < n and 3t+1 <= 2n <= 3t+2.
- `problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapGraph.lean:320-327; CliqueMatching.lean:198-201; CapCount.lean:82-85` — Quadric theorem requires nonempty {Q=1} and 4 <= |V|; 8cm card theorem requires 3 <= n and cap; cap bound |S| <= 2 cm requires cap and d != 0, d not in S.
- `counterexample in F_2^1` — V={0,1}, S={1}: S is a nonempty odd-weight sum-free cap and all vectors of weight > t=0 with 2*1 <= 3*0+2; capGraph S is edgeless because Adj x y iff x != y and x+y not in S and 0+1=1 in S; cm=0, so 2^1 <= 4*0 and 2^1 <= 8*0 are false.

## Reproduction

git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git; cd continuable-intelligence-mathematical-results; git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2; nl -ba problems/hadwiger-matching-reduction-plane-seven/README.md | sed -n '27p;54,63p'; nl -ba problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapWeight.lean | sed -n '74,94p'; nl -ba problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapWeightThree.lean | sed -n '27,32p;118,128p'; nl -ba problems/hadwiger-matching-reduction-plane-seven/lean/HadwigerAndPlane/HadwigerAndPlane/CapCount.lean | sed -n '82,85p'; python3 -c "V=[0,1];S={1};edges=[(x,y) for x in V for y in V if x<y and ((x^y) not in S)];print('edges=',edges,'cm=',0 if not edges else None,'2^1<=4*0:',2<=0,'2*1<=3*0+2:',2<=2)"

## Expected vs actual

| | |
|---|---|
| **Expected** | The README Theorem 9/10 statements should carry the same non-degeneracy hypotheses as the Lean declarations (n>=2 for odd/quadric 4cm bounds, nonempty {Q=1}, 1<=t<n for weight/threshold bounds, 2<=t<n and 3t+1<=2n<=3t+2 for 8cm threshold-subset, 3<=n and cap for 8cm card, outer d!=0,d notin S for |S|<=2cm), or otherwise restrict their ambient dimension/parameters. |
| **Actual** | The README omits those hypotheses; at n=1, S={1}, capGraph S is edgeless with cm=0, so the literal odd-weight, weight-threshold, threshold-subset and 8cm card claims are false (2 is not <= 4*0 or 8*0). |

## Proposed fix

Edit README.md:27 and :54-63 to state the non-degeneracy hypotheses alongside each class, matching CapWeight.lean, CapThresholdUnion.lean, CapGraph.lean, CliqueMatching.lean, CapCount.lean and CapWeightThree.lean. Optionally add a parenthetical that Lean's theorems use these hypotheses. No Lean changes are needed.

## Acceptance criteria

- [ ] Theorem 9/10 statements include the same non-degeneracy/range hypotheses as the corresponding Lean declarations or explicitly restrict their ambient dimension/parameters.
- [ ] The n=1, S={1} example no longer satisfies the stated README hypotheses.
- [ ] README verification table remains consistent with the cited Lean declarations.
