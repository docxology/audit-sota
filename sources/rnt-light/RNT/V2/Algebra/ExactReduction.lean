import Mathlib.RepresentationTheory.Invariants
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Matrix.Mul

/-!
# Exact equivariant solve descent and finite row-equitable reduction

This file packages two classical reduction principles in a form reusable by
RNT operators.  An injective equivariant linear system with invariant right
hand side has an invariant solution.  Separately, a matrix whose row sums over
the fibres of a statistic are constant on those fibres acts exactly on the
smaller coordinate space.  We call that hypothesis `RowEquitable`; this avoids
identifying it with any author-specific definition of “exact lumpability”.

The statements are infrastructure, not novelty claims.  Their purpose is to
make every hypothesis of the later star specialization explicit and
machine-checkable.
-/

open scoped BigOperators

namespace RNT.V2

/-- An injective equivariant operator cannot have a non-invariant solution to
an invariant right-hand side. -/
theorem solution_mem_invariants
    {k G V : Type*} [CommSemiring k] [Group G]
    [AddCommMonoid V] [Module k V]
    (ρ : Representation k G V)
    (A : V →ₗ[k] V)
    (hA : ∀ g, A.comp (ρ g) = (ρ g).comp A)
    {b x : V}
    (hb : b ∈ Representation.invariants ρ)
    (hx : A x = b)
    (hinj : Function.Injective A) :
    x ∈ Representation.invariants ρ := by
  rw [Representation.mem_invariants] at hb ⊢
  intro g
  apply hinj
  calc
    A (ρ g x) = ρ g (A x) := by
      have hAg := congrArg (fun f : V →ₗ[k] V => f x) (hA g)
      simpa [LinearMap.comp_apply] using hAg
    _ = ρ g b := by rw [hx]
    _ = b := hb g
    _ = A x := hx.symm

/-- The finite fibre of a statistic `q` over a reduced state. -/
def rowFiber
    {ι κ : Type*} [Fintype ι] [DecidableEq κ]
    (q : ι → κ) (k : κ) : Finset ι :=
  Finset.univ.filter (fun i => q i = k)

/-- Pull a reduced coordinate vector back along a statistic. -/
def liftAlong
    {ι κ R : Type*} (q : ι → κ) (F : κ → R) : ι → R :=
  fun i => F (q i)

/-- Pullback along a statistic, as a linear map. -/
def liftAlongLinear
    {ι κ R : Type*} [Semiring R]
    (q : ι → κ) : (κ → R) →ₗ[R] (ι → R) where
  toFun := liftAlong q
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- A chosen representative of every reduced state makes pullback injective. -/
theorem liftAlong_injective
    {ι κ R : Type*}
    (q : ι → κ) (rep : κ → ι) (hrep : ∀ k, q (rep k) = k) :
    Function.Injective (liftAlong q : (κ → R) → ι → R) := by
  intro F H h
  funext k
  have hk := congrFun h (rep k)
  simpa [liftAlong, hrep] using hk

/-- Sum one matrix row over a fibre of the reduced statistic. -/
def rowFiberSum
    {ι κ R : Type*} [Fintype ι] [DecidableEq κ] [AddCommMonoid R]
    (A : Matrix ι ι R) (q : ι → κ) (i : ι) (k : κ) : R :=
  ∑ j ∈ rowFiber q k, A i j

/-- Row-equitability: every row-fibre sum depends only on the reduced state of
the row index.  For stochastic matrices this is the familiar ordinary/strong
lumpability condition; no claim about Buchholz's distinct “exact lumpability”
terminology is intended. -/
def RowEquitable
    {ι κ R : Type*} [Fintype ι] [DecidableEq κ] [AddCommMonoid R]
    (A : Matrix ι ι R) (q : ι → κ) : Prop :=
  ∀ ⦃i₁ i₂ : ι⦄, q i₁ = q i₂ →
    ∀ k : κ, rowFiberSum A q i₁ k = rowFiberSum A q i₂ k

/-- The matrix induced on reduced states by a row-equitable matrix. -/
def lumpedMatrix
    {ι κ R : Type*} [Fintype ι] [DecidableEq κ]
    [AddCommMonoid R]
    (A : Matrix ι ι R) (q : ι → κ) (rep : κ → ι) : Matrix κ κ R :=
  fun k l => rowFiberSum A q (rep k) l

/-- Exact commuting square for finite matrix multiplication and pullback along
a lumpable statistic. -/
theorem mulVec_liftAlong
    {ι κ R : Type*} [Fintype ι]
    [Fintype κ] [DecidableEq κ] [CommSemiring R]
    (A : Matrix ι ι R) (q : ι → κ) (rep : κ → ι)
    (hrep : ∀ k, q (rep k) = k)
    (hA : RowEquitable A q)
    (F : κ → R) :
    Matrix.mulVec A (liftAlong q F) =
      liftAlong q (Matrix.mulVec (lumpedMatrix A q rep) F) := by
  ext i
  calc
    (Matrix.mulVec A (liftAlong q F)) i = ∑ j, A i j * F (q j) := by
      simp [Matrix.mulVec, dotProduct, liftAlong]
    _ = ∑ l, ∑ j ∈ rowFiber q l, A i j * F l := by
      symm
      calc
        ∑ l, ∑ j ∈ rowFiber q l, A i j * F l
            = ∑ l, ∑ j ∈ rowFiber q l, A i j * F (q j) := by
                apply Finset.sum_congr rfl
                intro l hl
                apply Finset.sum_congr rfl
                intro j hj
                have hq : q j = l := (Finset.mem_filter.mp hj).2
                simp [rowFiber, hq]
        _ = ∑ j, A i j * F (q j) := by
              simpa [rowFiber] using
                (Finset.sum_fiberwise
                  (s := (Finset.univ : Finset ι))
                  (g := q)
                  (f := fun j : ι => A i j * F (q j)))
    _ = ∑ l, rowFiberSum A q i l * F l := by
      apply Finset.sum_congr rfl
      intro l hl
      simp [rowFiberSum, rowFiber, Finset.sum_mul]
    _ = ∑ l, rowFiberSum A q (rep (q i)) l * F l := by
      apply Finset.sum_congr rfl
      intro l hl
      rw [hA (by simpa using (hrep (q i)).symm) l]
    _ = (Matrix.mulVec (lumpedMatrix A q rep) F) (q i) := by
      simp [lumpedMatrix, Matrix.mulVec, dotProduct, rowFiberSum]

/-- A reduced equation is equivalent to its lifted full equation when every
reduced state has the chosen representative. -/
theorem mulVec_liftAlong_iff
    {ι κ R : Type*} [Fintype ι]
    [Fintype κ] [DecidableEq κ] [CommSemiring R]
    (A : Matrix ι ι R) (q : ι → κ) (rep : κ → ι)
    (hrep : ∀ k, q (rep k) = k)
    (hA : RowEquitable A q)
    (F B : κ → R) :
    Matrix.mulVec A (liftAlong q F) = liftAlong q B ↔
      Matrix.mulVec (lumpedMatrix A q rep) F = B := by
  rw [mulVec_liftAlong A q rep hrep hA F]
  constructor
  · intro h
    exact liftAlong_injective q rep hrep h
  · intro h
    rw [h]

/-- Exact solve and a compatible observable descend together. -/
theorem lumped_solve_and_observable
    {ι κ R S : Type*} [Fintype ι]
    [Fintype κ] [DecidableEq κ] [CommSemiring R]
    [AddCommMonoid S] [Module R S]
    (A : Matrix ι ι R) (q : ι → κ) (rep : κ → ι)
    (hrep : ∀ k, q (rep k) = k)
    (hA : RowEquitable A q)
    (fullObservable : (ι → R) →ₗ[R] S)
    (reducedObservable : (κ → R) →ₗ[R] S)
    (hObservable : ∀ F, fullObservable (liftAlong q F) = reducedObservable F)
    (F B : κ → R)
    (hsolve : Matrix.mulVec (lumpedMatrix A q rep) F = B) :
    Matrix.mulVec A (liftAlong q F) = liftAlong q B ∧
      fullObservable (liftAlong q F) = reducedObservable F := by
  exact ⟨(mulVec_liftAlong_iff A q rep hrep hA F B).2 hsolve,
    hObservable F⟩

end RNT.V2
