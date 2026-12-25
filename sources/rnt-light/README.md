# RNT-LIGHT

[![Lean 4 CI](https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml/badge.svg)](https://github.com/alvovich/RNT-LIGHT/actions/workflows/lean.yml)
[![Apache 2.0](https://img.shields.io/badge/license-Apache%202.0-blue.svg)](LICENSE)

**Research program and project direction:** Andrei Sorokin.

**Exact mixed responses through proved computational reduction.**

RNT-LIGHT computes how changes in different parts of a system interact in a
chosen observable. For an exchangeable star network, it proves that a complete
family of mixed response coefficients can be reconstructed from a compact set
of sufficient values, then implements the corresponding recurrence in C++.

The response family is square-free: each declared parameter direction appears
at most once in a coefficient. Tensor composition retains joint effects across
many branches, with total degree up to `2n` for `n` branches.

After the one-time setup under [Reproduction](#reproduction), the complete
repository gate is one command:

```bash
.venv/bin/python scripts/reproduce.py
```

## Why mixed responses matter

Consider a spring network with a center and `n` interchangeable branches. Each
branch has an edge stiffness and a leaf-to-ground stiffness, both initially
one; the center also has unit grounding. Apply a unit load at the center. Its
displacement is the **center compliance**.

The base solution gives one displacement. Mixed responses reveal how changing
several components together changes that displacement. For three branches:

| Three-branch response | Exact coefficient |
|---|---:|
| Base center compliance | `2/5` |
| One edge or one ground channel | `-1/25` |
| Edge and ground on the same branch | `-4/125` |
| Edge and ground on different branches | `1/125` |

The separate first effects are equal. Their mixed corrections have opposite
signs: two small positive changes reinforce the decrease on one branch and
partially offset it across different branches, relative to their separate
effects. Knowing the separate sensitivities alone misses that distinction.
This is the information a response calculation can supply to tolerance analysis
and the study of interacting design changes.

The [exact three-branch table](RNT/V2/Physics/StarOccupationRecurrence.lean)
is proved in Lean. Its ordinary sensitivity interpretation follows from
eliminating the leaves:

$$
J(k,g)=\left(1+\sum_i\frac{k_i g_i}{k_i+g_i}\right)^{-1}.
$$

At `k_i = g_i = 1`, the selected first and mixed partial derivatives give the
table above. The Lean bridge establishes the formal coefficient identity.
The square-free family omits repeated differentiation in one parameter and is
not an exact nonlinear prediction for arbitrary finite parameter changes.

## What this project contributes

For every finite branch count, RNT-LIGHT proves that **each square-free
coefficient of this center compliance depends on just two counts**:

- `active`: how many branches participate;
- `mixed`: how many participating branches carry both perturbations.

The project defines a finite recurrence on these counts, proves its closure,
and proves that it reconstructs every coefficient of the physical formal
equilibrium's center observable. The result connects the declared network
equations to a sufficient representation and an explicit calculation.

The main formal results are
[coefficientwise equality with the physical compliance](RNT/V2/Physics/StarRadialBridge.lean)
and [finite recurrence closure and reconstruction](RNT/V2/Physics/StarRadialQuotient.lean).
A separately written C++ implementation evaluates the recurrence and is checked
against independent exact rational routes.

This establishes an exact reduction for the named observable. The next research
step is to identify further operator and observable families with comparable
closure, using the reusable algebra and reduction contracts in the library.

## The computational result

> **Prove the symmetry. Remove the redundant computation.**
>
> For a precisely defined response problem with 17 exchangeable sites, the
> literal hyper-dual tensor contains **17,179,869,184 response words**.
> RNT-LIGHT proves that the complete permutation-invariant output is determined
> by **171 radial coefficient values**, from which **all 1,140
> occupation-coordinate output coefficients** are reconstructed.
>
> That is an exact coordinate ratio above **100,000,000:1**.

For the certified center-compliance observable, Lean proves the dimension
formulas for every finite $n$

$$
\boxed{
4^n
\;\longrightarrow\;
\binom{n+3}{3}
\;\longrightarrow\;
\binom{n+2}{2}
}.
$$

The three quantities have different meanings:

- $4^n$ is the direct tensor carrier;
- $\binom{n+3}{3}$ is the dimension of the permutation-invariant carrier;
- $\binom{n+2}{2}$ is the sufficient radial coefficient family from which that
  output is reconstructed.

| Sites $n$ | Direct tensor words | One binary64 value per word | Invariant output coefficients | Sufficient radial values | Direct/radial ratio |
|---:|---:|---:|---:|---:|---:|
| 11 | 4,194,304 | 32 MiB | 364 | 78 | >53,773× |
| 14 | 268,435,456 | 2 GiB | 680 | 120 | >2,236,962× |
| 17 | 17,179,869,184 | 128 GiB | 1,140 | 171 | >100,467,071× |
| 20 | 1,099,511,627,776 | 8 TiB | 1,771 | 231 | >4,759,790,596× |
| 32 | 18,446,744,073,709,551,616 | 128 EiB | 6,545 | 561 | >32,881,896,744,580,305× |

These are exact integer consequences of the proved dimension formulas. Lean
also proves that the direct-to-occupation,
direct-to-radial, and occupation-to-radial coordinate ratios have no finite
ceiling as $n$ grows.

At `n = 32`, merely assigning one binary64 number to every direct coordinate
would require 128 EiB. The mathematically exact radial representation of this
center-compliance coefficient function has 561 sufficient values and
reconstructs all 6,545 invariant coefficients. The theorem makes this
coefficient family accessible without storing its
exponentially many repeated entries. The counts describe representations;
recorded execution measurements cover `n = 4..11`.

## How the reduction works

Each branch carries the four-coordinate hyper-dual cell

$$
B_4=\operatorname{span}
\{1,\varepsilon_1,\varepsilon_2,\varepsilon_1\varepsilon_2\}
\subset A_7.
$$

The generators mark edge and ground changes; their product records their joint
effect. Tensoring `n` cells gives `4^n` words. Once the operator is proved
equivariant, the load and observable invariant, and the equilibrium unique,
words in the same orbit carry the same coefficient. Four occupation counts
index the permutation orbits. Each output is the common coefficient of a word.

Eliminating the leaves exposes a further symmetry of center compliance:

$$
S=\frac{n+2}{2}+\frac14\sum_i(x_i+y_i+x_i y_i),
\qquad \widehat J_n=S^{-1}.
$$

Swapping `x_i` and `y_i` on any individual branch preserves this Schur expression.
Together with branch permutations, this gives the two counts `active` and
`mixed`. Their valid pairs satisfy `0 ≤ mixed ≤ active ≤ n` and number
$\binom{n+2}{2}$. The proof preserves the full square-free coefficient family
exactly. This additional symmetry belongs to the center observable; the
[operator canaries](RNT/V2/Physics/StarRadialCanaries.lean) distinguish it from
symmetries of the full equilibrium.

## Certified physical observable

The reference system is an exchangeable star diffusion/spring network with
center node `0`, leaves `1..n`, and base operator

$$
H_0(n)=I+L_{\mathrm{star}_n}.
$$

Each $B_i=(e_0-e_i)(e_0-e_i)^\top$ perturbs the edge joining the center to leaf
$i$, while $C_i=e_ie_i^\top$ perturbs the leaf-ground term. The lifted operator
and observable are

$$
\widehat H_n
=
H_0(n)+
\sum_{i=1}^{n}
\left(
\varepsilon_{1,i}B_i+\varepsilon_{2,i}C_i
\right),
$$

$$
\widehat J_n=e_0^\top\widehat H_n^{-1}e_0.
$$

The base operator is positive definite. Lean proves existence and uniqueness of
the lifted equilibrium, permutation equivariance, and equality between its
center-compliance coefficients and the reduced evaluator for every finite `n`.
See [the physical bridge](RNT/V2/Physics/StarMatrix.lean) and
[the coefficientwise theorem](RNT/V2/Physics/StarRadialBridge.lean).

## Executable evidence

The executable consequence is visible in the recorded Apple M5 Max experiment.
At `n = 11`, the repository's 78-value rank-aware recurrence materialized the
same 364-coefficient output as its 4,194,304-word dense recurrence. Across
paired runs, the measured ratio between those two named implementations was
**245,844.61×**; the one-sided 95% lower bound was **245,391.44×**.

Four separately implemented C++17 paths materialize the same canonically
ordered coefficient array. At `n = 11` the recorded medians were:

| Path | Internal values | Materialized outputs | Median per evaluation |
|---|---:|---:|---:|
| Dense word recurrence | 4,194,304 | 364 | 127.299 ms |
| Occupation recurrence | 364 | 364 | 2.227 µs |
| Radial recurrence | 78 | 364 | 518.498 ns |
| Direct finite challenger | 78 | 364 | 578.483 ns |

The versioned artifact contains 960 raw timing samples over `n = 4..11`: four
algorithms, eight sizes, and 30 interleaved cycles per size. At `n = 11`, the
paired dense/radial ratio had point estimate `245844.60684856673` and a
one-sided 95% lower bound of `245391.44114210916`.

At `n = 11`, the radial recurrence was about 4.3 times faster than the occupation
recurrence and about 1.12 times faster than the direct finite challenger.
The dense comparison measures the benefit of avoiding literal tensor
enumeration; the structured comparisons measure the additional benefit of this
recurrence among the implemented alternatives. These are host-specific
measurements for the named output. The predeclared 10,000-fold gate for
occupation against the fastest other structured path was not met.

The C++ timer includes coefficient allocation, recurrence, complete output
materialization, and checksum. It excludes common ordering setup, process
startup, compilation, diagnostics, serialization, and Python orchestration.
The implementation is separate from Lean; its binary64 output is validated
against exact rational coefficients under the recorded error contract.

The independent 64-site diffusion-chain demonstrator computes seven response
channels by an algebra-valued Thomas solve and a base-factorization/tangent
route. It establishes correctness for one fixed stable system; it is not a
runtime comparison.

See the [Technical Validation Note](docs/TECHNICAL_VALIDATION.md) for numerical
residuals, timing scope, operation counters, negative controls, and the two
protocols. The [star artifact](artifacts/star-response-benchmark-v1.json) retains
every timing sample; the [response artifact](artifacts/response-jet-observation-v1.json)
records the chain calculation.

## Exact finite response calculus

The wider calculus uses the seven-dimensional algebra

$$
A_7=
\mathbb C[\varepsilon_1,\varepsilon_2,\theta]/
(\varepsilon_1^2,\varepsilon_2^2,\theta^2,
 \varepsilon_1\varepsilon_2\theta).
$$

Its augmentation ideal $m$ satisfies $m^2\ne0$ and $m^3=0$. If $G$ is a
two-sided inverse of $H_0$, and every entry of the matrix $N$ lies in $m$,
Lean proves the exact, noncommutative matrix identity

$$
\boxed{(H_0+N)^{-1}=G-GNG+GNGNG}.
$$

The quadratic term is exact and essential. The algebra records a value, three
first responses, and three pairwise mixed responses in one finite carrier. It
has no dedicated diagonal-output coordinate and makes no diagonal-Hessian or
higher-response guarantee.

Response filtration and RNT weighting are independent. Thus $\theta$ has
response order 1 and independently RNT weight 2. Assigning it an operator
interpretation requires an additional, explicit bridge. The full basis,
multiplication table, augmentation, weight complex, tensor powers, native
finite-module carrier, exact rational oracle, and affine response flow are documented in the
[Technical Validation Note](docs/TECHNICAL_VALIDATION.md).

<details>
<summary>Additional formal structures and their exact scope</summary>

The zero-differential weight complex has ordinary dimensions $(1,2,2,2)$. Its
ordinary degree-three object remains two-dimensional. Only the explicitly
selected quotient

$$
\mathrm{ChosenH3}=H^3/
\langle[\varepsilon_1\theta]-[\varepsilon_2\theta]\rangle
$$

is one-dimensional.

`ResponseTensorPower n` is Mathlib's genuine tensor power over $\mathbb C$, and
Lean proves its dimension is $7^n$. It is a compositional carrier, not a
compressed representation or an efficiency theorem.

Its seven-channel center is the exact four-site rational oracle. The categorical
carrier is explicitly constant; the response state flow is the nontrivial object.
The affine half-step fixes the oracle, is nonidentity away from it, divides
squared coefficient-state distance by four, and converges.

</details>

## Where the mechanism can matter

Many engineering and scientific workflows repeatedly solve systems with
components that may be exchangeable for a chosen operator, load, and observable.
When that property is proved, the cost can be governed not only by the base
solve, but by the number of perturbation combinations whose responses must be
represented.

RNT supplies a precise route to a smaller calculation:

1. encode first and mixed responses in a finite nilpotent algebra;
2. compose local response cells by tensor product;
3. prove which tensor words are equivalent under the physical symmetry;
4. prove that the chosen observable closes on a smaller coordinate family;
5. execute the certified recurrence on conventional hardware.

The immediate research frontiers are operator families assembled from repeated
or exchangeable components. Each requires its own formal bridge:

| Application frontier | Candidate repeated structure | Candidate observable | Bridge required for promotion |
|---|---|---|---|
| Communications and sensing | antenna elements, channels, sensor branches | aggregate and mixed response to paired component perturbations | prove equivariance of the array or channel operator and invariance of the aggregate observable |
| Power, thermal, and data-center infrastructure | replicated feeds, cooling branches, hub-and-spoke networks | service, compliance, and reliability response | prove branch exchangeability and closure of the chosen service or compliance observable |
| Electronic and mechanical design | circuit motifs, cells, modular load paths | mixed tolerance and load sensitivity | prove that the motif action preserves the device equations and tolerance observable |
| Digital twins and robust control | repeated parameterized subsystems | first and pairwise response tables for a quantity of interest | prove a subsystem permutation action and a quotient-compatible update and observation map |

After such a bridge is proved, an explicit reduced evaluator can be implemented
on conventional numerical backends, using the sufficient response coordinates
instead of the full combinatorial carrier.

The same architecture suggests longer-range programs for graph operators,
optimization, array processing, molecular response models, and discretized PDE
systems used in forecasting. In each case the decisive step is mathematical:
prove that the actual operator and observable respect the proposed quotient.
The reduction itself is backend-independent. This release implements and
measures a C++17 CPU realization; GPU and other accelerator realizations remain
future engineering work.

## Claim ledger

Every public claim has one evidence class.

<!-- CLAIM_LEDGER_START -->
| Claim | Theorem or artifact | Status |
|---|---|---|
| Seven-dimensional finite response calculus, exact inverse, typed mixed channels, and tensor carrier | `presentationAlgEquiv`, `finrank_responseAlgebra`, `matrix_perturbed_inverse_formula_two_sided`, `Jet2`, `evalJet2`, `polynomial_aeval_taylor_order_two`, `responseTensorPower_finrank` | **Machine-checked** |
| Permutation invariants of the B4 tensor power and exact occupation multiplication | `cellResponseTensorPower_finrank`, `occupationCoordinateEquiv`, `occupationOrbitBasis_mul`, `binarySector_complement_pairing` | **Machine-checked** |
| Named star equilibrium and dense/occupation coefficient equality for every finite n | `starBaseMatrix_posDef`, `starSolve_spec`, `StarResponse.liftedStarMatrix_solution_unique`, `StarResponse.denseStarCompliance_eq_starCompliance`, `StarResponse.invariantStarCompliance_eq_starOccupationEvaluator` | **Machine-checked** |
| Center-compliance factorization and exact 4^n to choose(n+3,3) to choose(n+2,2) ledger | `StarResponse.invariantStarCompliance_eq_radialLift`, `StarResponse.occupationConvolution_starZ_radial_finite`, `StarResponse.starResponse_carrier_dimensions`, `StarResponse.starResponse_carrier_dimensions_eleven`, `StarResponse.radialOccupationFiberEquiv` | **Machine-checked** |
| Unbounded dense/occupation, dense/radial, and occupation/radial coordinate-count ratios | `dense_to_occupation_coordinate_ratio_unbounded`, `dense_to_radial_coordinate_ratio_unbounded`, `occupation_to_radial_coordinate_ratio_unbounded` | **Machine-checked** |
| Fixed 64-site response calculation with tangent, finite-difference, iterative, and canary checks | response artifact, schema, reference tests | **Executable validation** |
| Four same-output star evaluators, exact small-n oracles, negative controls, and 960 timing samples | star artifact, semantic validator, replay test | **Executable validation** |
| Identity-free record of the AI-assisted verification methodology and release gates; not independent attestation of historical process | provenance manifest, axiom guards, release checkers | **Executable validation** |
| Novelty, priority, patentability, and freedom to operate | scoped prior-art ledger and open external-review gates | **Research frontier** |
| A 10,000-fold advantage over the fastest valid structured same-output baseline on another operator family | versioned predeclared benchmark protocol and promotion gate | **Research frontier** |
| PDE, optimization, graph, quantum, lattice, action, cascade, and synthesis extensions | promotion contracts in the Research Program | **Research frontier** |
<!-- CLAIM_LEDGER_END -->

## Reproduction

The canonical public root is `import RNT`. The project pins Lean
`v4.21.0-rc3` and Mathlib commit
`48cebe313b2cc4203ff3f01ccaa171dc6197a528`.

Initial setup:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-lint.txt
.venv/bin/python scripts/bootstrap_lint_tools.py
```

Complete reproduction:

```bash
.venv/bin/python scripts/reproduce.py
```

The gate builds and tests the Lean library, compiles the README witnesses,
checks the axiom surface, replays the exact and binary64 artifacts, exercises
negative controls, regenerates statistics, verifies local documentation, and
applies warning-clean static analysis to the tracked Lean, Python, C++17,
shell, workflow, and JSON surfaces.

It checks every promoted repository claim against its declared local evidence
class. Historical, novelty, patent, freedom-to-operate, and external-review
questions remain explicitly open.

The audited endpoints contain no project-defined axioms, `sorry`, `admit`,
unsafe declarations, or meta-level proof escapes. Their transitive axiom set is
contained in `[propext, Classical.choice, Quot.sound]`: the declared classical,
propositional-extensionality, and quotient foundations inherited from
Lean/Mathlib, not domain assumptions introduced by RNT.

<details>
<summary>Machine-checked public surface used by this README</summary>

```lean
import RNT

#check RNT.presentationAlgEquiv
#check RNT.finrank_responseAlgebra
#check RNT.responseIdeal_isMaximal
#check RNT.responseIdeal_sq_ne_bot
#check RNT.responseIdeal_pow_three_eq_bot
#check RNT.residueEquiv
#check RNT.cotangent_finrank
#check RNT.responseDegree_theta
#check RNT.rntWeight_theta
#check RNT.weightHomology_zero_finrank
#check RNT.weightHomology_one_finrank
#check RNT.weightHomology_two_finrank
#check RNT.weightHomology_three_finrank
#check RNT.ordinaryH_three_finrank
#check RNT.chosenH3_finrank
#check RNT.matrix_perturbed_inverse_formula_two_sided
#check RNT.fullCanary_linear_inverse_fails
#check RNT.Jet2
#check RNT.evalJet2
#check RNT.polynomial_aeval_taylor_order_two
#check RNT.responseTensorPower_finrank
#check RNT.AlgebraLift
#check RNT.cellResponseTensorPower_finrank
#check RNT.occupationCoordinateEquiv
#check RNT.occupationOrbitBasis_mul
#check RNT.binarySector_complement_pairing
#check RNT.starBaseMatrix_posDef
#check RNT.starSolve_spec
#check RNT.starClosedCoefficient_three_table
#check RNT.StarResponse.liftedStarApply_equivariant
#check RNT.StarResponse.liftedStarSolution_fixed
#check RNT.StarResponse.liftedStarMatrix_solution_unique
#check RNT.StarResponse.denseStarCompliance_eq_starCompliance
#check RNT.StarResponse.invariantStarCompliance_eq_starOccupationEvaluator
#check RNT.StarResponse.invariantStarCompliance_eq_radialLift
#check RNT.StarResponse.occupationConvolution_starZ_radial_finite
#check RNT.StarResponse.starResponse_carrier_dimensions
#check RNT.StarResponse.starResponse_carrier_dimensions_eleven
#check RNT.StarResponse.radialOccupationFiberEquiv
#check RNT.RowEquitable
#check RNT.solution_mem_invariants
#check RNT.mulVec_liftAlong
#check RNT.lumped_solve_and_observable
#check RNT.dense_to_occupation_coordinate_ratio_unbounded
#check RNT.dense_to_radial_coordinate_ratio_unbounded
#check RNT.occupation_to_radial_coordinate_ratio_unbounded
#check RNT.StarResponse.liftedStarMatrix_not_fixed_by_local_flip
#check RNT.StarResponse.tensorFlip_liftedStarSolution_one_leaf_not_fixed
#check RNT.Oracle.base_equation
#check RNT.Oracle.first_B0_equation
#check RNT.Oracle.first_B1_equation
#check RNT.Oracle.first_B2_equation
#check RNT.Oracle.mixed_B0_B1_equation
#check RNT.Oracle.mixed_B0_B2_equation
#check RNT.Oracle.mixed_B1_B2_equation
#check RNT.Oracle.x0_unique
#check RNT.Oracle.xB0_unique
#check RNT.Oracle.xB1_unique
#check RNT.Oracle.xB2_unique
#check RNT.Oracle.xB0B1_unique
#check RNT.Oracle.xB0B2_unique
#check RNT.Oracle.xB1B2_unique
#check RNT.Oracle.exactResponseStep_fixed
#check RNT.Oracle.exactResponseStep_ne_self
#check RNT.Oracle.exactResponseFlow_iterate
#check RNT.Oracle.exactResponseFlow_fixed
#check RNT.Oracle.exactResponseEnergy_step
#check RNT.Oracle.exactResponseFlow_tendsto
#check RNT.exactResponseCarrierSystem
#check RNT.oneFactorCascade_eq_zero
```

</details>

Detailed commands and their failure policy live in
[`scripts/reproduce.py`](scripts/reproduce.py).

## Scope

The release establishes three distinct levels of evidence:

| Level | Established here |
|---|---|
| **Machine-checked** | Exact finite response algebra; permutation and radial factorization of the named star center-compliance coefficient function for every finite `n`; exact dimension laws and unbounded coordinate ratios. |
| **Executable validation** | Exact rational small cases, four same-output binary64 implementations for `n = 4..11`, one recorded CPU timing experiment, and the independent 64-site response case. |
| **Research frontier** | Operator bridges for further physical families, accelerator-specific implementations, comparison with external specialized solvers, and independent novelty or patent review. |

The radial values are a sufficient representation of center-compliance
coefficients, with no claim of minimality or reduction of the full equilibrium
to that dimension. Further applications require a proof for their actual
operator, load, and observable.

## Origin, prior art, and research frontier

The earliest examined RNT repository snapshot, dated 21 May 2025, already
contains the program's nilpotent local algebra, tensor powers, sector structure,
binomial weights, lattice, flow, action, cascade, and synthesis architecture.
A later human-directed, AI-assisted investigation reconstructed the tensor and
binomial pattern as a permutation-symmetric response problem, tested the
interpretation against counterexamples, and connected the surviving result to
Lean proofs, exact rational oracles, and independent executable paths.

This release completes the star-response construction within the wider RNT
program. Lattice, action, cascade, and synthesis extensions retain their own
research questions and proof requirements.

Hyper-dual arithmetic, symmetric and multisymmetric invariants,
stars-and-bars counting, equitable quotients, recurrence closure, and Schur/Kron
reduction are established ingredients. Relevant sources include
[Fike–Alonso](https://doi.org/10.2514/6.2011-886),
[Vaccarino](https://doi.org/10.5802/aif.2111), and
[Rydh](https://doi.org/10.5802/aif.2312). The contribution presented here is the
explicit center-compliance
factorization, recurrence, and physical-equilibrium proof described above,
together with its independently implemented evaluation.

The documented search through 2 September 2026 did not identify a publication
containing that full conjunction. This is a bounded search result, not proof of
global absence. The scoped review has not established worldwide novelty,
priority, patentability, or freedom to operate.

The dated search scope and closest-work comparison are in
[`docs/PRIOR_ART.md`](docs/PRIOR_ART.md); the research chronology and evidence
boundary are in [`docs/PROVENANCE.md`](docs/PROVENANCE.md); formal promotion
criteria for lattice, action, cascade, synthesis, graph, optimization, PDE, and
quantum directions are in the
[`Research Program`](docs/RESEARCH_PROGRAM.md).

The research history and immutable evidence snapshots are recorded in those
versioned provenance artifacts.

Contributions are welcome when a proposed extension identifies its operator and
observable, states its evidence class, proves the required bridge, and includes
an independent falsification path. RNT-LIGHT is distributed under the
[Apache License 2.0](LICENSE).
