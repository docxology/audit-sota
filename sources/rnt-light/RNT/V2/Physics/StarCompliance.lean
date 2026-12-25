import RNT.V2.Physics.StarSchur
import RNT.V2.Physics.StarCarrier
import Mathlib.LinearAlgebra.Matrix.PosDef
import Mathlib.Data.Real.StarOrdered
import Mathlib.RingTheory.Nilpotent.Basic

/-!
# Exchangeable star compliance

The spatial carrier has one center and `n` leaves.  The unperturbed matrix is
`I + L` for the unit-weight star graph.  The response algebra assigns one
hyper-dual cell to each leaf; later sections construct the exact lifted
equilibrium and its permutation-invariant compliance.
-/

noncomputable section

open scoped BigOperators Matrix TensorProduct

namespace RNT.V2

/-- Oriented incidence matrix of the unit-weight star. -/
def starIncidence (R : Type*) [CommRing R] (n : ℕ) :
    Matrix (Fin n) (StarNode n) R
  | _, none => 1
  | i, some j => if i = j then -1 else 0

/-- The mass-shifted star matrix `I + L_star`. -/
def starBaseMatrix (R : Type*) [CommRing R] (n : ℕ) :
    Matrix (StarNode n) (StarNode n) R :=
  1 + (starIncidence R n)ᵀ * starIncidence R n

/-- With no leaves, the base star matrix is the one-by-one identity. -/
theorem starBaseMatrix_zero {R : Type*} [CommRing R] :
    starBaseMatrix R 0 = 1 := by
  ext r c
  cases r with
  | none =>
      cases c with
      | none => simp [starBaseMatrix, Matrix.mul_apply]
      | some i => exact Fin.elim0 i
  | some i => exact Fin.elim0 i

theorem starIncidence_mulVec
    {R : Type*} [CommRing R] (n : ℕ) (x : StarNode n → R)
    (i : Fin n) :
    (starIncidence R n *ᵥ x) i = x none - x (some i) := by
  simp [Matrix.mulVec, dotProduct, starIncidence, Fintype.sum_option,
    sub_eq_add_neg]

theorem starIncidence_transpose_mulVec_none
    {R : Type*} [CommRing R] (n : ℕ) (x : Fin n → R) :
    ((starIncidence R n)ᵀ *ᵥ x) none = ∑ i, x i := by
  simp [Matrix.mulVec, dotProduct, starIncidence]

theorem starIncidence_transpose_mulVec_some
    {R : Type*} [CommRing R] (n : ℕ) (x : Fin n → R)
    (j : Fin n) :
    ((starIncidence R n)ᵀ *ᵥ x) (some j) = -x j := by
  simp [Matrix.mulVec, dotProduct, starIncidence]

/-- Center equation of the mass-shifted star matrix. -/
theorem starBaseMatrix_mulVec_none
    {R : Type*} [CommRing R] (n : ℕ) (x : StarNode n → R) :
    (starBaseMatrix R n *ᵥ x) none =
      x none + ∑ i, (x none - x (some i)) := by
  rw [starBaseMatrix, Matrix.add_mulVec]
  simp only [Matrix.one_mulVec, Pi.add_apply]
  rw [← Matrix.mulVec_mulVec x (starIncidence R n)ᵀ
    (starIncidence R n)]
  rw [starIncidence_transpose_mulVec_none]
  simp_rw [starIncidence_mulVec]

/-- Leaf equation of the mass-shifted star matrix. -/
theorem starBaseMatrix_mulVec_some
    {R : Type*} [CommRing R] (n : ℕ) (x : StarNode n → R)
    (i : Fin n) :
    (starBaseMatrix R n *ᵥ x) (some i) =
      2 * x (some i) - x none := by
  rw [starBaseMatrix, Matrix.add_mulVec]
  simp only [Matrix.one_mulVec, Pi.add_apply]
  rw [← Matrix.mulVec_mulVec x (starIncidence R n)ᵀ
    (starIncidence R n)]
  rw [starIncidence_transpose_mulVec_some]
  rw [starIncidence_mulVec]
  ring

/-- The base star matrix is positive definite over the reals. -/
theorem starBaseMatrix_posDef (n : ℕ) :
    Matrix.PosDef (starBaseMatrix ℝ n) := by
  exact Matrix.PosDef.add_posSemidef Matrix.PosDef.one
    (by simpa [starBaseMatrix] using
      Matrix.posSemidef_conjTranspose_mul_self (starIncidence ℝ n))

/-- Center component of the exact solve for an arbitrary rational load. -/
def starSolveCenter (n : ℕ) (b : StarNode n → ℚ) : ℚ :=
  (2 * b none + ∑ i, b (some i)) / (n + 2)

/-- Closed-form inverse action of the rational base star matrix. -/
def starSolve (n : ℕ) (b : StarNode n → ℚ) : StarNode n → ℚ
  | none => starSolveCenter n b
  | some i => (b (some i) + starSolveCenter n b) / 2

theorem starSolve_center_equation (n : ℕ) (b : StarNode n → ℚ) :
    (starBaseMatrix ℚ n *ᵥ starSolve n b) none = b none := by
  rw [starBaseMatrix_mulVec_none]
  change starSolveCenter n b +
    ∑ i, (starSolveCenter n b -
      (b (some i) + starSolveCenter n b) / 2) = b none
  rw [Finset.sum_sub_distrib, Finset.sum_const, ← Finset.sum_div,
    Finset.sum_add_distrib, Finset.sum_const]
  simp only [Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  unfold starSolveCenter
  field_simp [show (n : ℚ) + 2 ≠ 0 by positivity]
  ring

theorem starSolve_leaf_equation (n : ℕ) (b : StarNode n → ℚ)
    (i : Fin n) :
    (starBaseMatrix ℚ n *ᵥ starSolve n b) (some i) = b (some i) := by
  rw [starBaseMatrix_mulVec_some]
  simp [starSolve]
  ring

/-- The closed form is a right inverse for every rational load. -/
theorem starSolve_spec (n : ℕ) (b : StarNode n → ℚ) :
    starBaseMatrix ℚ n *ᵥ starSolve n b = b := by
  funext node
  cases node with
  | none => exact starSolve_center_equation n b
  | some i => exact starSolve_leaf_equation n b i

/-- The base star operator has trivial kernel over the rationals. -/
theorem starBaseMatrix_mulVec_injective (n : ℕ) :
    Function.Injective (starBaseMatrix ℚ n).mulVec := by
  change Function.Injective (starBaseMatrix ℚ n).mulVecLin
  exact (LinearMap.injective_iff_surjective_of_finrank_eq_finrank rfl).2
    fun b => ⟨starSolve n b, starSolve_spec n b⟩

/-- Named linear equivalence certifying exact invertibility of the rational
base star operator. -/
noncomputable def starBaseLinearEquiv (n : ℕ) :
    (StarNode n → ℚ) ≃ₗ[ℚ] (StarNode n → ℚ) :=
  LinearEquiv.ofBijective (starBaseMatrix ℚ n).mulVecLin
    ⟨starBaseMatrix_mulVec_injective n,
      fun b => ⟨starSolve n b, starSolve_spec n b⟩⟩

@[simp] theorem starBaseLinearEquiv_apply (n : ℕ)
    (x : StarNode n → ℚ) :
    starBaseLinearEquiv n x = starBaseMatrix ℚ n *ᵥ x :=
  rfl

/-- Exact uniqueness of the base star solve. -/
theorem starSolve_unique (n : ℕ) (b x : StarNode n → ℚ)
    (hx : starBaseMatrix ℚ n *ᵥ x = b) :
    x = starSolve n b := by
  apply starBaseMatrix_mulVec_injective n
  rw [hx, starSolve_spec]

/-- The unperturbed compliance is exactly `2/(n+2)`. -/
theorem starSolve_load_compliance (n : ℕ) :
    starSolve n (starLoad ℚ n) none = 2 / (n + 2) := by
  simp [starSolve, starSolveCenter, starLoad]

end RNT.V2
