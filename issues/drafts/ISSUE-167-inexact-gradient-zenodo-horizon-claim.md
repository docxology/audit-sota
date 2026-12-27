---
id: ISSUE-167
title: "inexact-gradient-worst-case still calls more than one step a further question without noting an unrefereed 20 December 2026 Zenodo candidate claiming the exact every-horizon worst case"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature"]
confidence: medium
submit_ready: true
affected:
  - "problems/inexact-gradient-worst-case/lean/README.md:90-93"
  - "problems/inexact-gradient-worst-case/GUIDE.pdf p.5 §8 Further questions (1),(3)"
  - "problems/inexact-gradient-worst-case/inexact-gradient-worst-case.pdf p.5 Further questions"
  - "https://doi.org/10.5281/zenodo.25459820"
  - "https://doi.org/10.5281/zenodo.25459819"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/inexact-gradient-worst-case/lean/README.md:90-93` says “Worst cases in dimension one, and more than one step, are further questions.” The note PDF p.5 and `GUIDE.pdf` p.5 §8 repeat that the exact multistep constant is the next question. An anonymous, unrefereed, AI-assisted Zenodo research candidate posted 20 December 2026 (DOI `10.5281/zenodo.25459820`, version `0.1.0-candidate`; concept DOI `10.5281/zenodo.25459819`) reports a written proof of the exact worst-case `C_N(h, δ)` for every horizon `N ≥ 2`, `0 < δ < 1` and `0 < h < 2/(1+δ)`, with worst functions needing two or three dimensions inside the intermediate window and the extremal supremum attained in dimension at most three. The candidate is not peer reviewed, is not formalised in a proof assistant, says its literature search was bounded and makes no priority claim; the record itself predates it (first added 2026-12-04/05, candidate dated 2026-12-20, snapshot 2026-12-25). The record's own Theorem 2, one-step results and Lean declarations are unaffected.

## Impact

Readers of the Lean README, note and GUIDE are told the multistep/dimension-one problems remain further questions without seeing that a public December 2026 candidate claims exact answers for every horizon. Conversely, the record should not be described as preempted or refuted, because the candidate is unreviewed, anonymous, AI-assisted, unformalised, makes no priority claim, and leaves endpoint and narrower cases outside its scope. The record's one-step theorems and Lean declarations remain valid.

## Evidence

- `problems/inexact-gradient-worst-case/lean/README.md:93` — “* Worst cases in dimension one, and more than one step, are further questions.”
- `problems/inexact-gradient-worst-case/lean/README.md:91-92` — “* The worst cases at the ends `h = 0` and `h = 2 / (1 + δ)` of the range of the source are the next question (at `h = 0` the step does not depend on the direction); the best stepsize is compared with every `h ≥ 0`.”
- `problems/inexact-gradient-worst-case/GUIDE.pdf` p.5 §8 — “Further questions. (1) The least `C_N` with `L_1 ‖∇f(x_N)‖² ≤ C_N (f(x_0) − f*)` after `N ≥ 2` steps at a fixed stepsize in the middle regime and a part of the right regime (Zhao: his result “does not determine the sharp multistep constant”). (2) The worst cases at `h = 0` and `h = 2/(1 + δ)`. (3) Worst cases in dimension one.”
- `problems/inexact-gradient-worst-case/inexact-gradient-worst-case.pdf` p.5 Further questions — “Further questions. Theorem 2 describes the best stepsize and the worst cases of one step for `0 < h < 2/(1 + δ)`. The next question is the exact multistep constant in the middle regime and in a part of the right regime; Zhao writes in his conclusion that his result “does not determine the sharp multistep constant”. The worst cases at the ends `h = 0` and `h = 2/(1 + δ)` of the range of [2] are a further question.”
- `https://doi.org/10.5281/zenodo.25459820` / `https://zenodo.org/api/records/25459820` — record 25459820, concept record 25459819, publication date 2026-12-20, version `0.1.0-candidate`, creator Anonymous, title “Relatively inexact gradient descent: the exact worst case for every horizon and the choice of step”.
- Zenodo description — labels the item “Unrefereed research candidate”, says “The literature search was bounded; no priority claim is made”, and under Assurance states: “AI-assisted; internally checked; not peer reviewed; not formalised in a proof assistant.” Theorem 1 reports the exact worst-case value `C_N(h, δ)` for every `N ≥ 2`, `0 < δ < 1`, `0 < h < 2/(1+δ)`; the description says that inside the two-threshold window “the worst functions need two or three dimensions” and that the extremal supremum is attained in dimension at most three.
- Target record first added by commit `99d5fe0` (2026-12-04/05); snapshot commit `d4a06d49ec8641a3e308f8447216cdc5d2685bb2` is dated 2026-12-25.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/inexact-gradient-worst-case/lean/README.md | sed -n '88,95p'
pdftotext -layout problems/inexact-gradient-worst-case/GUIDE.pdf - | grep -n -A5 'Further questions'
pdftotext -layout problems/inexact-gradient-worst-case/inexact-gradient-worst-case.pdf - | grep -n -B1 -A6 'Further questions'
curl -sSL https://zenodo.org/api/records/25459820 | jq '{id,conceptrecid,doi,publication_date:.metadata.publication_date,version:.metadata.version,creators:.metadata.creators,title:.metadata.title}'
curl -sSL https://zenodo.org/api/records/25459820 | jq -r '.metadata.description' | grep -o -E 'Unrefereed research candidate|no priority claim is made|AI-assisted[^<]*'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The Scope/Further-questions prose notes, with explicit caveats, that a 20 December 2026 anonymous, unrefereed, AI-assisted, non-formalised Zenodo candidate claims an exact every-horizon multistep worst case for `0 < h < 2/(1+δ)`, while retaining the endpoint cases `h = 0` and `h = 2/(1+δ)` and any genuinely open narrower one-step dimension-one question; the record does not adopt the candidate's claims unqualified. |
| **Actual** | `lean/README.md:93`, `GUIDE.pdf` p.5 §8 and note PDF p.5 list multistep (and dimension-one) worst cases as further questions with no mention of DOI `10.5281/zenodo.25459820` or its scope and caveats. |

## Proposed fix

Add a qualified literature/status note to `problems/inexact-gradient-worst-case/lean/README.md:90-93` and consistently in `GUIDE.pdf` p.5 §8 and the note PDF p.5 Further questions. State that an anonymous, unrefereed, AI-assisted Zenodo candidate (DOI `10.5281/zenodo.25459820`, version `0.1.0-candidate`, 20 December 2026; concept DOI `10.5281/zenodo.25459819`), not formalised in a proof assistant and making no priority claim, reports a written proof of the exact worst-case `C_N(h, δ)` for every `N ≥ 2`, `0 < δ < 1` and `0 < h < 2/(1+δ)`, with functions needing two or three dimensions in the intermediate window. Keep the endpoint cases `h = 0` and `h = 2/(1+δ)` distinct and retain a one-step dimension-one question only if the maintainers still intend that narrower question; do not state the candidate's claims as established results of the record. Do not change the record's Theorem 2, proofs, examples or Lean declarations.

## Acceptance criteria

- [ ] `lean/README.md:90-93`, `GUIDE.pdf` p.5 §8 and the note PDF p.5 acknowledge the 20 December 2026 Zenodo candidate with DOI, date and scope (every horizon `N ≥ 2`, `0 < h < 2/(1+δ)`, two/three-dimensional worst functions in the window).
- [ ] The disclosure explicitly says the candidate is anonymous, unrefereed, AI-assisted, not formalised and makes no priority claim, and does not adopt its claims as the record's established result.
- [ ] The record's own Theorem 2, proofs, examples and Lean declarations are unchanged; endpoint cases and any narrower open questions remain accurately stated.

## Notes / uncertainty

Confidence is medium because the underlying source is anonymous and unrefereed, and the record's own theorem and Lean code are unaffected. This is a qualified disclosure recommendation, not a priority or correctness claim against the record. The Zenodo candidate postdates the target record but precedes the 25 December snapshot.
