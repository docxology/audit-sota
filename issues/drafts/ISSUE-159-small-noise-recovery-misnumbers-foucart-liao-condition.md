---
id: ISSUE-159
title: "small-noise-recovery misnumbers Foucart and Liao's sufficient condition: both journal and preprint number it (38), not (36) in the journal"
severity: minor
priority: P3
category: citations
labels: ["citations", "literature"]
confidence: high
submit_ready: true
affected:
  - "problems/small-noise-recovery/README.md:25"
  - "problems/small-noise-recovery/lean/README.md:50"
  - "problems/small-noise-recovery/small-noise-recovery.pdf, Proposition 1 (p. 1)"
  - "problems/small-noise-recovery/GUIDE.pdf, §3 (p. 2)"
  - "https://doi.org/10.1016/j.jco.2024.101841"
  - "https://arxiv.org/abs/2401.11112v1"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/small-noise-recovery/README.md:25` says “The sufficient condition appears as (36) in the journal and (38) in the preprint.” The Lean README repeats that mapping in `problems/small-noise-recovery/lean/README.md:50`, and the record's note and guide repeat it. The live publisher-formatted Journal of Complexity article (83 (2024) 101841) and arXiv:2401.11112v1 use the same numbering: equation (38) is the sufficient condition `M_{i,k} ≤ M_{k,k}` following Theorem 10, while (36) is the constrained regularization map. The claimed journal/preprint renumbering does not exist; the formal-scope literature note points readers to the wrong equation in the journal.

The mathematical theorems, instance, Lean proofs, and exact values are unaffected; this is a citation/formal-scope correction.

## Impact

Readers checking the formal source correspondence are told that the journal uses equation (36) for the sufficient condition, but that display is a different constrained-regularization equation; the actual sufficient condition is (38) in both versions. The error propagates to the record's PDF and guide.

## Evidence

- `problems/small-noise-recovery/README.md:25` — “The sufficient condition appears as (36) in the journal and (38) in the preprint.”
- `problems/small-noise-recovery/lean/README.md:50` — “M₁₁ < M₂₁ is the failure of their condition (36) in the journal version, numbered (38) in the preprint (Proposition 1).”
- Journal of Complexity 83 (2024) 101841, §4.1: equation (36) is the constrained regularization map; equation (38) is `M_{i,k} ≤ M_{k,k}` for all `i = 1, …, m` with `k := argmax_j lb′_j`, followed by “the sufficient condition (38)”.
- arXiv:2401.11112v1, §4.1: the preprint also numbers the sufficient condition (38), with (36) as the constrained regularization map.
- Publisher-formatted PDF: `https://par.nsf.gov/servlets/purl/10525057` (Journal of Complexity 83 (2024) 101841, DOI `10.1016/j.jco.2024.101841`).

## Reproduction

```sh
curl -sSL https://par.nsf.gov/servlets/purl/10525057 -o foucart-journal.pdf
pdftotext -layout foucart-journal.pdf - | rg -n '\(36\)|\(38\)|sufficient condition'
# The sufficient condition line shows (38); (36) is the constrained regularization map.
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/small-noise-recovery/README.md | sed -n '25p'
nl -ba problems/small-noise-recovery/lean/README.md | sed -n '50p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The formal-scope note says the sufficient condition is (38) in both the journal and the preprint, and (36) is the constrained regularization map. |
| **Actual** | The README, Lean README, note, and guide claim the journal numbers the sufficient condition (36) and the preprint numbers it (38). |

## Proposed fix

Change `problems/small-noise-recovery/README.md:25` to state that the sufficient condition is (38) in both the journal and the preprint (and that (36) defines the constrained regularization map). Replace “condition (36) in the journal version, numbered (38) in the preprint” in `problems/small-noise-recovery/lean/README.md:50` with “condition (38).” Update Proposition 1 of `small-noise-recovery.pdf` and §3 of `GUIDE.pdf` to match. Do not change any theorem, proof, Lean declaration, or build instruction.

## Acceptance criteria

- [ ] README.md and lean/README.md give the correct numbering: (38) in both journal and preprint.
- [ ] The research note and GUIDE.pdf no longer claim a (36)/(38) journal/preprint renumbering.
- [ ] Existing PDFs are regenerated with the corrected wording where applicable.
- [ ] No mathematical statement or Lean source changes.

## Notes / uncertainty

The journal article was verified against the publisher-formatted NSF PAR PDF and the arXiv v1; the two versions have the same numbering for this condition. The issue is a citation-numbering defect, not a mathematical error. The record's record files also contain the same wrong wording in PDF form, which requires regeneration if the maintainers regenerate notes/guides.
