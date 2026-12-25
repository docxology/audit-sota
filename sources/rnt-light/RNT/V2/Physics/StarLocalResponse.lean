import RNT.V2.Algebra.OccupationCanaries

/-!
# Local response generators for the exchangeable star

Each leaf owns one genuine `B4` tensor factor.  This module proves the local
hyper-dual multiplication table and its exact covariance under factor
permutations before any physical solver is introduced.
-/

noncomputable section

open scoped TensorProduct BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the certified response algebra. -/
local instance starLocalResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- A tensor word with one prescribed local response and units elsewhere. -/
def localResponseWord {n : ℕ} (i : Fin n) (s : CellState) : CellWord n :=
  fun j => if j = i then s else 0

/-- The edge-response generator in tensor factor `i`. -/
noncomputable def localX {n : ℕ} (i : Fin n) : CellResponseTensorPower n :=
  cellWordBasisElement (localResponseWord i 1)

/-- The leaf-mass-response generator in tensor factor `i`. -/
noncomputable def localY {n : ℕ} (i : Fin n) : CellResponseTensorPower n :=
  cellWordBasisElement (localResponseWord i 2)

/-- The same-factor pairwise mixed response in tensor factor `i`. -/
noncomputable def localXY {n : ℕ} (i : Fin n) : CellResponseTensorPower n :=
  cellWordBasisElement (localResponseWord i 3)

private theorem cellWordBasisElement_mul_eq_zero_of_stateMul_none
    {n : ℕ} (u v : CellWord n) (i : Fin n)
    (hi : cellStateMul (u i) (v i) = none) :
    cellWordBasisElement u * cellWordBasisElement v = 0 := by
  unfold cellWordBasisElement
  rw [PiTensorProduct.tprod_mul_tprod]
  apply MultilinearMap.map_coord_zero (PiTensorProduct.tprod ℂ) i
  change cellBasisElement (u i) * cellBasisElement (v i) = 0
  rw [cellBasisElement_mul, hi]

/-- Every edge-response generator is square-zero. -/
theorem localX_sq {n : ℕ} (i : Fin n) : localX i * localX i = 0 := by
  apply cellWordBasisElement_mul_eq_zero_of_stateMul_none _ _ i
  simp [localX, localResponseWord, cellStateMul]

/-- Every leaf-mass-response generator is square-zero. -/
theorem localY_sq {n : ℕ} (i : Fin n) : localY i * localY i = 0 := by
  apply cellWordBasisElement_mul_eq_zero_of_stateMul_none _ _ i
  simp [localY, localResponseWord, cellStateMul]

/-- The two local first responses multiply to the local mixed response. -/
theorem localX_mul_localY {n : ℕ} (i : Fin n) :
    localX i * localY i = localXY i := by
  apply cellWordBasisElement_mul_of_stateMul
  intro j
  by_cases h : j = i <;>
    simp [localX, localY, localXY, localResponseWord, h, cellStateMul]

theorem localY_mul_localX {n : ℕ} (i : Fin n) :
    localY i * localX i = localXY i := by
  rw [mul_comm, localX_mul_localY]

theorem localXY_mul_localX {n : ℕ} (i : Fin n) :
    localXY i * localX i = 0 := by
  apply cellWordBasisElement_mul_eq_zero_of_stateMul_none _ _ i
  simp [localXY, localX, localResponseWord, cellStateMul]

theorem localXY_mul_localY {n : ℕ} (i : Fin n) :
    localXY i * localY i = 0 := by
  apply cellWordBasisElement_mul_eq_zero_of_stateMul_none _ _ i
  simp [localXY, localY, localResponseWord, cellStateMul]

theorem localXY_sq {n : ℕ} (i : Fin n) :
    localXY i * localXY i = 0 := by
  apply cellWordBasisElement_mul_eq_zero_of_stateMul_none _ _ i
  simp [localXY, localResponseWord, cellStateMul]

/-- A local branch perturbation has square `2xy`. -/
theorem localPerturb_sq {n : ℕ} (i : Fin n) :
    (localX i + localY i + localXY i) ^ 2 = 2 * localXY i := by
  calc
    (localX i + localY i + localXY i) ^ 2 =
        localX i * localX i + localY i * localY i +
          localXY i * localXY i + 2 * (localX i * localY i) +
          2 * (localXY i * localX i) +
          2 * (localXY i * localY i) := by ring
    _ = 2 * localXY i := by
      rw [localX_sq, localY_sq, localXY_sq, localX_mul_localY,
        localXY_mul_localX, localXY_mul_localY]
      ring

/-- A local branch perturbation is cube-zero. -/
theorem localPerturb_cube {n : ℕ} (i : Fin n) :
    (localX i + localY i + localXY i) ^ 3 = 0 := by
  rw [show 3 = 2 + 1 by norm_num, pow_succ, localPerturb_sq]
  rw [mul_add, mul_add]
  simp only [mul_assoc, localXY_mul_localX, localXY_mul_localY,
    localXY_sq, mul_zero, add_zero]

/-- Reindexing factors moves one local word to the corresponding factor. -/
theorem localResponseWord_permutation {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (i : Fin n) (s : CellState) :
    localResponseWord i s ∘ σ.symm = localResponseWord (σ i) s := by
  funext j
  simp only [localResponseWord, Function.comp_apply]
  by_cases h : σ.symm j = i
  · have hj : j = σ i := by simpa using congrArg σ h
    simp [h, hj]
  · have hj : j ≠ σ i := by
      intro hj
      apply h
      simpa using congrArg σ.symm hj
    simp [h, hj]

@[simp] theorem cellPermutation_localX {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (i : Fin n) :
    cellPermutation n σ (localX i) = localX (σ i) := by
  rw [localX, cellPermutation_wordBasisElement, localX,
    localResponseWord_permutation]

@[simp] theorem cellPermutation_localY {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (i : Fin n) :
    cellPermutation n σ (localY i) = localY (σ i) := by
  rw [localY, cellPermutation_wordBasisElement, localY,
    localResponseWord_permutation]

@[simp] theorem cellPermutation_localXY {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (i : Fin n) :
    cellPermutation n σ (localXY i) = localXY (σ i) := by
  rw [localXY, cellPermutation_wordBasisElement, localXY,
    localResponseWord_permutation]

end RNT.V2.StarResponse
