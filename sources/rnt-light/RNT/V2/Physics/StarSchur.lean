import RNT.V2.Physics.StarLocalResponse
import Mathlib.RingTheory.Nilpotent.Basic

/-!
# Exact Schur compliance in the response tensor algebra

Eliminating each leaf of the perturbed star contributes exactly
`1/2 + (xᵢ + yᵢ + xᵢyᵢ)/4` to the center equation.  The resulting Schur
element is a unit because it is a nonzero scalar plus a finite sum of
commuting nilpotents.  Its inverse is the universal central compliance.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the certified response algebra. -/
local instance starSchurResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Nilpotent correction contributed by one eliminated leaf. -/
noncomputable def branchPerturb {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  algebraMap ℂ (CellResponseTensorPower n) (1 / 4 : ℂ) *
    (localX i + localY i + localXY i)

/-- Sum of all nilpotent leaf corrections. -/
noncomputable def starPerturbSum (n : ℕ) : CellResponseTensorPower n :=
  ∑ i, branchPerturb i

/-- Scalar part `(n+2)/2` of the center Schur complement. -/
noncomputable def starSchurScalar (n : ℕ) : CellResponseTensorPower n :=
  algebraMap ℂ (CellResponseTensorPower n) (((n + 2 : ℕ) : ℂ) / 2)

/-- Exact center Schur element after eliminating every leaf. -/
noncomputable def starSchur (n : ℕ) : CellResponseTensorPower n :=
  starSchurScalar n + starPerturbSum n

theorem branchPerturb_isNilpotent {n : ℕ} (i : Fin n) :
    IsNilpotent (branchPerturb i) := by
  refine ⟨3, ?_⟩
  unfold branchPerturb
  rw [mul_pow, localPerturb_cube, mul_zero]

theorem starPerturbSum_isNilpotent (n : ℕ) :
    IsNilpotent (starPerturbSum n) := by
  unfold starPerturbSum
  simpa only [Finset.sum_filter, Finset.filter_true_of_mem] using
    (isNilpotent_sum (s := Finset.univ)
      (f := fun i : Fin n => branchPerturb i)
      (fun i _ => branchPerturb_isNilpotent i))

theorem starSchurScalar_isUnit (n : ℕ) : IsUnit (starSchurScalar n) := by
  have hn : (((n + 2 : ℕ) : ℂ) / 2) ≠ 0 :=
    div_ne_zero (Nat.cast_ne_zero.mpr (by omega)) (by norm_num)
  exact (isUnit_iff_ne_zero.mpr hn).map
    (algebraMap ℂ (CellResponseTensorPower n))

/-- The exact Schur element is invertible for every finite number of leaves. -/
theorem starSchur_isUnit (n : ℕ) : IsUnit (starSchur n) := by
  exact (starPerturbSum_isNilpotent n).isUnit_add_left_of_commute
    (starSchurScalar_isUnit n) (Commute.all _ _)

/-- Universal square-free mixed compliance of the perturbed star. -/
noncomputable def starCompliance (n : ℕ) : CellResponseTensorPower n :=
  ↑(starSchur_isUnit n).unit⁻¹

/-- The compliance exactly solves the center Schur equation. -/
theorem starSchur_mul_compliance (n : ℕ) :
    starSchur n * starCompliance n = 1 := by
  change (↑(starSchur_isUnit n).unit : CellResponseTensorPower n) *
      (↑((starSchur_isUnit n).unit⁻¹) : CellResponseTensorPower n) = 1
  exact (starSchur_isUnit n).unit.mul_inv

theorem starCompliance_mul_schur (n : ℕ) :
    starCompliance n * starSchur n = 1 := by
  rw [mul_comm, starSchur_mul_compliance]

@[simp] theorem branchPerturb_permutation {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (i : Fin n) :
    cellPermutation n σ (branchPerturb i) = branchPerturb (σ i) := by
  simp [branchPerturb]

@[simp] theorem starPerturbSum_permutation (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (starPerturbSum n) = starPerturbSum n := by
  unfold starPerturbSum
  rw [map_sum]
  simp only [branchPerturb_permutation]
  exact Equiv.sum_comp σ branchPerturb

@[simp] theorem starSchurScalar_permutation (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (starSchurScalar n) = starSchurScalar n := by
  simp [starSchurScalar]

/-- The center Schur element is fixed by every simultaneous leaf/factor
permutation. -/
@[simp] theorem starSchur_permutation (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (starSchur n) = starSchur n := by
  simp [starSchur]

/-- The exact central compliance lies in the genuine invariant subalgebra. -/
@[simp] theorem starCompliance_permutation (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (starCompliance n) = starCompliance n := by
  apply (starSchur_isUnit n).mul_left_cancel
  calc
    starSchur n * cellPermutation n σ (starCompliance n) =
        cellPermutation n σ (starSchur n) *
          cellPermutation n σ (starCompliance n) := by
      rw [starSchur_permutation]
    _ = cellPermutation n σ (starSchur n * starCompliance n) := by
      rw [map_mul]
    _ = 1 := by rw [starSchur_mul_compliance, map_one]
    _ = starSchur n * starCompliance n :=
      (starSchur_mul_compliance n).symm

/-- The central compliance packaged as an element of the actual fixed-point
subalgebra. -/
noncomputable def invariantStarCompliance (n : ℕ) : CellTensorInvariants n :=
  ⟨starCompliance n, starCompliance_permutation n⟩

end RNT.V2.StarResponse
