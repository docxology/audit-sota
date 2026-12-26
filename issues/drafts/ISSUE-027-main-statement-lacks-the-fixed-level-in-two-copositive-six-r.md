---
id: ISSUE-027
title: "Main `Statement` lacks the fixed level in two copositive-six README theorems"
severity: medium
priority: P2
category: statement-fidelity
labels: ["statement-fidelity", "lean", "documentation"]
confidence: high
submit_ready: true
affected: ["circulant-copositive-six-parrilo", "bordered-horn-copositive-six-parrilo", "problems/circulant-copositive-six-parrilo/README.md:16,61,65", "problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Statement.lean:44-46", "problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Main.lean:243-249", "problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Extras.lean:56-64", "problems/bordered-horn-copositive-six-parrilo/README.md:33,81-82", "problems/bordered-horn-copositive-six-parrilo/lean/BorderedHornSix/Statement.lean:69-72", "problems/bordered-horn-copositive-six-parrilo/lean/BorderedHornSix/Main.lean:16-18,32-33"]
source_finding_ids: ["SF-01"]
source_candidate_ids: ["FRESH-MATH-03"]
---

## Summary

Both READMEs display a theorem at an exact cone level (K_6^(2) for circulant, K_6^(1) for bordered Horn), but the linked main `Statement` only asserts existence of some level r. Separate declarations prove the exact level (`Extras.circulant_mem_parrilo_two`; `main_explicit`), and the `main` proofs even supply the concrete level, but the main theorem types do not.

## Impact

Readers and verifiers following the advertised theorem to its main Lean declaration see a strictly weaker existential statement than the displayed fixed-level theorem. The stronger facts exist in auxiliary declarations and proof bodies, so formal-statement fidelity depends on reading beyond the main map.

## Evidence

- `problems/circulant-copositive-six-parrilo/README.md:16,61,65` — Theorem states M in K_6^(2); line 61 formally says Lean proves the some-r form; line 65 links Extras.circulant_mem_parrilo_two as 'The level is 2 for every such matrix'.
- `problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Statement.lean:44-46` — def Statement : Prop := forall M, ... -> exists r : Nat, M in parrilo 6 r.
- `problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Main.lean:243-249` — theorem main : Statement returns ⟨2, circ6_mem_parrilo_two ...⟩ in the proof; the statement type drops the 2.
- `problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Extras.lean:56-64` — theorem circulant_mem_parrilo_two ... : M in parrilo 6 2 is the separate stronger theorem linked at README:65.
- `problems/bordered-horn-copositive-six-parrilo/README.md:33,81-82` — Theorem states M_b in K_6^(1); formal-verification table links both main_explicit ('Level one suffices') and main ('Existence of a level').
- `problems/bordered-horn-copositive-six-parrilo/lean/BorderedHornSix/Statement.lean:69-72` — def Statement : Prop := forall b, borderedHorn b in copositive 6 -> exists r : Nat, borderedHorn b in parrilo 6 r.
- `problems/bordered-horn-copositive-six-parrilo/lean/BorderedHornSix/Main.lean:16-18,32-33` — main_explicit proves borderedHorn b in parrilo 6 1, while theorem main : Statement := fun b h => ⟨1, main_explicit b h⟩ has only the existential type.

## Reproduction

```sh
git clone --quiet https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results
git checkout --quiet d4a06d49ec8641a3e308f8447216cdc5d2685bb2
sed -n '16p;61p;65p' problems/circulant-copositive-six-parrilo/README.md
sed -n '43,46p' problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Statement.lean
sed -n '243,249p' problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Main.lean
sed -n '56,64p' problems/circulant-copositive-six-parrilo/lean/CirculantCopositiveSix/Extras.lean
sed -n '69,72p' problems/bordered-horn-copositive-six-parrilo/lean/BorderedHornSix/Statement.lean
sed -n '16,18p;32,33p' problems/bordered-horn-copositive-six-parrilo/lean/BorderedHornSix/Main.lean
```

## Expected vs actual

| | |
|---|---|
| **Expected** | A single main `Statement` states the fixed-level theorem displayed in the README: M in parrilo 6 2 for every circulant copositive unit-diagonal matrix, and borderedHorn b in parrilo 6 1 for every copositive bordered Horn matrix. The main theorem name has exactly the advertised conclusion. |
| **Actual** | The main `Statement` types are existential over r : Nat; the concrete levels are only in auxiliary declarations (circulant_mem_parrilo_two, main_explicit) and inside the proofs of main. |

## Proposed fix

Change the two `Statement` definitions and corresponding `main` declarations to the fixed-level conclusions M in parrilo 6 2 and borderedHorn b in parrilo 6 1; keep any some-r corollary under a separate name if needed, and update the formal-verification wording to match.

## Acceptance criteria

- [ ] CirculantCopositiveSix.Statement and main have type M in parrilo 6 2 for the advertised hypotheses.
- [ ] BorderedHornSix.Statement and main have type borderedHorn b in parrilo 6 1 for copositive borders.
- [ ] README theorem tables and formal-verification prose agree with the strengthened types.

## Notes / uncertainty

An earlier statement-fidelity review enumerated seven records with weaker main/Statement propositions, including bordered-horn; circulant is analyzed here as a further instance. Both READMEs disclose the some-r form and link stronger declarations, so this is a formal-statement packaging/fidelity issue, not a claim that the mathematical theorems or proofs are wrong.
