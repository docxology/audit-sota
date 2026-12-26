---
id: ISSUE-131
title: "common-compact-support headline Lean link points to the preselected-family theorem and omits the every-representing-measure theorem"
severity: minor
priority: P3
category: statement-fidelity
labels: ["statement-fidelity", "lean", "documentation"]
confidence: high
submit_ready: true
affected:
  - "problems/common-compact-support/README.md:21"
  - "problems/common-compact-support/lean/README.md:28"
  - "problems/common-compact-support/lean/CommonMomentSupport.lean:172-177,278-283"
  - "https://doi.org/10.1007/s11785-024-01649-4"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/common-compact-support/README.md:21` links the label "Uniform scalar support theorem in Lean" to `lean/CommonMomentSupport.lean#L278`. The declaration at `CommonMomentSupport.lean:278-283` is `common_support_of_nonmeagre_complex`: its conclusion is `∃ R : ℝ, 0 < R ∧ ∀ x, (μ x).support ⊆ Icc (-R) R` for the preselected family `μ` supplied in the theorem's arguments, under the compact-support hypothesis `hcompact`. It does not conclude anything about arbitrary representing measures of each vector. The every-representing-measure theorem is `all_representing_measures_supported` at `CommonMomentSupport.lean:172-177`, whose conclusion quantifies over every finite representing measure `ν` of every vector: `∀ (x : H) (ν : Measure ℝ) [IsFiniteMeasure ν], RepresentsScalarMoments T x ν → ν.support ⊆ Icc (-R) R`. The root README does not link to `#L172`, and `problems/common-compact-support/lean/README.md:28` names `all_representing_measures_supported` in its table without a link. The README's mathematical claims at lines 3 and 15 are supported by the `#L172` theorem; the defect is the headline link target and the missing link in the Lean notes.

## Impact

A reader or verifier following "Uniform scalar support theorem in Lean" arrives at a statement that only bounds the support of the preselected family `μ` for which compact support is assumed, not at "a single `R > 0` bounds the support of **every** representing measure of **every** vector" as stated in `README.md:3`. This can make the Lean project appear to lack the every-measure theorem, or make a reader think `common_support_of_nonmeagre_complex` proves more than it does. The mathematical results and Lean code are unaffected; this is a minor documentation/link-fidelity defect.

## Evidence

- `problems/common-compact-support/README.md:21` — "[Guide](GUIDE.pdf) · [Research note](common-compact-support.pdf) · [Lean project](lean/) · [Formalization notes](lean/README.md) · [Uniform scalar support theorem in Lean](lean/CommonMomentSupport.lean#L278)"
- `problems/common-compact-support/README.md:3` — "If a nonmeagre subset of vectors admits compactly supported representing measures, then a single $`R\gt 0`$ bounds the support of **every** representing measure of **every** vector by $`[-R,R]`$. Lean proves the uniform support bound by first obtaining a uniform exponential bound on the even moments."
- `problems/common-compact-support/README.md:15` — "The Lean project verifies the even-moment bound, the tail estimate and both quantifiers over vectors and their representing measures. The scalar theorem applies on arbitrary complex Hilbert spaces."
- `problems/common-compact-support/lean/CommonMomentSupport.lean:278-283` — `theorem common_support_of_nonmeagre_complex ... (μ : H → Measure ℝ) ... (S : Set H) (hS : ¬ IsMeagre S) (hcompact : ∀ x ∈ S, IsCompact (μ x).support) : ∃ R : ℝ, 0 < R ∧ ∀ x, (μ x).support ⊆ Icc (-R) R`. Only the preselected family `μ` appears in the conclusion; `hcompact` is assumed for that family.
- `problems/common-compact-support/lean/CommonMomentSupport.lean:172-177` — `theorem all_representing_measures_supported ... (μ : H → Measure ℝ) ... (S : Set H) (hS : ¬ IsMeagre S) (hcompact : ∀ x ∈ S, IsCompact (μ x).support) : ∃ R : ℝ, 0 < R ∧ ∀ (x : H) (ν : Measure ℝ) [IsFiniteMeasure ν], RepresentsScalarMoments T x ν → ν.support ⊆ Icc (-R) R`. The conclusion covers every finite scalar representing measure `ν` of every vector `x`.
- `problems/common-compact-support/lean/README.md:24,27,28` — the table distinguishes `common_support_of_nonmeagre` ("Theorem 1, in the real part of the diagonal pairing. The same family of measures has common support."), `common_support_of_nonmeagre_complex` ("The nonmeagre-set theorem directly with complex diagonal moments and self-adjointness."), and `all_representing_measures_supported` ("The same radius covers every finite scalar representing measure of every vector."). Line 28 has no link, and the root README does not link to line 172.
- `https://doi.org/10.1007/s11785-024-01649-4` — Curto, Ech-charyfy, El Azhar and Zerouali, *The local operator moment problem on R* (2025), cited at `problems/common-compact-support/README.md:5,17`; Remark 3.4(3), Theorem 3.3 and the proof of Corollary 2 are the source results discussed in the README.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2

# The README headline link
nl -ba problems/common-compact-support/README.md | sed -n '3p;15p;21p'

# The two Lean declarations and their line numbers
nl -ba problems/common-compact-support/lean/CommonMomentSupport.lean | sed -n '172,177p;278,283p'

# The lean README table rows, including the unlinked every-measure row
nl -ba problems/common-compact-support/lean/README.md | sed -n '20,28p'

# Confirm the #L278 target vs the every-measure declaration name
grep -n 'CommonMomentSupport.lean#L278\|all_representing_measures_supported' \
  problems/common-compact-support/README.md problems/common-compact-support/lean/README.md || true
```

The line dumps show that `#L278` is `common_support_of_nonmeagre_complex` with conclusion only about `(μ x).support`, while `#L172` is `all_representing_measures_supported` with the `∀ x, ∀ ν` conclusion; the grep confirms the root README has no `#L172` link and the Lean README row has no link.

## Expected vs actual

| | |
|---|---|
| **Expected** | The "Uniform scalar support theorem in Lean" link at `problems/common-compact-support/README.md:21` resolves to `all_representing_measures_supported` at `CommonMomentSupport.lean:172` (or the README links both declarations with labels that distinguish the preselected-family theorem at L278 from the every-measure theorem at L172). `problems/common-compact-support/lean/README.md:28` links `all_representing_measures_supported` to `CommonMomentSupport.lean#L172`. The README's "every representing measure of every vector" claim at line 3 and formal-scope sentence at line 15 match the linked declaration. |
| **Actual** | `README.md:21` links "Uniform scalar support theorem in Lean" to `lean/CommonMomentSupport.lean#L278` (`common_support_of_nonmeagre_complex`), which bounds only the preselected family `μ`; the every-representing-measure theorem `all_representing_measures_supported` at L172-177 is unlinked in the root README and is named without a link at `lean/README.md:28`. |

## Proposed fix

1. In `problems/common-compact-support/README.md:21`, retarget the "Uniform scalar support theorem in Lean" link to `lean/CommonMomentSupport.lean#L172` (`all_representing_measures_supported`), which proves the every-representing-measure conclusion described at `README.md:3`. If the maintainers also want the preselected-family statement linked, add a separate clearly labeled link to `lean/CommonMomentSupport.lean#L278` (for example "Preselected-family support theorem in Lean") rather than using L278 for the headline claim.
2. In `problems/common-compact-support/lean/README.md:28`, link `all_representing_measures_supported` to `CommonMomentSupport.lean#L172` (relative to the `lean/` directory) so the table row "The same radius covers every finite scalar representing measure of every vector" points to the declaration. Optionally add a cross-reference from the `common_support_of_nonmeagre_complex` row at line 27 or the `common_support_of_nonmeagre` row at line 24 clarifying that those state the preselected-family form.
3. Do not change any Lean declaration, theorem statement, proof, README mathematical claim, or source citation; the code and the statements at `README.md:3,15` are correct for `all_representing_measures_supported`.

## Acceptance criteria

- [ ] `problems/common-compact-support/README.md:21` links the "Uniform scalar support theorem in Lean" headline to `lean/CommonMomentSupport.lean#L172` (`all_representing_measures_supported`) or otherwise clearly distinguishes the L172 every-measure theorem from the L278 preselected-family theorem.
- [ ] `problems/common-compact-support/lean/README.md:28` links `all_representing_measures_supported` to `CommonMomentSupport.lean#L172`.
- [ ] The README's "every representing measure of every vector" claim at line 3 and "both quantifiers over vectors and their representing measures" at line 15 are unchanged and match the linked theorem.
- [ ] No Lean code, theorem statement, proof, constants or citations are changed.

## Notes / uncertainty

Line numbers are taken from the current repository head; use the declaration names as anchors when applying the fix because the Lean file may shift. The mathematical content is not in question: `all_representing_measures_supported` at L172-177 is already present and states the every-measure conclusion, and `common_support_of_nonmeagre_complex` at L278-283 is the preselected-family complex-moment form. This is a minor documentation/link-fidelity issue.
