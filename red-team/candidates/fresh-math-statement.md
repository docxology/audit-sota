# Fresh math-statement audit candidates

## BLUF

Six actionable candidates from a fresh pass over all 202 catalogue records at
`fa9259a13ae1a2f902e2bbe50e4909ff180f4154`. The strongest are:

1. **`ExactGapFamilyTwo` was not fully built at the pinned commit** and the README
   overstates kernel-checking; Definition 1 and the family target are `def Statement`
   propositions, not proved theorems.
2. **The thrackle formal-verification table mislabels Conway's conjecture as
   "Theorem 1"** and links an unproved `def Statement`.
3. **Several displayed theorems are stronger than the linked main Lean
   `Statement`**: six records with omitted explicit witnesses/uniqueness/equality,
   plus two copositive-six records whose `Statement` only asserts `∃ r` instead of
   the fixed level `2` or `1`.

The remaining candidates are minor link/metadata defects. No theorem is asserted
mathematically false; these are statement-fidelity and verification-status
defects. Prior findings `SF-01`, `SF-02`, and `SF-03` were used only as leads and
re-derived from the fresh clone.

## Candidate summary

| ID | Severity | Category | Affected | Defect |
|---|---|---|---|---|
| FRESH-MATH-01 | major | verification | `exact-query-all-gaps` | Pinned `ExactGapFamilyTwo` job cancelled before the default target; README claims all theorems/every numbered statement are Lean-checked; Definition 1 points to `def Statement`. |
| FRESH-MATH-02 | medium | statement-fidelity | `thrackle-pattern-laws-even-eight` | Table calls Conway's conjecture "Theorem 1" and links unproved `def Statement`; note's actual Theorem 1 is the proved restriction/pullback/bicyclic statement. |
| FRESH-MATH-03 | medium | statement-fidelity | `circulant-copositive-six-parrilo`, `bordered-horn-copositive-six-parrilo` | Main `Statement` has `∃ r` while README states fixed level `K_6^(2)` / `K_6^(1)`; stronger declarations exist separately. |
| FRESH-MATH-04 | medium | statement-fidelity | `kalman-discrete-period-three`, `barycenter-support-three`, `switched-observability-conjecture`, `almost-periodic-cesaro`, `zames-falb-two-frequencies`, `subsampled-gaussian-privacy` | Main linked `Statement` omits explicit constants/witnesses, distinctness, uniqueness, or crossing equality stated in the README theorem; auxiliary proofs exist separately. |
| FRESH-MATH-05 | minor | docs | `fixed-signal-realization`, `direct-lifts-of-flow-moves`, `exact-mass-closure` | Root README proof link points to an auxiliary/weaker declaration instead of the headline theorem. |
| FRESH-MATH-06 | minor | metadata | `wilmshurst-column-two-excess`, `hamiltonian-cayley-p-times-two`, `exact-query-all-gaps` | Catalogue titles/H1s omit binding hypotheses or say "at every gap" for an even-gap result. |

## Key evidence

### FRESH-MATH-01 — `exact-query-all-gaps`

- `problems/exact-query-all-gaps/README.md:7` says the three Lean projects and the
  proved theorems are each checked by the Lean kernel; `:49` says "Lean proves
  every numbered statement of the note"; `:53` labels Definition 1 as "Conjecture 1
  ... as one Lean proposition" and links `ExactQueryAllGaps.Statement`.
- `problems/exact-query-all-gaps/lean/ExactQueryAllGaps/ExactQueryAllGaps/Statement.lean:65-69`
  is `def Statement : Prop := ...` (the open-conjecture Definition 1), and
  `problems/exact-query-all-gaps/lean/ExactGapFamilyTwo/ExactGapFamilyTwo/Statement.lean:56-59`
  is another `def Statement : Prop := ...` for the `k=2,l=n-2` family; no theorem
  proves either unconditionally. Definition 1 is honestly labeled a conjecture in
  its table row, so the fresh defect here is chiefly the missing complete build,
  plus the literal "every numbered statement" wording.
- `sources/github/workflow_runs.json` run `51438228280` has
  `head_sha=fa9259a…` and `conclusion=cancelled`; job `159134136944`
  (`Build proof projects (group 1)`) is `conclusion=cancelled`.
- `sources/github/logs/run-51438228280.log:2639,2668-2669,2690`: the custom script
  built `ExactGapFamilyTwo.BasePackG5` (8733 jobs completed), then started
  `ExactGapFamilyTwo.BaseH4`, and the operation was canceled before the final
  default `lake build` (the script runs that final build after its heavy-module
  loop). `lakefile.toml:1-2` sets the default target to `ExactGapFamilyTwo`, whose
  root imports `BaseH4` and many later modules.
- The `ExactQueryAllGaps` project in group 4 completed successfully
  (`log:1429`); the cancelled group-1 job is the missing full-build evidence.

### FRESH-MATH-02 — `thrackle-pattern-laws-even-eight`

- `README.md:61-63` claims Lean proves every numbered statement and the formal
  notes match all sixteen numbered statements.
- `README.md:67` labels "Conway's conjecture as a proposition" as **Theorem 1**
  and links `ConwayThrackle.Statement`; `README.md:68-70` then labels the actual
  Theorem 1(a)-(c) restriction/pullback/bicyclic clauses.
- `lean/ConwayThrackle/Statement.lean:55-56` is only `def Statement : Prop := ...`.
  `grep -rn '\bStatement\b' ...` finds no theorem of type `Statement`; other
  occurrences are imports and `Sanity.lean` examples.
- `README.md:36` and the research note's Theorem 1 (PDF line 54) are the
  restriction/pullback/bicyclic theorem, not Conway's conjecture.
- `O6Restrict.lean:34` is a `def restrict` returning a `Thrackle` term, which is
  fine as a constructive proof term; the unproved Conway row is the defect.

### FRESH-MATH-03 — fixed level hidden by `∃ r`

- `circulant-copositive-six-parrilo/README.md:16` states
  `M ∈ K_6^(2)`. `Statement.lean:44-46` says
  `∀ M, ... → ∃ r : ℕ, M ∈ parrilo 6 r`; `Main.lean:243-249` has
  `theorem main : Statement` and its proof returns `⟨2, ...⟩`. The stronger
  `Extras.lean:58-64` (`circulant_mem_parrilo_two`) is linked at README:65.
- `bordered-horn-copositive-six-parrilo/README.md:33` states
  `M_b ∈ K_6^(1)`. `Statement.lean:69-72` says
  `∀ b, ... → ∃ r : ℕ, borderedHorn b ∈ parrilo 6 r`;
  `Main.lean:16-18` proves the level-one theorem `main_explicit`, and
  `Main.lean:32-33` packs it into `main : Statement` via `⟨1, ...⟩`.

### FRESH-MATH-04 — weaker main `Statement` in six records

- **Kalman** (`kalman-discrete-period-three`): README:15-21 names explicit
  `φ*`, orbit, and input; `Statement.lean:74-81` existentially quantifies them.
  `Main.lean:41-46` instantiates `phiStar`, `orbitX`, `orbitY`, `inputStar`; the
  explicit values and properties are in `Orbit.lean:19,31,46,51,56,64,174`.
- **Barycenter** (`barycenter-support-three`): README:11 specifies
  `(R^18)^3` and distinct points; `Statement.lean:44-48` has arbitrary `d` and
  no injectivity; `Lower.lean:113-115` gives `d=18` and `Points.lean:117-130`
  proves the three injectivity lemmas separately.
- **Switched observability** (`switched-observability-conjecture`): README:9
  specifies `l=2` and `l=1`; `Statement.lean:106-110` existentially quantifies
  `l` and only asserts `∃ i < l` / `∀ i ≤ l`; `Main.lean:600-604` supplies the
  required witnesses with `l=2` and `l=1` (and `sysA_minimal:437`,
  `sysA_tail_not_observable:449`, `sysB_not_minimal:594`).
- **Almost periodic** (`almost-periodic-cesaro`): README:13 says "unique z";
  `Statement.lean:67-74` has only `∃ z : X, ...`; uniqueness is the separate
  `fixed_unique` at `Sanity.lean:140-144`.
- **Zames–Falb** (`zames-falb-two-frequencies`): README:15 names the explicit
  plant, frequencies, and weights; `Statement.lean:59-61` is an existential over
  `d,a` and `ExcludedBy 2`/`¬ ExcludedBy 1`, without naming the plant or
  frequencies. `Main.lean:132-134` (`twoFreq_A`), `:115-117` (`weighted_A_zero`),
  `:119-131` (`weighted_A_le`), and `:258-263` (`main`) supply the explicit facts.
- **Subsampled Gaussian** (`subsampled-gaussian-privacy`): README:18 states
  `ε*>0`, equality `δ_D(ε*)=δ_P(ε*)`, strict inequalities, exactly one crossing,
  and T=1 coincidence. `Statement.lean:53-57` (`StatementCrossing`) only asserts
  `∃ ε₀ ε₁, 0≤... ∧ ε₀=ε₁ ∧ Separates σ T ε₀ ε₁`; the crossing equality and
  uniqueness are in `Main.lean:21-23` (`exists_crossing`) and `:26-28`
  (`existsUnique_crossing`).

### FRESH-MATH-05 — headline proof links miss the headline theorem

- `fixed-signal-realization/README.md:27` links only
  `SwitchedRealization.lean:8` (`smaller_than_algorithm`, which proves only
  `1+2+1 < algorithm total`). The exact threshold theorems are
  `Minimum.lean:264-276` (`minimum_nonzero`, `minimum_zero`), not linked from the
  root README.
- `direct-lifts-of-flow-moves/README.md:24` links only
  `Cycles.lean:332` (`obstruction_and_bypass`), not the criterion theorem
  `Direct.lean:194-197` (`directLift_iff : DirectLift ↔ UpperTest ∨ LowerTest`).
- `exact-mass-closure/README.md:27` links only
  `IntervalMeasured.lean:133` (`measuredInterval_iff`, exact-mass feasibility),
  not the closure/missing-boundary theorems
  `IntervalMeasured.lean:139-147` or `Closure.lean:39-40,78-79`.

All three stronger declarations are listed in their respective `lean/README.md`,
so this is under-linkage, not a missing proof.

### FRESH-MATH-06 — catalogue title/H1 scope drift

- `README.md:449` title: "At least 3n + 2 zeros in Wilmshurst’s quadratic
  column" — omits `n≡2 (mod 4)`, which is in the summary on line 450 and the
  problem H1. The theorem is false without the congruence scope.
- `README.md:265` title: "Hamiltonian cycles on products of odd p-groups with the
  group of order two" — omits the commutator-subgroup exponent `p`/order `≤ p²`
  hypothesis stated in the summary on line 266 and the problem H1.
- `problems/exact-query-all-gaps/README.md:1` H1 says "EXACT at every gap"
  although the summary (`README.md:326-327`) and Result cover even gaps `d≥4`
  (and the separate d=8 unbalance work); odd gaps are not proved. Change H1 to
  "at even gaps" or "towards every gap".

## Method and coverage

The fresh clone at `fa9259a13ae1a2f902e2bbe50e4909ff180f4154` was treated as
read-only. All 202 research-note PDFs were extracted with `pdftotext -layout` to
`/tmp/sota_pdf_text/<id>.txt`; all 202 READMEs, catalogue records, and Lean
source trees were scanned for theorem-table links, `Statement`/`main`
declarations, unproved `def`s, and numeric/title scope diffs. 60+ records were
manually inspected, including the prior 45-record statement-faithfulness sample.
Every cited line was re-probed with `nl`/`sed`/`grep`. Pinned GitHub workflow run
`51438228280` jobs and logs were inspected in `sources/github/`; live baseline
facts (`fa9259a` remote, site byte-identical) were taken from the intake snapshot
and not re-fetched.

## Limitations

- Lean projects were not rebuilt locally; build-status findings rely on the
  pinned CI snapshot and static source inspection.
- The review is documentation/statement-fidelity, not a formal proof audit. No
  theorem is called mathematically false, and no position is taken on open
  conjectures.
- PDF layout extraction can lose notation; PDF references are used only to
  corroborate numbering/scope already visible in README/Lean text.
- The ~140 records not manually read may contain additional subtle mismatches
  beyond the automated scans.
- `zaremba` Corollary 2, `power-domination` full classification, and other
  explicitly disclosed outside-Lean arguments were checked and left out of the
  candidate list because their READMEs state the limitation.
