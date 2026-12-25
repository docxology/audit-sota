import RNT.V2.Physics.StarLifted

/-!
# Joint permutation equivariance of the lifted star system

The action below simultaneously permutes spatial leaf indices and the matching
response-tensor factors.  The center is fixed.  A non-involutive three-cycle
serves as an orientation canary.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the response algebra. -/
local instance starEquivarianceResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Extend a leaf permutation to the star nodes by fixing the center. -/
def starNodePermutation {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    StarNode n ≃ StarNode n :=
  Equiv.optionCongr σ

/-- Simultaneous action on spatial indices and response-tensor factors. -/
noncomputable def liftedStatePermutation {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (u : LiftedStarState n) : LiftedStarState n :=
  fun node => cellPermutation n σ (u ((starNodePermutation σ).symm node))

@[simp] theorem liftedStatePermutation_none {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (u : LiftedStarState n) :
    liftedStatePermutation σ u none = cellPermutation n σ (u none) :=
  rfl

@[simp] theorem liftedStatePermutation_some {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (u : LiftedStarState n) (i : Fin n) :
    liftedStatePermutation σ u (some i) =
      cellPermutation n σ (u (some (σ.symm i))) :=
  rfl

/-- The lifted physical operator intertwines the joint spatial/factor action. -/
theorem liftedStarApply_equivariant (n : ℕ)
    (σ : Equiv.Perm (Fin n)) (u : LiftedStarState n) :
    liftedStarApply n (liftedStatePermutation σ u) =
      liftedStatePermutation σ (liftedStarApply n u) := by
  funext node
  cases node with
  | none =>
      change cellPermutation n σ (u none) +
          ∑ i, localEdgeWeight i *
            (cellPermutation n σ (u none) -
              cellPermutation n σ (u (some (σ.symm i)))) =
        cellPermutation n σ
          (u none + ∑ i, localEdgeWeight i * (u none - u (some i)))
      rw [map_add, map_sum]
      simp_rw [map_mul, map_sub]
      have hedge (i : Fin n) :
          cellPermutation n σ (localEdgeWeight i) = localEdgeWeight (σ i) := by
        simp [localEdgeWeight]
      simp_rw [hedge]
      have hsum := Equiv.sum_comp σ (fun i =>
        localEdgeWeight i *
          (cellPermutation n σ (u none) -
            cellPermutation n σ (u (some (σ.symm i)))))
      have hsum' :
          (∑ i, localEdgeWeight (σ i) *
            (cellPermutation n σ (u none) -
              cellPermutation n σ (u (some i)))) =
          ∑ i, localEdgeWeight i *
            (cellPermutation n σ (u none) -
              cellPermutation n σ (u (some (σ.symm i)))) := by
        simpa only [Equiv.symm_apply_apply] using hsum
      rw [hsum']
  | some i =>
      change localMassWeight i *
            cellPermutation n σ (u (some (σ.symm i))) +
          localEdgeWeight i *
            (cellPermutation n σ (u (some (σ.symm i))) -
              cellPermutation n σ (u none)) =
        cellPermutation n σ
          (localMassWeight (σ.symm i) * u (some (σ.symm i)) +
            localEdgeWeight (σ.symm i) *
              (u (some (σ.symm i)) - u none))
      rw [map_add, map_mul, map_mul, map_sub]
      simp [localEdgeWeight, localMassWeight]

/-- The center load is fixed under every joint permutation. -/
theorem liftedStarLoad_fixed (n : ℕ) (σ : Equiv.Perm (Fin n)) :
    liftedStatePermutation σ (starLoad _ n) = starLoad _ n := by
  funext node
  cases node <;>
    simp [liftedStatePermutation, starNodePermutation, starLoad,
      Equiv.optionCongr_symm]

/-- Uniqueness promotes operator equivariance and load invariance to invariance
of the exact lifted equilibrium. -/
theorem liftedStarSolution_fixed (n : ℕ) (σ : Equiv.Perm (Fin n)) :
    liftedStatePermutation σ (liftedStarSolution n) = liftedStarSolution n := by
  apply (liftedStarSolution_unique n _).mp
  rw [liftedStarApply_equivariant, liftedStarSolution_spec,
    liftedStarLoad_fixed]

/-- A non-involutive three-cycle used to reject an inverse-orientation bug. -/
def orientationThreeCycle : Equiv.Perm (Fin 3) :=
  (Equiv.swap (1 : Fin 3) 2).trans (Equiv.swap 0 1)

theorem orientationThreeCycle_zero : orientationThreeCycle 0 = 1 := by
  simp [orientationThreeCycle, Equiv.trans_apply, Equiv.swap_apply_def]

theorem orientationThreeCycle_symm_zero : orientationThreeCycle.symm 0 = 2 := by
  simp [orientationThreeCycle, Equiv.trans_apply, Equiv.swap_apply_def]

/-- Canary: the combined action uses the forward factor orientation, not its
inverse. -/
theorem threeCycle_localX_orientation :
    cellPermutation 3 orientationThreeCycle (localX 0) = localX 1 := by
  rw [cellPermutation_localX, orientationThreeCycle_zero]

end RNT.V2.StarResponse
