---
id: ISSUE-115
title: "dual-mean-value-two-critical omits Zhang's 19 December 2026 Hexagon claim of the full dual Smale conjecture and strict inequality"
severity: medium
priority: P2
category: attribution
labels: ["attribution", "literature"]
confidence: high
submit_ready: true
affected: ["problems/dual-mean-value-two-critical/README.md:3,15,19", "problems/dual-mean-value-two-critical/lean/README.md:108,143-145", "https://hexagonmath.org/2612.03671v1", "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"]
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The record gives an independent, kernel-checked proof of the non-strict dual Smale mean value inequality for polynomials with exactly two distinct critical points. Its status prose at `problems/dual-mean-value-two-critical/README.md:3`, `:15` and `:19`, and the formalization notes at `problems/dual-mean-value-two-critical/lean/README.md:108,143-145`, present the general dual Smale mean value conjecture and the strict inequality on the two-critical-points class as open or as "the next questions". Only the anonymous Visio–Vanitas preprint of 8 December 2026 (strict form on the same class, with a Lean project) and earlier partial cases are cited.

That framing is stale as of 19 December 2026. Teng Zhang's preprint *Remarks on Smale's mean value conjecture and a proof of its dual* (Hexagon `hexagon:2612.03671v1`, <https://hexagonmath.org/2612.03671v1>, version 1 dated 19 December 2026; published timestamp `2026-12-19T18:00:21.977Z`; 332 pages) claims a proof of the full dual Smale mean value conjecture and a characterization of all equality cases. Its abstract says: "We revisit Smale's mean value conjecture, show that the constant 4 in his mean value theorem is sharp even for polynomials with real coefficients, and pose several related open problems. We then prove the dual Smale mean value conjecture and characterize all cases of equality." The paper's equality discussion claims the maximum is strictly greater than $1/n$ whenever $p'$ has at least two distinct zeros, which would cover the strict inequality on the record's class. Zhang's preprint is unrefereed, and its proof was not independently verified; the Hexagon page describes the text origin as a mix of human-written and AI-generated material, with all parts checked and understood by a human. The record's own non-strict Lean theorem and its independent proof remain valid.

## Impact

Readers of `README.md:3,15,19` and `lean/README.md:108,143-145` will believe the full dual Smale mean value conjecture and the strict inequality on the two-critical-points class are still open beyond the anonymous 8 December 2026 preprint, and will miss Zhang's claimed full proof and equality classification. The defect is attribution and current-status framing, not correctness: this record's theorem, kernel proof, and independent non-strict result are unaffected.

## Evidence

- `problems/dual-mean-value-two-critical/README.md:3` — "Polynomials with three or more distinct critical points, and so the conjecture on all of $`\mathfrak P_n`$, are further questions."
- `problems/dual-mean-value-two-critical/README.md:15` — "The inequality proved is non-strict. The strict inequality $`|f(\zeta)/\zeta|\gt 1/n`$ on the same class is the claim of the preprint, and here it is a further question."
- `problems/dual-mean-value-two-critical/README.md:19` — quotes Kayumov and Khammatova: "While the general case remains open, the exact inequality is known in several special cases", then lists Tischler, Hinkkanen–Kayumov–Khammatova, one-ray cases, Goel's claimed large-degree result, and Besevic's degree-11 claim. Zhang is not mentioned.
- `problems/dual-mean-value-two-critical/lean/README.md:108` — "The status remark of Section 1: arXiv:2611.41097v1, pp. 2-3 (the general case open; ...".
- `problems/dual-mean-value-two-critical/lean/README.md:143-145` — "Polynomials with three or more distinct critical points, the full conjecture and the strict inequality on the class of `Statement` are the next questions, (Q1)-(Q3) of the note. The strict inequality on the class (Q3) and some three-cluster configurations (Q1) are claimed in the anonymous preprint of 8 December 2026."
- `https://hexagonmath.org/2612.03671v1` — Hexagon preprint `hexagon:2612.03671v1`, *Remarks on Smale's mean value conjecture and a proof of its dual*, Teng Zhang, version 1 dated `2026-12-19`, published `2026-12-19T18:00:21.977Z`, 332 pages; contributor credit Teng Zhang; text origin described as a mix of human-written and AI-generated, all parts checked and understood by a human.
- Verified abstract: "We revisit Smale's mean value conjecture, show that the constant 4 in his mean value theorem is sharp even for polynomials with real coefficients, and pose several related open problems. We then prove the dual Smale mean value conjecture and characterize all cases of equality."
- The preprint's equality discussion claims the maximum is strictly greater than $1/n$ whenever $p'$ has at least two distinct zeros, covering the strict inequality for the class with exactly two distinct critical points. This is an unrefereed claim; the proof was not independently verified.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git record
cd record
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

nl -ba problems/dual-mean-value-two-critical/README.md | sed -n '3p;15p;19p'
nl -ba problems/dual-mean-value-two-critical/lean/README.md | sed -n '108p;143,145p'

curl -sL https://hexagonmath.org/2612.03671v1 | grep -inE '2612\.03671|Teng Zhang|2026-12-19|We then prove the dual|equality|human|AI-generated' | head -30
```

## Expected vs actual

| | |
|---|---|
| **Expected** | `problems/dual-mean-value-two-critical/README.md:3,15,19` and `problems/dual-mean-value-two-critical/lean/README.md:108,143-145` should disclose that Zhang's 19 December 2026 Hexagon preprint claims the full dual Smale mean value conjecture and all equality cases, and claims the strict inequality on the two-critical-points class as a consequence. The disclosure should identify the preprint, date and Hexagon URL, characterize it as unrefereed, and state that its proof was not independently verified. The record's own non-strict theorem and independent proof should be presented as earlier and unaffected. |
| **Actual** | `README.md:3,15,19` and `lean/README.md:108,143-145` call the general case and strict inequality further/next questions and cite only the anonymous 8 December 2026 preprint and earlier partial results; Zhang's 19 December 2026 preprint is absent. |

## Proposed fix

Update only status and literature prose in `problems/dual-mean-value-two-critical/README.md` and `problems/dual-mean-value-two-critical/lean/README.md`; preserve the theorem, its non-strict Lean statement, all Lean declarations, and the independent proof.

1. **`README.md:3`** — Keep the description of the non-strict theorem and its class. Replace the unqualified closing sentence "Polynomials with three or more distinct critical points, and so the conjecture on all of $\mathfrak P_n$, are further questions" with a dated status: these were further questions at the time of this note, and Zhang's unrefereed Hexagon preprint of 19 December 2026 claims the full dual Smale mean value conjecture and a characterization of all equality cases; its proof has not been independently verified here.
2. **`README.md:15`** — Keep "The inequality proved is non-strict." Replace "and here it is a further question" with a statement that the strict inequality on this class is contained in Zhang's claimed theorem (strictly greater than $1/n$ whenever $p'$ has at least two distinct zeros), that the claim is unrefereed and not independently verified, and that this note's Lean proof remains the non-strict form.
3. **`README.md:19`** — Retain the Kayumov–Khammatova quotation verbatim but mark it as the status reported in that paper, predating Zhang's 19 December 2026 preprint. Add a dated citation to Zhang with title, Hexagon identifier and URL, and the qualification above. Keep the existing Tischler, Hinkkanen–Kayumov–Khammatova, Goel and Besevic entries.
4. **`lean/README.md:108,143-145`** — Add a dated bullet under "Cited from the literature" for Zhang's Hexagon preprint, including the abstract's claim, the equality/strict-inequality claim, the unrefereed status, and the fact that the proof was not independently verified. Reframe the `:108` status bullet as "as reported in arXiv:2611.41097v1" and the "Scope" section at `:143-145` as the state of the question at the time of the note, adding that Zhang's 19 December 2026 preprint claims the full conjecture and strict inequality; retain the anonymous 8 December 2026 preprint for the strict form on the class and the three-cluster claims.
5. Do not claim that Zhang's preprint is peer-reviewed or that its 332-page proof has been checked; do not alter the anonymous Visio–Vanitas discussion, the theorem, `Statement`, or any Lean file.

## Acceptance criteria

- [ ] `problems/dual-mean-value-two-critical/README.md:3,15,19` and `problems/dual-mean-value-two-critical/lean/README.md:108,143-145` cite Teng Zhang, *Remarks on Smale's mean value conjecture and a proof of its dual*, Hexagon `hexagon:2612.03671v1`, 19 December 2026, with its URL.
- [ ] The text states that the preprint claims the full dual Smale mean value conjecture and a characterization of all equality cases, and that its equality claim includes strictly greater than $1/n$ whenever $p'$ has at least two distinct zeros, hence the strict inequality on the record's class.
- [ ] Every mention qualifies the source as an unrefereed preprint and explicitly states that its proof was not independently verified; no wording presents it as peer-reviewed or independently checked.
- [ ] The phrases calling the general case open and calling the full conjecture and strict inequality "the next questions" are reframed as the state at the time of the note or as reported in the cited literature, not as current fact.
- [ ] The record's non-strict theorem, its kernel-checked statement, its independent proof, all Lean declarations and the anonymous 8 December 2026 preprint discussion are preserved; no Lean file is changed.

## Notes / uncertainty

The source existence, title, author, Hexagon identifier, 19 December 2026 version date, publication timestamp, page count, abstract wording, contributor credit and text-origin/human-check metadata were verified from the Hexagon page. The proof and the claimed equality/strict-inequality consequence were not independently verified; the issue asks only for a dated, qualified citation, not for endorsement of Zhang's claim.
