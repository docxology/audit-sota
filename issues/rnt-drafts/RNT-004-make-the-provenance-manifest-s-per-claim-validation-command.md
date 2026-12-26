---
id: RNT-004
title: "Make the provenance manifest's per-claim validation command build the cited RNTTest axiom and public-surface checks"
severity: medium
priority: P2
category: verification
labels: ["verification", "documentation", "provenance", "lean"]
confidence: high
submit_ready: true
affected: ["artifacts/provenance-manifest-v2.json:24,81,178,257", "artifacts/provenance-manifest-v2.json:13,17,49,53,126,130,210,214", "lakefile.lean:30-35,45-50", "Main.lean:1-5", "RNTTest.lean:1-3", "RNTTest/PublicSurface.lean", "RNTTest/V2/Axioms.lean", "scripts/reproduce.py:34-42"]
source_finding_ids: []
source_candidate_ids: ["W2-RNT-01"]
---

## Summary

Four claims in artifacts/provenance-manifest-v2.json list `lake build check_all` as validation_command and cite RNTTest/PublicSurface.lean and RNTTest/V2/Axioms.lean as evidence. In lakefile.lean, check_all is a lean_exe rooted at Main; Main.lean imports only RNT, while the 300 axiom guards and 296 public-surface #checks live in the separate RNTTest library imported only by RNTTest.lean. Running the documented per-claim command therefore does not type-check the cited guards or public-surface checks; only the full reproduce gate (lake check-test / lake test) does.

## Impact

A verifier following a manifest claim's validation_command can get a green run without compiling the cited axiom/public-surface evidence files, weakening per-claim reproducibility even though the full release gate covers them.

## Evidence

- `artifacts/provenance-manifest-v2.json:24,81,178,257` — "validation_command": "lake build check_all" for canonical-rnt-facade, permutation-occupation-algebra, equivariant-star-compliance, and star-radial-center-compliance; their evidence lists include RNTTest/PublicSurface.lean and RNTTest/V2/Axioms.lean at lines 13/17, 49/53, 126/130, 210/214.
- `lakefile.lean:30-35` — lean_lib RNTTest where roots := #[`RNTTest] is a separate library from default RNT target.
- `lakefile.lean:45-50` — lean_exe check_all where root := `Main.
- `Main.lean:1-5` — import RNT plus a smoke `def main : IO Unit := IO.println ...`; no RNTTest import.
- `RNTTest.lean:1-3` — import RNT; import RNTTest.PublicSurface; import RNTTest.V2.Axioms; the guards/checks build through the RNTTest library.
- `grep counts` — 300 #guard_msgs in #print axioms lines in RNTTest/V2/Axioms.lean; 296 #check lines in RNTTest/PublicSurface.lean.
- `scripts/reproduce.py:34-42` — GATES include lake check-test (line 35), lake check-lint (36), lake build (37), lake build check_all (39), lake test (41), lake lint (42).

## Reproduction

git clone https://github.com/continuable-intelligence/RNT-LIGHT.git
cd RNT-LIGHT
grep -n 'validation_command' artifacts/provenance-manifest-v2.json
nl -ba lakefile.lean | sed -n '29,50p'
cat Main.lean
head -5 RNTTest.lean
grep -n 'lake check-test\|lake test\|lake build check_all' scripts/reproduce.py

## Expected vs actual

| | |
|---|---|
| **Expected** | Each per-claim validation_command compiles the evidence files cited by that claim, e.g. includes `lake check-test`/`lake test` (or check_all imports RNTTest). |
| **Actual** | `lake build check_all` compiles Main and RNT only; RNTTest/PublicSurface.lean and RNTTest/V2/Axioms.lean are not in its build graph. |

## Proposed fix

Change the four validation_command entries to `lake check-test && lake test` (or the full reproduce gate), or make check_all import/depend on RNTTest so `lake build check_all` type-checks the guards and public surface; update docs/TECHNICAL_VALIDATION.md if wording changes.

## Acceptance criteria

- [ ] The four Machine-checked claims name a command that compiles RNTTest/PublicSurface.lean and RNTTest/V2/Axioms.lean.
- [ ] Breaking an axiom guard or public-surface #check makes the documented command fail.
- [ ] The full `scripts/reproduce.py --require-clean` gate continues to pass.
