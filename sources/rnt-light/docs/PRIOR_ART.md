# Scoped prior-art map: star center-compliance reduction

**Search date:** 2026-09-02

**Claim status:** `Research frontier`

This document records a scoped literature and patent-index search. It is not
proof that no earlier result exists, and it is not a legal opinion on novelty,
priority, patentability, or freedom to operate. “Not identified” below means
only “not identified in the sources and indexes listed here, using the recorded
queries, through the stated search date.”

## Exact claim under review

For the explicitly defined exchangeable edge/ground-perturbed star with unit
center load over

\[
B_4=\mathbb C[x,y]/(x^2,y^2),
\]

the claim under review is the conjunction that:

1. the dense tensor carrier has dimension \(4^n\);
2. its factor-permutation invariant carrier has occupation dimension
   \(\binom{n+3}{3}\);
3. the coefficients of the named **center-compliance observable** factor
   through the two integers
   \[
   0\leq \mathrm{mixed}\leq \mathrm{active}\leq n,
   \]
   giving \(\binom{n+2}{2}\) radial values;
4. the Schur-center multiplication recurrence closes on those two indices;
5. the physical center compliance, the occupation evaluator, and the radial
   evaluator are connected by Lean-checked coefficientwise theorems; and
6. a separately coded executable realization reproduces the declared output
   under its versioned validation contract.

The notation

\[
4^n\;\longrightarrow\;\binom{n+3}{3}\;\longrightarrow\;\binom{n+2}{2}
\]

is a dimension and observable-factorization ledger. It is **not** a claim that
the full dense carrier, the full lifted operator, or the full equilibrium is
linearly equivalent to a \(\binom{n+2}{2}\)-dimensional space.

At \(n=11\), the corresponding counts are

\[
4{,}194{,}304\;\longrightarrow\;364\;\longrightarrow\;78.
\]

The number 78 is not claimed to be minimal.

## Known ingredients versus project-specific conjunction

| Ingredient | Prior-art status | RNT-LIGHT-specific content |
|---|---|---|
| Hyper-dual arithmetic and exact first/mixed-second derivative propagation | Established | Use of the particular \(B_4\) response algebra inside the named star construction |
| Symmetric tensors, multisymmetric invariants, orbit sums, and occupation counts | Classical/established | Lean bridge from the concrete star compliance to the chosen occupation coordinates |
| \(\binom{n+d-1}{d-1}\) stars-and-bars count | Classical | Its use in the exact dimension ledger for the named four-state response carrier |
| Fixed algebras under factor permutations and local category fusion | Established in generalized Hamming/association-scheme settings | Nilpotent \(B_4\) Schur-center inverse rather than a semisimple Bose–Mesner algebra |
| Triangular bivariate recurrence closure | Established in bivariate association schemes | The concrete `(active,mixed)` coefficients of the named center compliance |
| Invariant-solution descent for an injective equivariant system | Standard linear representation theory | Instantiation for the declared star matrix and invariant center load |
| Row-equitable quotient/intertwining | Standard equitable-partition/lumpability principle | Exact recurrence and observable bridge for the declared statistic |
| Schur complement/Kron reduction of networks | Classical | The explicit nilpotent Schur-center element and its coefficientwise inverse |
| Formalization of hyper-dual arithmetic | Previously done in Isabelle | The present Lean formalization of the named star observable and reduction |
| Executable coefficient evaluation | General computational practice | Source-bound four-path realization and exact/star-specific validation artifact |

No novelty claim is assigned to any ingredient in the middle column.

## Closest primary sources

| Source | Closest result | Material overlap | Decisive difference |
|---|---|---|---|
| F. Vaccarino, [*The ring of multisymmetric functions*](https://doi.org/10.5802/aif.2111), 2005 | Multisymmetric orbit-sum structure and multiplication | Permutation invariants and occupation-like indexing | No star operator, Schur compliance, two-index radial factorization, or formal/executable conjunction |
| D. Rydh, [*A minimal set of generators for the ring of multisymmetric functions*](https://doi.org/10.5802/aif.2312), 2007 | Minimal algebra generators for multisymmetric functions | Symmetric tensor invariants | “Minimal generators” is not minimal sufficient output coordinates; it does not establish 78-state minimality |
| C. Godsil, [*Generalized Hamming schemes*](https://arxiv.org/abs/1011.1044), 2010 | Theorem 3.1/Corollary 3.2 fixed algebras, Equation 4.1 occupation counts, and the \(D_4\to C_4\) category fusion | Closest structural analogue to permutation occupation and four-to-three local-category fusion | Semisimple association schemes, not the nilpotent \(B_4\) star Schur inverse or physical center compliance |
| W. Godsil and W. Martin, [*Quotients of association schemes*](https://doi.org/10.1016/0097-3165%2895%2990050-0), 1995 | Equitable partitions and quotients for matrix algebras | Exact matrix/quotient intertwining | No RNT response algebra or star-specific radial statistic |
| P.-A. Bernard et al., [*Bivariate P-polynomial association schemes*](https://doi.org/10.5802/alco.344), 2024 | Triangular bivariate symmetrization and recurrence closure, especially Equations 35–39 | Closest published recurrence architecture to a \(\binom{n+2}{2}\) two-index carrier | Different semisimple algebra, intersection parameters, and observable |
| P. Buchholz, [*Exact and ordinary lumpability in finite Markov chains*](https://doi.org/10.2307/3215235), 1994 | Distinguishes exact, ordinary, and near lumpability | Terminology and aggregation boundary | The RNT theorem is a row-equitable matrix identity, not a claim to Buchholz’s “exact lumpability” |
| F. Dörfler and F. Bullo, [*Kron Reduction of Graphs with Applications to Electrical Networks*](https://arxiv.org/abs/1102.2950), 2011/2013 | Network elimination by Schur complement | Physical/network reduction mechanism | No hyper-dual occupation or `(active,mixed)` closure |
| J. Fike and J. Alonso, [*The Development of Hyper-Dual Numbers for Exact Second-Derivative Calculations*](https://doi.org/10.2514/6.2011-886), 2011 | Hyper-dual automatic differentiation | The local nilpotent arithmetic | No tensor-invariant or star-compliance theorem |
| F. Smola and J. Fleuriot, [*Hyperdual Numbers and Forward Differentiation*](https://isa-afp.org/entries/Hyperdual.html), 2021 | Isabelle formalization of hyper-dual arithmetic and differentiation | Formal verification of hyper-duals | Formalization alone cannot support a first-formalization claim |
| Y. Li, L. Sun, C. Bu, [*Quadratic form estimations for Hessian matrices of resistance distance and Kirchhoff index of positive-weighted graphs*](https://arxiv.org/abs/2603.04963), 2026 | Hyper-dual graph weights, generalized inverses, resistance distance, and Kirchhoff-index Hessians | Closest located conjunction of hyper-duals with graph inverse/response observables | No factor-permutation occupation algebra, `(active,mixed)` factorization, named star Schur recurrence, or Lean realization |
| Y. Watanabe, [*Terwilliger Algebra of the Ordered Hamming Scheme*](https://arxiv.org/abs/2407.06550), 2024 | Symmetric-tensor descriptions in the Hamming/Terwilliger branch | Further evidence that symmetric tensor operator algebras are established | No nilpotent star center-compliance factorization |

The closest structural predecessors are Godsil for fixed occupation algebras and
local-category fusion, and Bernard et al. for triangular bivariate recurrence.
Li–Sun–Bu is the strongest located warning against any claim that hyper-dual
network inverses or resistance observables are themselves new. No single source
in the searched set was found to contain the full named-star,
center-observable, Lean, and executable conjunction. This is a scoped search
result, not an absence theorem.

## Dated query ledger

All searches below were run on 2026-09-02.

| Route | Queries |
|---|---|
| Multisymmetric invariants | `"Rydh multisymmetric functions minimal generators primary paper DOI"`; `"Vaccarino multisymmetric orbit sums multiplication"` |
| Hamming/fusion/Terwilliger | `"Generalized Hamming schemes fixed algebra fusion"`; `"Terwilliger algebra generalized Hamming scheme bivariate"`; `"Johnson scheme bivariate P-polynomial closure"` |
| Bivariate closure | `"Bivariate P-polynomial association schemes symmetrization"`; `"equations (37) bivariate P-polynomial"` |
| Quotients/lumpability | `"Quotients of association schemes equitable partitions"`; `"Buchholz exact ordinary lumpability finite Markov chains DOI"` |
| Schur/Kron | `"Kron reduction Schur complement electrical networks Dörfler Bullo"` |
| Hyper-dual/formal | `"Fike Alonso hyper-dual exact second derivative"`; `"Isabelle hyperdual formalization"`; `"hyper-dual graph Laplacian inverse resistance distance"` |
| Exact conjunction | `"active" "mixed" "star network" "Schur complement" hyper-dual`; `"hyper-dual" "Kron reduction" tensor`; `"multisymmetric" "star network" compliance`; `"formalized" Lean "Kron reduction" "Schur complement"` |
| Patent web index | `site:patents.google.com/patent "hyper-dual" "Schur complement"`; `site:patents.google.com/patent "multisymmetric" "star network" compliance`; `site:patents.google.com/patent "active" "mixed" "hyper-dual" tensor` |

The exact-conjunction and patent-index queries did not surface an exact-looking
match in the inspected results. Irrelevant or partial keyword matches are not
evidence that no patent or publication exists.

## Backward and forward citation observations

- Vaccarino explicitly places multisymmetric functions in a nineteenth-century
  line of work; Rydh cites Vaccarino and states that characteristic-zero
  minimal generators were already classical.
- Godsil attributes generalized Hamming extensions to Delsarte and says the
  symmetrized \(\mathbb Z_4\) identity is probably best attributed to Klemm.
- Bernard et al. continue the established association-scheme and Delsarte
  lineage rather than introducing occupation symmetrization from nothing.
- The Terwilliger/Hamming literature contains symmetric-tensor and block
  reduction results that remain an active source of potential closer prior art.
- The 2026 Li–Sun–Bu preprint is too recent for a mature forward-citation record.
- No authenticated Scopus, Web of Science, MathSciNet, or zbMATH
  forward-citation traversal was performed. Forward-citation coverage therefore
  remains open.

## Database and patent availability

- Full text was accessible for the AIF/Numdam, arXiv, Algebraic Combinatorics,
  and Archive of Formal Proofs records.
- The Cambridge page for Buchholz and the ScienceDirect page for Godsil–Martin
  exposed bibliographic data or abstracts; full subscription text was not
  systematically reviewed.
- MathSciNet and zbMATH identifiers or links were visible on publisher pages,
  but no authenticated systematic search of either database was performed.
- Scopus, Web of Science, ACM Digital Library, IEEE Xplore, AIAA, and ASME were
  not systematically searched through authenticated subscriptions.
- Google Patents was checked only through scoped web-index queries. This is not
  a patent search or freedom-to-operate analysis.
- Espacenet was not accessed.

Accordingly, the manifest’s subscription-database and patent-search gate must
remain open.

## Theorem-to-artifact binding

The all-\(n\) mathematical claim is bound to Lean, principally through:

- `starResponse_carrier_dimensions`;
- `invariantStarCompliance_eq_radialLift`;
- `occupationConvolution_starZ_radial_finite`;
- `starResponse_carrier_dimensions_eleven`;
- `radialOccupationFiberEquiv`;
- `tensorFlip_radialTensor`;
- `closedRadialTensor_eq_starCompliance`;
- `tensorFlip_liftedStarSolution_one_leaf_not_fixed`;
- `dense_to_occupation_coordinate_ratio_unbounded`;
- `dense_to_radial_coordinate_ratio_unbounded`;
- `occupation_to_radial_coordinate_ratio_unbounded`.

The versioned executable artifact is a finite observation: it covers the declared
finite `n` range and materializes the common occupation-ordered output. It does
not establish the all-\(n\) theorem, radial minimality, full-operator reduction,
or an all-\(n\) runtime or memory law.

The local `x/y` flip fixes the Schur-center perturbation and radial center
compliance. It does not fix the full lifted physical matrix or the full lifted
equilibrium and must not be advertised as a symmetry of either object.

## Automatic downscope rules

1. If two occupations with the same `(active,mixed)` state have unequal named
   center-compliance coefficients, retract the radial factorization.
2. If multiplication by the declared Schur-center perturbation does not preserve
   the radial pullback, retract the finite radial recurrence claim.
3. If an earlier source implies the same named-star center-compliance
   factorization or an equivalent two-statistic recurrence, remove all
   novelty/first language and use only “Lean-verified specialization and
   reproducible implementation.”
4. If only generic permutation invariance, stars-and-bars, equitable quotient,
   Schur reduction, or hyper-dual arithmetic is established, attribute that
   ingredient to prior art and make no novelty claim for it.
5. If a smaller sufficient statistic is found, retain the 78-coordinate
   construction but prohibit “minimal,” “optimal,” or “irreducible.”
6. If wording attributes local-flip equivariance to the full lifted operator or
   equilibrium, replace it with “factor-permutation-equivariant operator and
   local-flip-invariant Schur-center observable.”
7. If the executable output is not independently identical under the declared
   contract, remove the executable-realization clause.
8. If a timing claim is compared only with the dense recurrence, state only
   that comparison. The failed strongest-structured-baseline gate prohibits a
   10,000-fold runtime claim for the named star.
9. While any subscription-database, patent, or independent external-review item
   remains open, retain status `Research frontier` and make no novelty, priority,
   patentability, or freedom-to-operate claim. Closing those items removes only
   this gate and does not itself establish any such conclusion.

## Admissible public wording

After the theorem and evidence snapshot pass the release gate, the strongest
presently supportable wording is:

> For one explicitly defined exchangeable edge/ground-perturbed star with unit
> center load, RNT-LIGHT machine-checks in Lean that the exact
> \(B_4^{\otimes n}\) center-compliance coefficient function factors through
> two integer counts, `(active,mixed)`. Its exact coordinate ledger is
> \(4^n\), \(\binom{n+3}{3}\), and \(\binom{n+2}{2}\); at \(n=11\) these
> counts are 4,194,304, 364, and 78. The corresponding coordinate-count ratios
> are unbounded with \(n\).

It must be accompanied by:

> This is a model- and observable-specific exact coordinate theorem. It is not
> a 78-dimensional reduction of the full lifted operator or full equilibrium,
> not a minimality theorem, not a universal star-network theorem, and not an
> all-\(n\) wall-time, memory, or acceleration claim. A scoped search dated
> 2026-09-02 did not identify the full named-star/Lean/executable conjunction;
> novelty, priority, patentability, and freedom to operate remain open.
