---
id: ISSUE-001
title: "Publish the independent-audit evidence or qualify the audit claim in the guides"
severity: major
priority: P0
category: verification
labels: ["verification", "documentation", "transparency"]
confidence: high
submit_ready: true
affected: ["problems/*/GUIDE.pdf (195 of 202 contain 'independent audit'; 45 detailed SHA-256+propext footnote; 150 generic-only; 7 absent)", "problems/affine-recovery-gap/GUIDE.pdf (detailed footnote example)", "problems/tetrablock-parrott-four-by-four/GUIDE.pdf and problems/lieb-thirring-sum-three/GUIDE.pdf (generic-only examples)", "7 absent guides: borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, harmonic-valence-quadratic-pencils, pair-mortality-rational-parameters, ppt-squared-four-cptp-bridge", ".github/workflows/lean.yml and repository root (no published auditor, audit report, manifest, or axiom/SHA-256 output)"]
source_finding_ids: ["SE-02"]
source_candidate_ids: ["FRESH-OPS-GOV-06"]
---

## Summary

195 of 202 guide PDFs state that a proof was checked 'by the Lean proof assistant and by an independent audit', but no auditor, audit report, per-file SHA-256 manifest, or axiom-check output is published and the CI workflow implements no such audit. Forty-five guides carry a detailed footnote with SHA-256 and axiom restrictions; 150 mention an independent audit without that detail; 7 omit the phrase. The claim is unverifiable as published and inconsistent across guides.

## Impact

Readers, citers and reviewers treat the 'independent audit' statement as external validation of the formalization and extraction. Without a named process or published artifacts, the phrase cannot be checked and overstates the evidence available in the repository; the detail inconsistency makes some guides look more thoroughly audited than others.

## Evidence

- `red-team/live/guide_claims_canonical.json` — total 202; independent_audit_claim 195; detailed_footnote 45; generic_only 150; absent 7 with absent_ids [borcea-one-variance-degree-four, bordered-horn-copositive-six-parrilo, casas-alvero-support-f1, harmonic-interval-value-two-count, harmonic-valence-quadratic-pencils, pair-mortality-rational-parameters, ppt-squared-four-cptp-bridge].
- `problems/affine-recovery-gap/GUIDE.pdf p.1 (pdftotext -raw)` — Contains 'complete proof checked by the Lean proof assistant and by an independent audit' plus a footnote beginning 'Independent audit: for each package, the delivered Lean project was extracted from the archive and built with its pin...' with SHA-256/axiom details.
- `problems/tetrablock-parrott-four-by-four/GUIDE.pdf and problems/lieb-thirring-sum-three/GUIDE.pdf p.1 (pdftotext -raw)` — Both contain 'a complete proof checked by the Lean proof assistant and by an independent audit'; neither has SHA-256 detail (canonical scan classifies both generic-only).
- `git -C /Volumes/GitVault/Local/tmp/sota-live ls-tree -r --name-only HEAD outside problems/` — Only .github/workflows/lean.yml, .gitignore, README.md; no audit report, auditor, manifest or axiom output.
- `.github/workflows/lean.yml` — Workflow runs Lean build groups; no independent-audit, per-file SHA-256 manifest or axiom-output step (grep for audit/SHA-256/axiom finds only unrelated comments such as 'independent of the checkout path').

## Reproduction

Run `pdftotext -raw` over all 202 `problems/*/GUIDE.pdf` and count the phrase 'independent audit' and SHA-256/axiom detail (use raw/rendered reading so spacing glyphs do not hide matches). Inspect a generic guide (tetrablock-parrott-four-by-four) and a detailed guide (affine-recovery-gap); search the repository tree and `.github/workflows/lean.yml` for an audit manifest, auditor or axiom output.

## Expected vs actual

| | |
|---|---|
| **Expected** | Either publish the audit procedure and manifest (per-project commit, SHA-256, build/axiom output, auditor or process description) and link it from the guides, or qualify the wording so it does not imply an external independent audit (e.g. 'checked by the Lean kernel' or 'internally verified'). |
| **Actual** | 195/202 guides assert an independent audit without public artifacts; 45 have a detailed SHA-256/axiom footnote, 150 are generic-only, 7 lack the phrase; CI implements no independent audit. |

## Proposed fix

Decide what 'independent audit' denotes. If an audit exists, publish the procedure, auditor/process, per-project commit + SHA-256 manifest and axiom-check output, and link it from every guide footnote. If not, replace the phrase consistently (e.g. Lean-kernel verification) across all 202 guides or qualify it explicitly as internal automated checking; use one template and reconcile the 7 currently silent guides.

## Acceptance criteria

- [ ] Every guide that mentions an independent audit links to a public audit manifest or process description, or the wording is changed to remove the external-audit implication.
- [ ] Verification wording is consistent across all 202 guides, including the 7 currently silent guides.
- [ ] The workflow or a published script documents any hashes/axiom checks performed, or the guides make no such claim.

## Notes / uncertainty

Repo issue, reproducible from the target clone and served guides. Canonical counts 195/45/150/7 supersede stale candidate figures 194/149/8; the candidate also incorrectly listed lieb-thirring-sum-three among the absent guides (it contains the sentence under pdftotext -raw/rendered reading). Strict default pdftotext spacing can miss the phrase in golomb-ruler-distribution; use -raw/robust matching. Do not allege fabrication; the alternative is an unpublished internal audit. SE-02 is duplicated by OS-19.
