---
id: ISSUE-011
title: "Restore dropped ownership/'precise form' caveats in seven re-published records"
severity: medium
priority: P2
category: attribution
labels: ["documentation", "attribution"]
confidence: high
submit_ready: true
affected: ["borcea-one-variance-degree-four (lean/README.md)", "bordered-horn-copositive-six-parrilo (lean/README.md)", "casas-alvero-support-f1", "harmonic-interval-value-two-count", "ppt-squared-four-cptp-bridge (README and Statement.lean docstring)", "g1-stability-and-zames-falb (consolidates withdrawn g1-absolute-stability-exact)", "pair-mortality-rational-parameters (consolidates withdrawn pair-mortality-finitely-many-bases)"]
source_finding_ids: ["SF-04", "GH-06"]
source_candidate_ids: ["FRESH-CATALOGUE-DOCS-07"]
---

## Summary

Seven entries restored or consolidated on 23 December had an explicit first-paragraph ownership/priority caveat in their withdrawn 21 December versions. The current READMEs were rewritten, still contain '## Our contribution' sections describing what is proved, but no longer carry the withdrawn phrases stating that the restricted or 'precise form' formulation is the authors' own: five restored entries (borcea, bordered-horn, casas, harmonic-interval-value-two-count, ppt-squared) and two consolidated entries (g1-stability-and-zames-falb, pair-mortality-rational-parameters). Prior audit reported four such drops; fresh diff finds seven current entries.

## Impact

Readers comparing a re-published result to the source literature no longer see the explicit withdrawn self-scoping caveat; the current contribution sections state the results but do not always identify the source's broader question or state that the restriction/precise form is the authors' own.

## Evidence

- `git show b520eda:problems/casas-alvero-support-f1/README.md:3 vs current README:3` — Old: 'We prove, in a precise form that we state...'; current opens 'The Casas–Alvero conjecture asks...' without the ownership phrase.
- `git show b520eda:problems/ppt-squared-four-cptp-bridge/README.md:3 vs current README:3` — Old: 'We prove, in a precise form that we state...'; current opens with the PPT squared question; ppt Statement.lean:16 old docstring 'the statement below is ours' was replaced.
- `git show b520eda:problems/borcea-one-variance-degree-four/README.md:3 and lean/README.md:35,38 vs current` — Old top-level README 'We settle the case of degree four...'; old lean/README 'the restriction to degree four is ours' and 'the restriction to real zeros and to an extreme zero is ours' removed in current lean/README.
- `git show b520eda:problems/bordered-horn-copositive-six-parrilo/README.md:3 and lean/README.md:25 vs current` — Old 'We answer the case of bordered Horn matrices...'; old lean/README 'The restriction to this family is ours' removed in current lean/README.
- `git diff b520eda fa9259a -- problems/harmonic-interval-value-two-count/README.md` — Old line 3 'We prove, in a precise form that we state, two theorems...' replaced by a clean exposition with an 'Our contribution' section; the withdrawn ownership wording is gone.
- `git show b520eda:problems/g1-absolute-stability-exact/README.md:3 vs problems/g1-stability-and-zames-falb/README.md:3` — Old: 'We prove a precise form, stated by us, of the question...'; new consolidated README opens 'How steep can a static nonlinearity be...' with no 'stated by us' phrase.
- `git show b520eda:problems/pair-mortality-finitely-many-bases/README.md:3 vs problems/pair-mortality-rational-parameters/README.md:3` — Old: 'We prove, in a precise form that we state, that for every H...'; new consolidated README opens 'Fix a rational 2x2 matrix H...' with no ownership phrase.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
# withdrawn 21 December versions (commit b520eda is in main's history):
git show b520eda:problems/casas-alvero-support-f1/README.md | sed -n 3p
git show b520eda:problems/ppt-squared-four-cptp-bridge/README.md | sed -n 3p
git show b520eda:problems/ppt-squared-four-cptp-bridge/lean/CptpBridgeFour/Statement.lean | sed -n '15,17p'
git show b520eda:problems/borcea-one-variance-degree-four/lean/README.md | sed -n '35,38p'
git show b520eda:problems/bordered-horn-copositive-six-parrilo/lean/README.md | sed -n 25p
git show b520eda:problems/harmonic-interval-value-two-count/README.md | sed -n 3p
git show b520eda:problems/g1-absolute-stability-exact/README.md | sed -n 3p
git show b520eda:problems/pair-mortality-finitely-many-bases/README.md | sed -n 3p
# compare with the current records and grep for the dropped phrases:
grep -RniE 'ours|precise form|stated by us' problems/{casas-alvero-support-f1,ppt-squared-four-cptp-bridge,borcea-one-variance-degree-four,bordered-horn-copositive-six-parrilo,harmonic-interval-value-two-count,g1-stability-and-zames-falb,pair-mortality-rational-parameters}/README.md
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Each rewritten entry retains a sentence stating which formulation/scope is the authors' own, or an explicit 'Our contribution' statement of novelty, especially where the result answers or restates a source question. |
| **Actual** | The withdrawn explicit self-scoping phrases are absent from all seven current READMEs, although each current README has a '## Our contribution' section and scope statement in its title/intro. |

## Proposed fix

Add one sentence to each affected record (top-level README or lean/README as appropriate) explicitly identifying the restricted/precise formulation as the authors' own while keeping the new exposition; for ppt decide whether to restore the Statement.lean docstring caveat; keep Lean statements unchanged.

## Acceptance criteria

- [ ] Each of the seven records explicitly states that the specific family/restricted/precise formulation is the authors' own (not merely that they prove a result).
- [ ] Site/root summaries are consistent with that hedge.
- [ ] No Lean statement linkage or theorem statement changes as a result of the edit.

## Notes / uncertainty

An earlier check verified the borcea/bordered-horn caveats lived in lean/README.md and casas/ppt in top-level README; a fresh diff additionally verifies harmonic and the two consolidated READMEs. All seven now have '## Our contribution' sections, so if maintainers consider those sufficient this issue could be closed or reduced to minor. Corrected ppt line reference: problems/ppt-squared-four-cptp-bridge/lean/CptpBridgeFour/Statement.lean:16. Lean statement code is unchanged. Related to the separate catalogue-summary hedge issue.
