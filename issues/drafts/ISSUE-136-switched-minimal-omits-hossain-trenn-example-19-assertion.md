---
id: ISSUE-136
title: "switched-minimal records omit that Hossain-Trenn Example 19 asserts minimality for tau_1 != k*pi/2"
severity: minor
priority: P3
category: attribution
labels: ["attribution", "literature", "statement-fidelity"]
confidence: high
submit_ready: true
affected:
  - "problems/switched-minimal-realization/README.md:36"
  - "problems/switched-minimal-generic/README.md:17,26"
  - "https://stephantrenn.net/wp-content/uploads/2024/02/HossTren23a.pdf"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

The two records about Hossain and Trenn's switching-time reduction show that Example 19's fixed reduction keeps dimension 3 in mode 1 while the true minimal dimensions are generically `(1,2,1)` (and `(1,1,1)` on a null set). They do not explicitly note that Hossain and Trenn's paper asserts the opposite in Example 19.

The source paper (Hossain and Trenn, *Reduced realization for switched linear systems with known mode sequence*, Automatica 154 (2023) 111065, Example 19, pp. 6-7 of the author PDF) says after constructing the reduced system of dimensions 1, 3, 2: “Nevertheless, one should note that for τ1 ≠ kπ/2, our method actually produces a minimal realization.” The present records' Theorem 2 / generic theorem show `\overline d_1=3` while generic minimal dimension is 2, so the cited source's sentence is false for Example 19. Readers comparing the record to the source currently encounter this contradiction without the records acknowledging it.

## Impact

This is a literature-disclosure and attribution defect, not a defect in the records' theorems. It makes the records' relationship to the cited source unclear: a reader may think the paper already agrees with the Example 19 computation, or may miss that the records directly contradict a stated claim of the source.

## Evidence

- `problems/switched-minimal-realization/README.md:36` — “In their Example 19, with two switches, $`(d_0,d_1,d_2)=(1,2,1)`$ if $`\cos\tau_1\ne0`$ and $`(1,1,1)`$ if $`\cos\tau_1=0`$, while the reduction keeps $`\overline d_1=3`$; so for a fixed signal it is not minimal for any signal of that example.”
- `problems/switched-minimal-generic/README.md:17` — “For Example 19 of Hossain and Trenn the second case holds, and some signals have minimal dimensions below the generic $`(g_0,g_1,g_2)=(1,2,1)`$.”
- `problems/switched-minimal-generic/README.md:26` — “In Example 19, $`d_1=2`$ when $`\cos(s_2-s_1)\ne0`$ ... while the reduction keeps $`\overline d_1=3`$ ...”
- Hossain–Trenn paper, Example 19: “Indeed, the sequences produce a switched system with modes in dimensions 1, 3 and 2, respectively, instead of a one dimensional minimal system. Nevertheless, one should note that for τ1 ≠ kπ/2, our method actually produces a minimal realization.” (`https://stephantrenn.net/wp-content/uploads/2024/02/HossTren23a.pdf`; DOI `https://doi.org/10.1016/j.automatica.2023.111065`.)
- The records' own Lean declarations (`SwitchedMinimal.example19_not_minimal`, `SwitchedGeneric.example19_second_case`) formalize the opposite dimension calculation.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/switched-minimal-realization/README.md | sed -n '30,50p'
nl -ba problems/switched-minimal-generic/README.md | sed -n '13,32p'

# Source paper Example 19:
# https://stephantrenn.net/wp-content/uploads/2024/02/HossTren23a.pdf
# DOI https://doi.org/10.1016/j.automatica.2023.111065
```

## Expected vs actual

| | |
|---|---|
| **Expected** | Both records explicitly note that Hossain and Trenn asserted their Example 19 reduction is minimal for `τ1 ≠ kπ/2`, whereas the records' Example 19 calculation shows the reduction is not minimal for any switching time. |
| **Actual** | Both READMEs state the contrary dimension calculation but do not quote or acknowledge the source's explicit minimality assertion in Example 19. |

## Proposed fix

Add one sentence to `problems/switched-minimal-realization/README.md` near line 36 and to `problems/switched-minimal-generic/README.md` near lines 17/26 stating: “Hossain and Trenn's Example 19 remarks that for τ1 ≠ kπ/2 their method produces a minimal realization; the calculation above (and the Lean declarations) shows the reduction keeps `\overline d_1=3` while the minimal dimension is 2 generically and 1 on the null set, so that remark is not correct for Example 19.” Keep the remainder of the papers' belief in the generic case separate. Do not change the theorem or Lean code.

## Acceptance criteria

- [ ] Both READMEs acknowledge the exact Example 19 assertion in Hossain–Trenn and contrast it with the records' computation.
- [ ] The distinction between the source's generic belief and its false Example 19 assertion is clear.
- [ ] No Lean source, theorem, or proof is changed.

## Notes / uncertainty

The source PDF is the author-hosted version of Automatica 154 (2023) 111065; the quoted sentence appears in Example 19. The records' theorem is not in question; this is a literature-correction disclosure.
