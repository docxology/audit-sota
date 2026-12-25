import RNT.V2.Physics.StarCarrier
import RNT.V2.Physics.StarDenseCompliance
import RNT.V2.Physics.StarResponseIdentities

/-!
# Lifted star equilibrium

This module connects the certified response algebra to an explicit physical
operator.  It proves that the Schur compliance is the center component of the
unique equilibrium for the named edge-and-ground perturbed star.
-/

noncomputable section

open scoped BigOperators Matrix

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the certified response algebra. -/
local instance starLiftedResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Embed a complex scalar into the genuine cell tensor algebra. -/
noncomputable def responseScalar {n : ℕ} (z : ℂ) :
    CellResponseTensorPower n :=
  algebraMap ℂ (CellResponseTensorPower n) z

/-- Perturbed stiffness of edge `i`. -/
noncomputable def localEdgeWeight {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  1 + localX i

/-- Perturbed ground/mass coefficient at leaf `i`. -/
noncomputable def localMassWeight {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  1 + localY i

/-- Leaf diagonal after collecting edge and ground contributions. -/
noncomputable def localLeafDenominator {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  localEdgeWeight i + localMassWeight i

/-- Explicit inverse of `2+xᵢ+yᵢ`. -/
noncomputable def localLeafDenominatorInverse {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  responseScalar (1 / 2) - responseScalar (1 / 4) * localX i -
    responseScalar (1 / 4) * localY i + responseScalar (1 / 4) * localXY i

/-- Exact leaf-to-center ratio after local elimination. -/
noncomputable def localLeafRatio {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  responseScalar (1 / 2) + responseScalar (1 / 4) * localX i -
    responseScalar (1 / 4) * localY i

theorem localLeafDenominator_mul_inverse {n : ℕ} (i : Fin n) :
    localLeafDenominator i * localLeafDenominatorInverse i = 1 := by
  unfold localLeafDenominator localLeafDenominatorInverse
  unfold localEdgeWeight localMassWeight responseScalar
  exact denominatorInverseIdentity (localX i) (localY i) (localXY i)
    (localX_sq i) (localY_sq i) (localX_mul_localY i)
    (localXY_mul_localX i) (localXY_mul_localY i)

theorem localEdge_mul_denominatorInverse {n : ℕ} (i : Fin n) :
    localEdgeWeight i * localLeafDenominatorInverse i = localLeafRatio i := by
  unfold localEdgeWeight localLeafDenominatorInverse localLeafRatio responseScalar
  exact leafRatioIdentity (localX i) (localY i) (localXY i)
    (localX_sq i) (localX_mul_localY i)
    (by rw [mul_comm, localXY_mul_localX])

theorem localLeafDenominator_mul_ratio {n : ℕ} (i : Fin n) :
    localLeafDenominator i * localLeafRatio i = localEdgeWeight i := by
  rw [← localEdge_mul_denominatorInverse]
  calc
    localLeafDenominator i *
        (localEdgeWeight i * localLeafDenominatorInverse i) =
      localEdgeWeight i *
        (localLeafDenominator i * localLeafDenominatorInverse i) := by ring
    _ = localEdgeWeight i := by
      rw [localLeafDenominator_mul_inverse, mul_one]

/-- Edge stiffness remaining in the center equation after eliminating leaf
`i`. -/
noncomputable def localSchurContribution {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  localEdgeWeight i * (1 - localLeafRatio i)

theorem localSchurContribution_eq {n : ℕ} (i : Fin n) :
    localSchurContribution i =
      responseScalar (1 / 2) + branchPerturb i := by
  unfold localSchurContribution localEdgeWeight localLeafRatio
  unfold branchPerturb responseScalar
  exact branchEliminationIdentity (localX i) (localY i) (localXY i)
    (localX_sq i) (localX_mul_localY i)

/-- Eliminating all leaves reconstructs exactly the independently defined
Schur element. -/
theorem starSchur_eq_edge_sum (n : ℕ) :
    starSchur n = 1 + ∑ i, localSchurContribution i := by
  rw [starSchur, starSchurScalar, starPerturbSum]
  simp_rw [localSchurContribution_eq]
  rw [Finset.sum_add_distrib, Finset.sum_const]
  simp only [Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  unfold responseScalar
  have hs :
      (1 : ℂ) + (n : ℂ) * (1 / 2) = (((n + 2 : ℕ) : ℂ) / 2) := by
    push_cast
    ring
  have hm :
      (1 : CellResponseTensorPower n) +
          algebraMap ℂ (CellResponseTensorPower n) ((n : ℂ) * (1 / 2)) =
        algebraMap ℂ (CellResponseTensorPower n) (((n + 2 : ℕ) : ℂ) / 2) := by
    rw [show (1 : CellResponseTensorPower n) =
      algebraMap ℂ (CellResponseTensorPower n) 1 by rw [map_one],
      ← map_add, hs]
  rw [show (n : CellResponseTensorPower n) *
      algebraMap ℂ (CellResponseTensorPower n) (1 / 2) =
      algebraMap ℂ (CellResponseTensorPower n) ((n : ℂ) * (1 / 2)) by
    rw [← map_natCast (algebraMap ℂ (CellResponseTensorPower n)) n,
      ← map_mul]]
  calc
    algebraMap ℂ (CellResponseTensorPower n) (((n + 2 : ℕ) : ℂ) / 2) +
        ∑ x, branchPerturb x =
      ((1 : CellResponseTensorPower n) +
        algebraMap ℂ (CellResponseTensorPower n) ((n : ℂ) * (1 / 2))) +
        ∑ x, branchPerturb x := by rw [hm]
    _ = 1 +
        (algebraMap ℂ (CellResponseTensorPower n) ((n : ℂ) * (1 / 2)) +
          ∑ x, branchPerturb x) := by ring

/-- Star state with coefficients in the genuine response tensor. -/
abbrev LiftedStarState (n : ℕ) :=
  StarNode n → CellResponseTensorPower n

/-- Exact lifted star operator in edge-plus-ground form. -/
noncomputable def liftedStarApply (n : ℕ) (u : LiftedStarState n) :
    LiftedStarState n
  | none => u none +
      ∑ i, localEdgeWeight i * (u none - u (some i))
  | some i =>
      localMassWeight i * u (some i) +
        localEdgeWeight i * (u (some i) - u none)

/-- Exact lifted equilibrium reconstructed from the canonical compliance. -/
noncomputable def liftedStarSolution (n : ℕ) : LiftedStarState n
  | none => starCompliance n
  | some i => localLeafRatio i * starCompliance n

/-- The certified compliance is exactly the center observable of the lifted
equilibrium. -/
@[simp] theorem liftedStarSolution_center (n : ℕ) :
    liftedStarSolution n none = starCompliance n :=
  rfl

theorem liftedStarSolution_leaf_equation (n : ℕ) (i : Fin n) :
    liftedStarApply n (liftedStarSolution n) (some i) = 0 := by
  change
    localMassWeight i * (localLeafRatio i * starCompliance n) +
      localEdgeWeight i *
        (localLeafRatio i * starCompliance n - starCompliance n) = 0
  calc
    localMassWeight i * (localLeafRatio i * starCompliance n) +
        localEdgeWeight i *
          (localLeafRatio i * starCompliance n - starCompliance n) =
      (localLeafDenominator i * localLeafRatio i - localEdgeWeight i) *
        starCompliance n := by
          unfold localLeafDenominator
          ring
    _ = 0 := by
      rw [localLeafDenominator_mul_ratio, sub_self, zero_mul]

theorem liftedStarSolution_center_equation (n : ℕ) :
    liftedStarApply n (liftedStarSolution n) none = 1 := by
  change starCompliance n +
      ∑ i, localEdgeWeight i *
        (starCompliance n - localLeafRatio i * starCompliance n) = 1
  have hedge (i : Fin n) :
      localEdgeWeight i *
          (starCompliance n - localLeafRatio i * starCompliance n) =
        localSchurContribution i * starCompliance n := by
    unfold localSchurContribution
    ring
  simp_rw [hedge]
  rw [← Finset.sum_mul]
  rw [show starCompliance n +
      (∑ i, localSchurContribution i) * starCompliance n =
      (1 + ∑ i, localSchurContribution i) * starCompliance n by ring]
  rw [← starSchur_eq_edge_sum, starSchur_mul_compliance]

/-- The canonical compliance solves every lifted star equation for the unit
center load. -/
theorem liftedStarSolution_spec (n : ℕ) :
    liftedStarApply n (liftedStarSolution n) = starLoad _ n := by
  funext node
  cases node with
  | none => exact liftedStarSolution_center_equation n
  | some i => exact liftedStarSolution_leaf_equation n i

theorem liftedStarApply_leaf_form (n : ℕ) (u : LiftedStarState n)
    (i : Fin n) :
    liftedStarApply n u (some i) =
      localLeafDenominator i * u (some i) - localEdgeWeight i * u none := by
  unfold liftedStarApply localLeafDenominator
  ring

/-- Invertibility of the local leaf diagonal forces the exact leaf ratio. -/
theorem localLeaf_forced_ratio {n : ℕ}
    (h l : CellResponseTensorPower n) (i : Fin n)
    (heq : localLeafDenominator i * l - localEdgeWeight i * h = 0) :
    l = localLeafRatio i * h := by
  have hden : localLeafDenominator i * l = localEdgeWeight i * h :=
    sub_eq_zero.mp heq
  have hinv :
      localLeafDenominatorInverse i * localLeafDenominator i = 1 := by
    rw [mul_comm, localLeafDenominator_mul_inverse]
  have hratio :
      localLeafDenominatorInverse i * localEdgeWeight i = localLeafRatio i := by
    rw [mul_comm, localEdge_mul_denominatorInverse]
  calc
    l = 1 * l := by rw [one_mul]
    _ = (localLeafDenominatorInverse i * localLeafDenominator i) * l := by
      rw [hinv]
    _ = localLeafDenominatorInverse i * (localLeafDenominator i * l) := by ring
    _ = localLeafDenominatorInverse i * (localEdgeWeight i * h) := by rw [hden]
    _ = (localLeafDenominatorInverse i * localEdgeWeight i) * h := by ring
    _ = localLeafRatio i * h := by rw [hratio]

/-- Existence and uniqueness of the exact lifted response equilibrium. -/
theorem liftedStarSolution_unique (n : ℕ) (u : LiftedStarState n) :
    liftedStarApply n u = starLoad _ n ↔ u = liftedStarSolution n := by
  constructor
  · intro hu
    have hleaf (i : Fin n) :
        u (some i) = localLeafRatio i * u none := by
      apply localLeaf_forced_ratio (u none) (u (some i)) i
      rw [← liftedStarApply_leaf_form]
      have hi := congrFun hu (some i)
      simpa [starLoad] using hi
    have hcenter := congrFun hu none
    change u none +
      ∑ i, localEdgeWeight i * (u none - u (some i)) = 1 at hcenter
    simp_rw [hleaf] at hcenter
    have hedge (i : Fin n) :
        localEdgeWeight i * (u none - localLeafRatio i * u none) =
          localSchurContribution i * u none := by
      unfold localSchurContribution
      ring
    simp_rw [hedge] at hcenter
    rw [← Finset.sum_mul] at hcenter
    rw [show u none + (∑ i, localSchurContribution i) * u none =
        (1 + ∑ i, localSchurContribution i) * u none by ring] at hcenter
    rw [← starSchur_eq_edge_sum] at hcenter
    have hcenterValue : u none = starCompliance n := by
      have hinv : starCompliance n * starSchur n = 1 :=
        starCompliance_mul_schur n
      calc
        u none = 1 * u none := by rw [one_mul]
        _ = (starCompliance n * starSchur n) * u none := by rw [hinv]
        _ = starCompliance n * (starSchur n * u none) := by ring
        _ = starCompliance n := by rw [hcenter, mul_one]
    funext node
    cases node with
    | none => exact hcenterValue
    | some i =>
        rw [hleaf, hcenterValue]
        rfl
  · rintro rfl
    exact liftedStarSolution_spec n

end RNT.V2.StarResponse
