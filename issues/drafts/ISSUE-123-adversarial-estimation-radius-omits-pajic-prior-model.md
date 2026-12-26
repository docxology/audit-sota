---
id: ISSUE-123
title: "adversarial-estimation-radius credits Mo-Murray with introducing the bounded-noise corrupted-sensor model"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/adversarial-estimation-radius/README.md:3", "https://doi.org/10.1109/ICCPS.2014.6843720", "https://doi.org/10.1109/CDC.2015.7403135", "https://doi.org/10.1109/ChiCC.2015.7260376", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

At `problems/adversarial-estimation-radius/README.md:3` the record describes "Mo and Murray's model of state estimation with bounded noise and corrupted sensors" and then says "Mo and Murray introduced the model and bounded this error between $`\delta\max_K\sqrt{\sigma(P_K)}`$ and $`\sqrt2`$ times that value [Model and two-sided bound, Theorem 2 and (3)](https://doi.org/10.1109/ChiCC.2015.7260376)". The bounded-noise corrupted-sensor model was introduced and analyzed earlier by Pajic et al. in *Robustness of attack-resilient state estimators* (2014 ACM/IEEE International Conference on Cyber-Physical Systems, April 2014, pp. 163-174, DOI `10.1109/ICCPS.2014.6843720`) and *Attack-resilient state estimation in the presence of noise* (2015 54th IEEE Conference on Decision and Control, December 2015, DOI `10.1109/CDC.2015.7403135`). Mo and Murray's own CCC 2015 paper (DOI `10.1109/ChiCC.2015.7260376`) cites Pajic et al. for the bounded-noise model and itself contributes the multi-dimensional static minimax formulation and two-sided error bound (Theorem 2 and (3)) and the largest-diameter formula. This is a model-introduction attribution issue; the record's theorem, proof, formula and Lean declarations remain valid.

## Impact

Readers of `problems/adversarial-estimation-radius/README.md:3` are told that Mo and Murray introduced the bounded-noise corrupted-sensor model and are not given the Pajic et al. ICCPS 2014 and CDC 2015 references. This misattributes the origin of the model and omits the prior attack-resilient estimation work, while the record's own theorem, closed form and Lean formalization stand independently. The defect is attribution and literature completeness in one introductory sentence.

## Evidence

- `problems/adversarial-estimation-radius/README.md:3` (commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2) — "We prove a precise form, stated by us, of the exact worst-case error in Mo and Murray's model of state estimation with bounded noise and corrupted sensors: the largest Chebyshev radius of the sets of states compatible with an output equals half their largest diameter, for all dimensions, all matrices, every number of corrupted sensors and every noise level. Mo and Murray introduced the model and bounded this error between $`\delta\max_K\sqrt{\sigma(P_K)}`$ and $`\sqrt2`$ times that value [Model and two-sided bound, Theorem 2 and (3)](https://doi.org/10.1109/ChiCC.2015.7260376). Under their hypotheses our theorem makes the lower side exact. We did not find the theorem or the closed form in the literature."
- `problems/adversarial-estimation-radius/README.md:21` — "If $`G`$ has full rank, $`2l\le m`$ and every $`H_K`$ with $`|K|=m-2l`$ has full column rank, Mo and Murray's formula for the largest diameter gives the closed form $`e^*=\delta\max_{|K|=m-2l}\sqrt{\sigma(P_K)}`$ ... The factor $`\sqrt2`$ that Jung's theorem (cited, not read; as used by Mo and Murray) left in their upper bound is not needed." The record legitimately uses Mo and Murray's two-sided bound and diameter formula; those are not at issue.
- `problems/adversarial-estimation-radius/lean/README.md:50-52` — "Theorem 2 of Mo and Murray (the largest diameter through the matrices `P_K`), their bound (3), Jung's theorem `r ≤ d/√2` ... Their formula for the diameter is proved in Lean as `AdversarialRadius.moMurray_diameter`." The Lean notes credit Mo and Murray for Theorem 2 and bound (3), not for introducing the model; no Lean change is needed.
- `https://doi.org/10.1109/ICCPS.2014.6843720` — Miroslav Pajic, James Weimer, Nicola Bezzo, Paulo Tabuada, Oleg Sokolsky, Insup Lee, George J. Pappas, *Robustness of attack-resilient state estimators*, 2014 ACM/IEEE International Conference on Cyber-Physical Systems (ICCPS), April 2014, pp. 163-174, DOI `10.1109/ICCPS.2014.6843720`. The abstract describes state estimation in the presence of attacks "for systems with noise and modeling errors"; Mo and Murray cite this paper as [19].
- `https://doi.org/10.1109/CDC.2015.7403135` — Miroslav Pajic, Paulo Tabuada, Insup Lee, George J. Pappas, *Attack-resilient state estimation in the presence of noise*, 2015 54th IEEE Conference on Decision and Control (CDC), December 2015, DOI `10.1109/CDC.2015.7403135`. The abstract states: "We consider the problem of attack-resilient state estimation in the presence of noise. We focus on the most general model for sensor attacks where any signal can be injected via the compromised sensors. An l0-based state estimator that can be formulated as a mixed-integer linear program and its convex relaxation based on the l1 norm are presented. For both l0 and l1-based state estimators, we derive rigorous analytic bounds on the state-estimation errors. We show that the worst-case error is linear with the size of the noise..." This is the bounded-noise corrupted-sensor model with sparse arbitrary sensor attacks.
- `https://doi.org/10.1109/ChiCC.2015.7260376` — Yilin Mo and Richard M. Murray, *Multi-dimensional state estimation in adversarial environment*, 2015 34th Chinese Control Conference (CCC), July 2015, DOI `10.1109/ChiCC.2015.7260376`; public PDF at `https://authors.library.caltech.edu/60241/2/mm15-ccc_s.pdf`. The paper's introduction says: "A more realistic system model with bounded noise is considered by Pajic et al. [19]. They propose an estimator by solving an L0 norm minimization problem and provide performance bound on the estimation error." Its reference [19] is the Pajic et al. ICCPS 2014 paper. Mo and Murray describe their own contribution as: "The problem is formulated as a minimax optimization, where one seeks to construct an optimal estimator that minimizes the 'worst-case' error against all possible manipulations by the attacker and all possible sensor noises"; "This paper generalizes our previous works on secure estimation [22, 23], which consider designing the optimal estimator for a scalar state and minimizes the 'worst-case' mean squared error. In this paper, we derive the optimal estimator for a vector state, with the caveat that the noise is L2 bounded." Their abstract states they "provides upper and lower bound for the worst case estimation error when the system remains observable after removing any set of 2l sensors." Thus Mo and Murray cite Pajic et al. for the bounded-noise model and own the static minimax two-sided bound (Theorem 2 and (3)).
- Chronology: Pajic et al.'s bounded-noise corrupted-sensor model papers are ICCPS 2014 and CDC 2015; Mo and Murray's CCC 2015 paper is July 2015 and explicitly cites the 2014 Pajic et al. paper for the bounded-noise model.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/adversarial-estimation-radius/README.md | sed -n '3p;21p'
nl -ba problems/adversarial-estimation-radius/lean/README.md | sed -n '50,52p'

# Publisher metadata for the three primary papers
for doi in 10.1109/ICCPS.2014.6843720 10.1109/CDC.2015.7403135 10.1109/ChiCC.2015.7260376; do
  curl -sL "https://api.crossref.org/works/$doi" | jq -r '[.message.DOI, .message.title[0], (.message.author | map(.given + " " + .family) | join(", ")), (.message.published["date-parts"][0] | join("-")), .message["container-title"][0]] | @tsv'
done

# Mo-Murray's own attribution to Pajic et al. [19]
curl -sL https://authors.library.caltech.edu/60241/2/mm15-ccc_s.pdf -o momurray.pdf
pdftotext momurray.pdf - | grep -n -A4 -B2 'Pajic et al'
```

The repository commands show the "Mo and Murray introduced the model" sentence and the record's use of Mo and Murray's Theorem 2 and (3); the Crossref loop prints the titles, authors, venues and dates of the Pajic ICCPS 2014, Pajic CDC 2015 and Mo-Murray CCC 2015 papers; the Mo-Murray extraction shows its explicit citation of Pajic et al. [19] for the bounded-noise model.

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/adversarial-estimation-radius/README.md:3` credits Pajic et al. (ICCPS 2014, DOI `10.1109/ICCPS.2014.6843720`; CDC 2015, DOI `10.1109/CDC.2015.7403135`) with the bounded-noise corrupted-sensor model with sparse arbitrary sensor attacks, and presents Mo and Murray (CCC 2015, DOI `10.1109/ChiCC.2015.7260376`) as formulating the multi-dimensional static minimax problem and proving the two-sided bound between $`\delta\max_K\sqrt{\sigma(P_K)}`$ and $`\sqrt2`$ times that value (Theorem 2 and (3)) and the largest-diameter formula in that model. The record's own theorem and closed form remain new and unchanged. |
| **Actual** | `README.md:3` says "Mo and Murray introduced the model" and cites only Mo and Murray's DOI; the Pajic et al. ICCPS 2014 and CDC 2015 papers are not mentioned. |

## Proposed fix

Revise the attribution sentence at `problems/adversarial-estimation-radius/README.md:3`; leave the theorem, proof, formulas, Lean declarations, formal-scope table and build instructions unchanged.

1. Replace "Mo and Murray's model" / "Mo and Murray introduced the model" with the bounded-noise corrupted-sensor model introduced/analysed by Pajic et al. in the ICCPS 2014 and CDC 2015 papers, adding full citations with titles, authors, venues, dates and DOI links (`https://doi.org/10.1109/ICCPS.2014.6843720`, `https://doi.org/10.1109/CDC.2015.7403135`).
2. Present Mo and Murray (CCC 2015, DOI `https://doi.org/10.1109/ChiCC.2015.7260376`) as formulating the multi-dimensional static minimax estimation problem in that bounded-noise corrupted-sensor model and proving the two-sided bound between $`\delta\max_K\sqrt{\sigma(P_K)}`$ and $`\sqrt2`$ times that value (their Theorem 2 and (3)), plus the largest-diameter formula that the record uses at line 21.
3. Keep the record's theorem statement, "Under their hypotheses our theorem makes the lower side exact", the Joseph-Jung citation qualification, and "We did not find the theorem or the closed form in the literature" unchanged in substance. Do not attribute Mo and Murray's two-sided bound or diameter formula to Pajic et al., and do not claim Pajic et al. proved the record's radius-diameter equality.
4. Optionally add the Pajic et al. citations to the "Cited from the literature" list in `problems/adversarial-estimation-radius/lean/README.md:49-53` for completeness; no Lean file or declaration may change.

## Acceptance criteria

- [ ] `problems/adversarial-estimation-radius/README.md:3` no longer says Mo and Murray introduced the bounded-noise corrupted-sensor model; it credits Pajic et al., ICCPS 2014 (DOI `10.1109/ICCPS.2014.6843720`, April 2014) and CDC 2015 (DOI `10.1109/CDC.2015.7403135`, December 2015), with their titles/authors/venues.
- [ ] Mo and Murray, CCC 2015 (DOI `10.1109/ChiCC.2015.7260376`), remain credited for the multi-dimensional static minimax formulation, the two-sided bound (Theorem 2 and (3)) and the largest-diameter formula used by the record.
- [ ] The record's theorem, proof outline, closed form, Jung and Kirszbraun-Valentine qualifications, Lean declarations, formal-scope table and build instructions are unchanged.
- [ ] No citation attributes Pajic et al.'s work to the record's exact radius-diameter theorem, and no citation attributes Mo and Murray's two-sided bound or diameter formula to Pajic et al.

## Notes / uncertainty

Pajic et al. (ICCPS 2014) describes attack-resilient state estimation "for systems with noise and modeling errors"; Pajic et al. (CDC 2015) explicitly treats attack-resilient state estimation "in the presence of noise" and derives `l0`/`l1` estimator error bounds. Mo and Murray's own text explicitly cites Pajic et al. [19] (the ICCPS 2014 paper) for "a more realistic system model with bounded noise" and describes their own contribution as a vector-state optimal estimator with `L2`-bounded noise and upper/lower worst-case error bounds. This issue asks for attribution correction based on those primary texts; it does not independently verify every theorem of either paper or settle broader priority for bounded-noise estimation outside these citations.
