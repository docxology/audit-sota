# RNT-LIGHT provenance

This note separates repository chronology, mathematical reconstruction, formal
verification, executable observation, and claims of priority. These are distinct
classes of evidence.

## Original research program

The earliest examined snapshot of the original RNT repository is commit
`b1cf28675be5fc5720d90f0d14b7c3799d32791c`, recorded by Git at
`2025-05-21T14:51:10-07:00`. Its source already contains a nilpotent local
algebra, tensor powers, an `n + 1` sector ansatz with binomial weights, lattice,
flow, action, cascade, and synthesis. The single public originator attribution is
kept in the opening lines of the project README.

The 2025 local algebra has eight basis coordinates, including the top monomial
`eps1 eps2 theta`. The certified `A7` is a later quotient in which that monomial
vanishes. The four-dimensional `B4` is a later hyper-dual subalgebra of `A7`.
These carriers are related, but they are not identical.

This Git record establishes repository chronology. It does not by itself prove
public disclosure, priority, patentability, or mathematical novelty. When a
local clone of the original repository is available, its recorded root, tree,
timestamps, authorship match, and source blobs can be replayed explicitly:

```bash
.venv/bin/python scripts/reproduce.py --original-rnt '/absolute/path/to/RNT'
```

The ordinary release gate does not depend on that external checkout.

## AI-assisted reconstruction

A human-directed, AI-assisted investigation in 2026 reconstructed the original
tensor-and-binomial pattern as a permutation-symmetric response problem. The
candidate definitions were tested against counterexamples, prior art, exact
rational cases, independent executable implementations, and Lean's kernel.

The contribution under evaluation is the conjunction of:

- the specific RNT `A7/B4` response semantics;
- a permutation action and exact occupation-coordinate realization;
- an explicitly equivariant star-compliance equilibrium;
- a commuting dense/reduced evaluation theorem in Lean;
- source-bound executable oracles and falsification controls.

This reconstruction is later than the 2025 source and is not presented as proof
of the source author's original intent. Workflow roles are recorded only as
anonymous technical functions; they are not persons, organizations, or external
reviewers.

## Certified star-compliance result

For the named exchangeable star system, Lean verifies the positive-definite base
matrix and exact solve, the lifted physical matrix and unique equilibrium, the
joint factor/spatial permutation action, and coefficientwise equality between
dense invariant compliance and a directly defined occupation evaluator for every
finite leaf count. An exact three-leaf rational table, a structure-constant
convolution check, and nilpotence canaries constrain the interpretation.

The pinned axiom report records only `propext`, `Classical.choice`, and
`Quot.sound`; it contains no project-defined axiom or proof hole. The result is
not a theorem for arbitrary PDEs or networks and does not turn a coordinate
identity into a universal performance claim.

## Executable star-response result

The versioned
[`star-response-benchmark-v1.json`](../artifacts/star-response-benchmark-v1.json)
records four separately coded evaluators over `n = 4..11`, exact rational oracles
over `n = 0..5`, complete ordered coefficient arrays, negative controls,
operation and memory scopes, 960 raw timing samples, and source, host, and
compiler provenance. The standalone semantic validator recomputes its
cross-hashes, exact comparisons, recurrence residuals, counter invariants, and
timing summaries.

At `n = 11`, every evaluator materializes the same ordered 364-coefficient output within the binary64 acceptance contract. The dense recurrence uses 4,194,304 internal word coordinates; the generic occupation recurrence uses 364; the operator-specific rank-aware and closed challengers use 78 internal radial states before materializing the same output. The 78-state observation is executable evidence, not a theorem of minimality.

On the recorded Apple M5 Max run, the generic occupation evaluator's paired dense/occupation time ratio has point estimate `57160.69943639192` and one-sided 95 percent lower bound `57098.878150055716`. This comparison is only against the dense recurrence. The fastest other symmetry-aware same-output baseline was the 78-state rank-aware evaluator; it was about 4.3 times faster than the generic occupation path. Consequently the strict 10000-fold claim against the strongest valid structured baseline is explicitly rejected for this system. Timing remains a host-specific observation and is not a CI acceptance threshold.

## Radial center-compliance result

For the explicitly defined exchangeable edge/ground-perturbed star with unit
center load over `B4`, Lean proves that the named center-compliance coefficient
function factors through `(active,mixed)`. The exact coordinate ledger is
\(4^n\), \(\binom{n+3}{3}\), and \(\binom{n+2}{2}\); at `n = 11` the counts
are 4,194,304, 364, and 78. Lean also proves that all three corresponding
coordinate-count ratios are unbounded in `n`.

This is an exact theorem for one named observable. It is not a 78-dimensional
reduction of the full lifted operator or equilibrium, not a minimality theorem,
and not an all-`n` runtime, memory, or acceleration law.

## Public evidence and release contract

Every promoted public statement is assigned exactly one evidence class:
`Machine-checked`, `Executable validation`, or `Research frontier`. The release
gate compiles the public Lean witnesses, audits their axioms and source surface,
validates the numerical artifacts and schemas, checks documentation claims
against those artifacts, and runs warning-clean static analysis over all tracked
implementation languages.

This contract certifies repository-local consistency and reproducibility. It
does not authenticate an execution host, constitute third-party review, prove
world novelty, establish patentability or freedom to operate, or close the
external specialist-review gate.

## Evidence and promotion boundary

Hyper-dual arithmetic, symmetric and multisymmetric invariants, stars-and-bars
counting, equitable quotients, bivariate recurrence closure, and Schur/Kron
reduction are established ingredients. The unresolved candidate is their
operator-specific conjunction for the named star observable, its Lean proof, and
its source-bound executable realization.

The dated search scope, closest primary sources, access limits, and automatic
downscope rules are recorded in [`PRIOR_ART.md`](PRIOR_ART.md). If an earlier
source implies the same center-compliance factorization or an equivalent
two-statistic recurrence, the candidate is reduced to a Lean-verified
specialization and reproducible implementation.

## Reproducible manifest

[`provenance-manifest-v2.json`](../artifacts/provenance-manifest-v2.json) is an
identity-free ledger of anonymous verification workstreams, falsifiable claims,
theorem and artifact anchors, source hashes, and open external-review gates. It
contains no private prompts, hidden reasoning, task paths, or fabricated
identities. [`check_provenance.py`](../scripts/check_provenance.py) validates the
ledger and the single-attribution rule.
