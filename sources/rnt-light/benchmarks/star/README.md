# Exchangeable-star executable validation

This directory independently evaluates the compliance observable

\[
J_n=e_0^\mathsf{T}
\left(H_0+\sum_i(x_iB_i+y_iC_i)\right)^{-1}e_0
\]

from the machine-checked exchangeable-star model. The executable code does not
link Lean or consume generated theorem output.

## One output, four algorithms

Every algorithm returns the same ordered array of common word coefficients for
all occupations `(a0,a1,a2,a3)`. An entry is neither an orbit sum nor an orbit
average. The order is explicitly owned by this executable protocol; it is not
inferred from Lean's `Fintype` enumeration.

The four independently coded paths are:

1. a dense word recurrence that materializes all `4^n` tensor coordinates;
2. a generic four-count recurrence that materializes all `choose(n+3,3)`
   occupation coordinates;
3. a radial dynamic program that computes `choose(n+2,2)` values and expands
   the full common output inside the measured scope;
4. a direct finite closed-form evaluator, included as an adversarial
   rank-aware challenger.

At `n=11`, these are three different structural counts: `4,194,304` dense word
slots, `364` invariant occupation slots, and `78` distinct radial values for
this particular observable. The value `364` is not advertised as the number of
distinct values of the named star response.

## Independent exact evidence

[`star_fraction_oracle.py`](star_fraction_oracle.py) uses exact
`fractions.Fraction` arithmetic. It compares a literal finite tensor-algebra
inverse with coefficientwise solutions of the full physical
`(n+1)`-by-`(n+1)` matrix equations. The latter route does not use the Schur or
radial recurrence. It also checks the exact ten-entry Lean table at `n=3` and
the negative controls.

Run the CI-sized correctness path:

```sh
python3 -m benchmarks.star.run_star_benchmark --smoke
```

After committing the sources in a clean worktree, record the full observational
protocol:

```sh
python3 -m benchmarks.star.run_star_benchmark --full \
  --output artifacts/star-response-benchmark-v1.json
python3 benchmarks/star/validate_star_artifact.py \
  artifacts/star-response-benchmark-v1.json
```

The full run covers `n=4..11`, uses at least 30 interleaved cycles, five warm-up
batches, adaptive batches of at least 200 ms, and a deterministic paired
bootstrap. It records raw integer durations, source and binary hashes, compiler
flags, platform provenance, operation counts, logical coefficient storage, and
isolated-process peak RSS.

The standalone validator applies the versioned JSON Schema and independently
recomputes cross-field identities, recurrence and agreement metrics, paired
cycle statistics, bootstrap bounds, canaries, the canonical payload digest, and
the recorded commit/tree/source hashes. Host, compiler, temporary-binary, and
timer fields remain explicitly labelled execution observations rather than a
remote attestation.

Wall time is observational. A representation-size theorem is not a runtime
theorem, and the report keeps every directional time ratio distinct. CI checks
correctness and protocol integrity but has no wall-time threshold.
