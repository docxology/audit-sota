import RNT.V2.Physics.StarCompliance
import RNT.V2.Physics.StarMatrix

/-!
# Bridge from the base star matrix to the lifted response matrix

The matrix `I + L_star` is identified with the sum of the rank-one edge
forms.  The lifted matrix is then proved to be exactly
`H₀ + Σᵢ xᵢBᵢ + Σᵢ yᵢCᵢ`.
-/

noncomputable section

open scoped BigOperators Matrix

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the certified response algebra. -/
local instance starMatrixBridgeResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- The unperturbed `I+L_star` matrix is the identity plus the sum of all
rank-one edge forms. -/
theorem starBaseMatrix_eq_edge_sum {R : Type*} [CommRing R] (n : ℕ) :
    starBaseMatrix R n =
      1 + ∑ i, starEdgePerturbation R n i := by
  ext r c
  simp only [starBaseMatrix, Matrix.add_apply, Matrix.one_apply,
    Matrix.mul_apply, Matrix.transpose_apply, Finset.sum_apply]
  congr 1
  rw [Finset.sum_apply, Finset.sum_apply]
  change (∑ x, starIncidence R n x r * starIncidence R n x c) =
    ∑ i, starEdgePerturbation R n i r c
  apply Finset.sum_congr rfl
  intro i _
  cases r with
  | none =>
      cases c with
      | none => rfl
      | some j =>
          simp [starIncidence, starEdgePerturbation, starEdgeVector, eq_comm]
  | some j =>
      cases c with
      | none =>
          simp [starIncidence, starEdgePerturbation, starEdgeVector, eq_comm]
      | some k =>
          by_cases hji : j = i
          · subst j
            by_cases hki : k = i
            · subst k
              simp [starIncidence, starEdgePerturbation, starEdgeVector]
            · have hik : i ≠ k := by
                intro hik
                exact hki hik.symm
              simp [starIncidence, starEdgePerturbation, starEdgeVector,
                hki, hik]
          · have hij : i ≠ j := by
              intro hij
              exact hji hij.symm
            by_cases hki : k = i
            · subst k
              simp [starIncidence, starEdgePerturbation, starEdgeVector,
                hji, hij]
            · have hik : i ≠ k := by
                intro hik
                exact hki hik.symm
              simp [starIncidence, starEdgePerturbation, starEdgeVector,
                hji, hki, hij, hik]

set_option synthInstance.maxHeartbeats 200000 in
-- Tensor-power instance synthesis needs a larger local search budget.
set_option maxHeartbeats 1000000 in
-- Matrix decomposition normalization needs a larger local tactic budget.
/-- Exact perturbative decomposition of the response-valued matrix. -/
theorem liftedStarMatrix_decomposition (n : ℕ) :
    liftedStarMatrix n =
      starBaseMatrix (CellResponseTensorPower n) n +
        ∑ i, localX i •
          starEdgePerturbation (CellResponseTensorPower n) n i +
        ∑ i, localY i •
          starLeafPerturbation (CellResponseTensorPower n) n i := by
  rw [starBaseMatrix_eq_edge_sum]
  unfold liftedStarMatrix localEdgeWeight
  have hterm (i : Fin n) :
      ((1 : CellResponseTensorPower n) + localX i) •
          starEdgePerturbation (CellResponseTensorPower n) n i =
        starEdgePerturbation (CellResponseTensorPower n) n i +
          localX i • starEdgePerturbation (CellResponseTensorPower n) n i := by
    rw [add_smul, one_smul]
  rw [show
      (∑ i, ((1 : CellResponseTensorPower n) + localX i) •
        starEdgePerturbation (CellResponseTensorPower n) n i) =
      ∑ i, (starEdgePerturbation (CellResponseTensorPower n) n i +
        localX i • starEdgePerturbation (CellResponseTensorPower n) n i) by
          apply Finset.sum_congr rfl
          intro i _
          exact hterm i]
  rw [Finset.sum_add_distrib]
  abel

end RNT.V2.StarResponse
