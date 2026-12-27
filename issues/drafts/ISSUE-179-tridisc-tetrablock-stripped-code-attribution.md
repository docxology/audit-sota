---
id: ISSUE-179
title: "tridisc-tetrablock-least-size-three copies and adapts companion Lean modules while stripping copy headers and stating no code is copied"
severity: minor
priority: P3
category: duplication
labels: ["documentation", "provenance", "duplication", "lean"]
confidence: high
submit_ready: true
affected:
  - "problems/tridisc-tetrablock-least-size-three/README.md:10,77"
  - "problems/tridisc-tetrablock-least-size-three/lean/README.md:137-139"
  - "problems/tridisc-tetrablock-least-size-three/lean/TridiscTetrablockParrott/Tridisc/*.lean"
  - "problems/tridisc-tetrablock-least-size-three/lean/TridiscTetrablockParrott/Tetra/*.lean"
  - "problems/tetrablock-parrott-four-by-four/lean/TetrablockParrott/YesSpectrum.lean:4"
  - "problems/tetrablock-parrott-four-by-four/lean/TetrablockParrott/YesCalculus.lean:4"
  - "problems/tetrablock-parrott-four-by-four/lean/README.md:66-68"
  - "README.md:26-27"
  - "commit d4a06d49ec8641a3e308f8447216cdc5d2685bb2"
source_finding_ids: []
source_candidate_ids: []
---

## Summary

`problems/tridisc-tetrablock-least-size-three/README.md:77` says “No third-party code is copied or adapted”, and its Lean README repeats “No third-party code is copied or adapted” (`lean/README.md:137`). The project instead contains substantial same-collection copies/adaptations from `tetrablock-parrott-four-by-four` and `pentablock-rational-dilation`: the `Tridisc` and `Tetra` modules share normalized source with `TetrablockParrott` (9 verbatim modules and 5 adapted modules by direct line comparison), and some target file headers have dropped the source attribution that remains in the companion files. For example, `problems/tetrablock-parrott-four-by-four/lean/TetrablockParrott/YesSpectrum.lean:4` says “# Joint spectra of commuting normal operators (copied from `pentablock-rational-dilation`)”, while the corresponding target file (`TridiscTetrablockParrott/Tridisc/YesSpectrum.lean:4`) says only “# Joint spectra of commuting normal operators”; the same pattern appears for `YesCalculus.lean:4`, and the target's `Tetra/YesClosure.lean:19` repeats the companion's `le_of_mem_tetrablock`.

## Impact

The record presents the copied/adapted Lean development as if no companion code were reused, and removes attribution headers that identify the source. This obscures provenance and makes the shared proof base look original to this record. The mathematical statements and proofs remain valid; the defect is disclosure/attribution, and affects the root catalogue summary as well as both README surfaces.

## Evidence

- `problems/tridisc-tetrablock-least-size-three/README.md:77`: “No third-party code is copied or adapted; the Lean project depends on Lean 4 and Mathlib (Apache License 2.0) only, and the one-variable Schwarz lemma is that of Mathlib.”
- `problems/tridisc-tetrablock-least-size-three/lean/README.md:137-139`: “No third-party code is copied or adapted. The project depends on Lean 4 and Mathlib ...”
- `problems/tetrablock-parrott-four-by-four/lean/TetrablockParrott/YesSpectrum.lean:4`: “# Joint spectra of commuting normal operators (copied from `pentablock-rational-dilation`)” versus the corresponding target header without the parenthetical.
- `problems/tetrablock-parrott-four-by-four/lean/TetrablockParrott/YesCalculus.lean:4` versus `problems/tridisc-tetrablock-least-size-three/lean/TridiscTetrablockParrott/Tridisc/YesCalculus.lean:4` shows the same stripped attribution.
- `problems/tetrablock-parrott-four-by-four/lean/README.md:66-68` explicitly documents the companion copies/adaptations; `problems/tridisc-tetrablock-least-size-three/lean/README.md` does not.
- Direct normalized line-set comparison finds the target's `Tridisc/{YesNormal,YesSpectrum,YesBlock,YesCalculus}` and `Tetra/{YesNormal,YesSpectrum,YesBlock,YesCalculus,YesClosure}` modules sharing the companion modules, with `Tetra/YesSpectral`, `Tetra/YesMain`, `Statement` and `Sanity` adapted.

## Reproduction

```sh
git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
nl -ba problems/tridisc-tetrablock-least-size-three/README.md | sed -n '70,80p'
nl -ba problems/tridisc-tetrablock-least-size-three/lean/README.md | sed -n '132,142p'
nl -ba problems/tetrablock-parrott-four-by-four/lean/TetrablockParrott/YesSpectrum.lean | sed -n '1,8p'
nl -ba problems/tridisc-tetrablock-least-size-three/lean/TridiscTetrablockParrott/Tridisc/YesSpectrum.lean | sed -n '1,8p'
nl -ba problems/tetrablock-parrott-four-by-four/lean/README.md | sed -n '60,72p'
```

## Expected vs actual

| | |
|---|---|
| **Expected** | The record README, Lean README, root catalogue summary and Lean headers disclose the copied/adapted companion modules, link `tetrablock-parrott-four-by-four` and `pentablock-rational-dilation`, and do not claim that no companion code was copied or adapted. The source attribution headers are restored. |
| **Actual** | Both README surfaces state that no code is copied or adapted, the target Lean headers strip the companion attribution, and the root catalogue does not disclose the copied/adapted modules. |

## Proposed fix

Add a code-reuse/companion section to `problems/tridisc-tetrablock-least-size-three/README.md`, `lean/README.md`, and the root catalogue summary, listing the modules copied or adapted from `tetrablock-parrott-four-by-four` and `pentablock-rational-dilation` and linking both records. Restore the source attribution in the affected Lean headers and qualify the “No third-party code is copied or adapted” wording to distinguish external third-party code from same-collection companion reuse. Keep all theorem statements and Lean proofs unchanged.

## Acceptance criteria

- [ ] Both READMEs and the catalogue summary disclose the companion Lean copies/adaptations and link the two companion records.
- [ ] The target Lean headers restore the source attribution where it was dropped.
- [ ] The “no code is copied or adapted” wording is qualified or corrected.
- [ ] No theorem statement, proof, or Lean source logic is changed.
