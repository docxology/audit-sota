---
id: ISSUE-008
title: "CI has no axiom, sorry, or native_decide gate and no independent kernel re-check"
severity: major
priority: P2
category: verification
labels: ["lean", "ci", "verification"]
confidence: high
submit_ready: true
affected: [".github/workflows/lean.yml:270-278,279-355", "problems/unitary-evolution-dilations/lean/UnitaryDilation.lean:12-29", "problems/isoholonomic-exact-minimum/lean/IsoholonomicVerification.lean:29-42", "problems/**/*.lean (#print axioms 230 occurrences in 68 files)", "problems/*/GUIDE.pdf (202 guides assert standard axiom profile; 45 SHA-256)", "43 README.md files across 34 problems assert a standard-axiom profile"]
source_finding_ids: ["LV-06", "GH-13"]
source_candidate_ids: ["FRESH-LEAN-CI-06", "DEEP-TRUST-01"]
---

## Summary

The workflow only runs `lake build`; lean-action explicitly disables leanchecker, lean4checker and nanoda, and there is no comment-aware grep or declaration-level assertion for sorry, admit, axiom, native_decide, ofReduceBool, unsafe, extern or implemented_by. `#print axioms` occurs 230 times in 68 files (all under `isoholonomic-exact-minimum`) but only prints output; one `run_cmd` in `UnitaryDilation.lean:12-29` checks nine declarations. All 202 `GUIDE.pdf` files and 43 `README.md` files across 34 problems assert that proofs use only Lean's standard axioms `propext`, `Classical.choice` and `Quot.sound`; 33 of those 34 README-claiming problems have no in-repo axiom check. A future contribution could add an axiom or compiler-trusting proof and still pass, and readers following the guides' `lake build` instruction cannot verify the axiom-profile claim.

## Impact

The public verification guarantee rests only on Lean elaboration without a fail-closed policy for proof escapes or allowed-axiom review. A malicious or mistaken PR could weaken the trust base while CI stays green, and readers have no repository-wide gate receipt. The 202-guide/43-README axiom-profile assertion is therefore unbacked for 33 claiming projects even though it is presented as a verified property.

## Evidence

- `.github/workflows/lean.yml:270-278,279-355` — lean-action has build/test/lint false and use-mathlib-cache/use-github-cache false; the build step runs lake build with no axiom, sorry, native_decide or independent-checker gate.
- GitHub Actions run 51438228280 log (https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results/actions/runs/51438228280) — leanchecker: false; lean4checker: false; nanoda: false; nanoda-allow-sorry: true (inert).
- `static scan of problems/**/*.lean (comment/string-stripped)` — sorry 0, admit 0, axiom declaration 0, code native_decide 0, code ofReduceBool 0, unsafe 0, opaque declaration 0, extern 0, implemented_by 0, #exit 0, #eval 0; 44 raw native_decide tokens are comment/docstring lines stating none is used; #print axioms 230 occurrences in 68 files; 14 `assert_no_sorry` commands in `IsoholonomicVerification.lean:29-42` (sorry-only, not an allowed-axiom assertion).
- `problems/*/GUIDE.pdf and problems/**/*.md` — all 202 GUIDE.pdf files contain `propext`, `Classical.choice` and `Quot.sound` (45 include SHA-256; 159 use the exact "Axioms: only ... propext" phrasing and 43 use variant wording); 43 README.md files across 34 problems state an explicit standard-axiom profile. Example: `problems/hamiltonian-cayley-p-times-two/README.md:127` and `lean/README.md:77` assert every declaration depends only on the three axioms while that project's 124 Lean files contain 0 `#print axioms` and 0 `run_cmd`.
- `problems/unitary-evolution-dilations/lean/UnitaryDilation.lean:12-29` — The single run_cmd CollectAxioms check covers nine fixed declarations, not a repository-wide gate.
- `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/BaseH4.lean:486-490` — The heavy certificate uses `decide +kernel` on a fixed object; compiler-trust constructs would not be caught by the current workflow gate.

## Reproduction

git clone https://github.com/continuable-intelligence/continuable-intelligence-mathematical-results.git
cd continuable-intelligence-mathematical-results && git checkout d4a06d49ec8641a3e308f8447216cdc5d2685bb2
gh run view 51438228280 --repo continuable-intelligence/continuable-intelligence-mathematical-results --log | grep -nE 'leanchecker|lean4checker|nanoda' | head
echo "guides=$(for g in problems/*/GUIDE.pdf; do pdftotext "$g" - 2>/dev/null | grep -q propext && echo x; done | wc -l | tr -d ' ')/202"
grep -rl '#print axioms' problems --include='*.lean' | wc -l
grep -rn 'run_cmd' problems --include='*.lean'
sed -n '270,278p;279,355p' .github/workflows/lean.yml

## Expected vs actual

| | |
|---|---|
| **Expected** | Every build run fails on any forbidden proof-escape construct and asserts allowed axioms for main/Statement declarations; an independent checker runs on at least direct builds or a sample. |
| **Actual** | No fail-closed gate exists; warningAsError does not catch axiom declarations or native_decide, and #print axioms output is informational. Current code scan is clean (0 sorry/axiom/code native_decide), so this is a missing preventive gate rather than an observed unsound proof. |

## Proposed fix

Add a comment/string-aware CI gate for the forbidden token/declaration set (sorry, admit, axiom, native_decide, ofReduceBool, unsafe, extern, implemented_by) with a fixture proving it fails closed. Add a Lean checker/script asserting that every project's main/Statement declarations depend only on propext, Classical.choice and Quot.sound. Optionally enable lean4checker/nanoda for direct builds and record the gate/checker receipt in the run log. Until a per-project receipt exists, qualify the 202 GUIDE.pdf and 43 README axiom-profile statements or replace "run lake build to check" with the actual assertion command.

## Acceptance criteria

- [ ] CI fails on a fixture containing sorry, axiom, native_decide or ofReduceBool.
- [ ] CI prints and asserts allowed axioms for every project's main/Statement declarations and exits nonzero on unexpected axioms.
- [ ] A successful run records the independent-checker or axiom-gate receipt.
- [ ] The 202 GUIDE.pdf and 43 README axiom-profile statements match a per-project checked receipt or are explicitly qualified; `exact-query-all-gaps/README.md:49` does not present an unbuilt project as axiom-verified.

## Notes / uncertainty

The 44 raw native_decide tokens are comment lines, not code usage; code has 0 native_decide and 0 ofReduceBool. Missing preventive gate only — no observed unsound proof. Existing cached/reused projects must be re-selected or re-run under the new gate rather than inheriting prior builds. Expanded 2026-12-26 with validated guide/README axiom-claim evidence at commit d4a06d4; the 230 `#print axioms` occurrences all lie under `isoholonomic-exact-minimum`, and 33 of the 34 README-claiming problems have no `#print axioms` or `run_cmd`.
