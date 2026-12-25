import RNT.V2.Physics.StarLifted

/-!
# Matrix realization of the lifted star operator

The edge matrices are the rank-one forms
`Bᵢ=(e₀-eᵢ)(e₀-eᵢ)ᵀ`; the leaf matrices are
`Cᵢ=eᵢeᵢᵀ`.  This file proves that their explicit matrix sum acts exactly as
the lifted operator whose equilibrium was certified in `StarLifted`.
-/

noncomputable section

open scoped BigOperators Matrix

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the certified response algebra. -/
local instance starMatrixResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Incidence vector `e₀-eᵢ` of edge `i`. -/
def starEdgeVector (R : Type*) [CommRing R] (n : ℕ) (i : Fin n) :
    StarNode n → R
  | none => 1
  | some j => if j = i then -1 else 0

/-- Rank-one edge perturbation `Bᵢ=(e₀-eᵢ)(e₀-eᵢ)ᵀ`. -/
def starEdgePerturbation (R : Type*) [CommRing R] (n : ℕ) (i : Fin n) :
    Matrix (StarNode n) (StarNode n) R :=
  fun r c => starEdgeVector R n i r * starEdgeVector R n i c

/-- Indicator vector of leaf `i`. -/
def starLeafVector (R : Type*) [CommRing R] (n : ℕ) (i : Fin n) :
    StarNode n → R
  | none => 0
  | some j => if j = i then 1 else 0

/-- Rank-one leaf perturbation `Cᵢ=eᵢeᵢᵀ`. -/
def starLeafPerturbation (R : Type*) [CommRing R] (n : ℕ) (i : Fin n) :
    Matrix (StarNode n) (StarNode n) R :=
  fun r c => starLeafVector R n i r * starLeafVector R n i c

theorem starEdgePerturbation_mulVec_none
    {R : Type*} [CommRing R]
    (n : ℕ) (i : Fin n) (u : StarNode n → R) :
    (starEdgePerturbation R n i *ᵥ u) none = u none - u (some i) := by
  simp [Matrix.mulVec, dotProduct, starEdgePerturbation, starEdgeVector,
    Fintype.sum_option, sub_eq_add_neg]

theorem starEdgePerturbation_mulVec_some
    {R : Type*} [CommRing R]
    (n : ℕ) (i j : Fin n) (u : StarNode n → R) :
    (starEdgePerturbation R n i *ᵥ u) (some j) =
      if j = i then u (some i) - u none else 0 := by
  by_cases h : j = i
  · subst j
    simp [Matrix.mulVec, dotProduct, starEdgePerturbation, starEdgeVector,
      Fintype.sum_option, sub_eq_add_neg]
  · simp [Matrix.mulVec, dotProduct, starEdgePerturbation, starEdgeVector,
      Fintype.sum_option, h]

theorem starLeafPerturbation_mulVec_none
    {R : Type*} [CommRing R]
    (n : ℕ) (i : Fin n) (u : StarNode n → R) :
    (starLeafPerturbation R n i *ᵥ u) none = 0 := by
  simp [Matrix.mulVec, dotProduct, starLeafPerturbation, starLeafVector]

theorem starLeafPerturbation_mulVec_some
    {R : Type*} [CommRing R]
    (n : ℕ) (i j : Fin n) (u : StarNode n → R) :
    (starLeafPerturbation R n i *ᵥ u) (some j) =
      if j = i then u (some i) else 0 := by
  by_cases h : j = i
  · subst j
    simp [Matrix.mulVec, dotProduct, starLeafPerturbation, starLeafVector,
      Fintype.sum_option]
  · simp [Matrix.mulVec, dotProduct, starLeafPerturbation, starLeafVector,
      Fintype.sum_option, h]

/-- Explicit response-valued matrix
`I + Σᵢ(1+xᵢ)Bᵢ + ΣᵢyᵢCᵢ`. -/
noncomputable def liftedStarMatrix (n : ℕ) :
    Matrix (StarNode n) (StarNode n) (CellResponseTensorPower n) :=
  1 + ∑ i, localEdgeWeight i •
      starEdgePerturbation (CellResponseTensorPower n) n i +
    ∑ i, localY i •
      starLeafPerturbation (CellResponseTensorPower n) n i

private theorem sum_smul_mulVec
    {R : Type*} [CommRing R] {ι m : Type*} [Fintype ι] [Fintype m]
    (a : ι → R) (A : ι → Matrix m m R) (u : m → R) :
    (∑ i, a i • A i) *ᵥ u = ∑ i, a i • (A i *ᵥ u) := by
  change (Matrix.mulVec.addMonoidHomLeft u) (∑ i, a i • A i) = _
  rw [map_sum]
  apply Finset.sum_congr rfl
  intro i _
  exact Matrix.smul_mulVec_assoc (a i) (A i) u

/-- The matrix realization and equation-level lifted operator coincide on
every state. -/
theorem liftedStarMatrix_mulVec (n : ℕ) (u : LiftedStarState n) :
    liftedStarMatrix n *ᵥ u = liftedStarApply n u := by
  unfold liftedStarMatrix
  rw [Matrix.add_mulVec, Matrix.add_mulVec, Matrix.one_mulVec,
    sum_smul_mulVec, sum_smul_mulVec]
  funext node
  cases node with
  | none =>
      simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
        starEdgePerturbation_mulVec_none,
        starLeafPerturbation_mulVec_none, mul_zero,
        Finset.sum_const_zero, add_zero]
      rfl
  | some j =>
      simp only [Pi.add_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul,
        starEdgePerturbation_mulVec_some,
        starLeafPerturbation_mulVec_some]
      simp [liftedStarApply, localMassWeight, localEdgeWeight, eq_comm]
      ring

/-- Matrix equation for the exact lifted equilibrium. -/
theorem liftedStarMatrix_solution (n : ℕ) :
    liftedStarMatrix n *ᵥ liftedStarSolution n = starLoad _ n := by
  rw [liftedStarMatrix_mulVec, liftedStarSolution_spec]

/-- Matrix-level uniqueness of the exact lifted equilibrium. -/
theorem liftedStarMatrix_solution_unique (n : ℕ) (u : LiftedStarState n) :
    liftedStarMatrix n *ᵥ u = starLoad _ n ↔ u = liftedStarSolution n := by
  rw [liftedStarMatrix_mulVec]
  exact liftedStarSolution_unique n u

end RNT.V2.StarResponse
