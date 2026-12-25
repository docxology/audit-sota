import RNT.V2.Physics.StarSchur
import Mathlib.Tactic.FieldSimp

/-!
# Finite dense compliance polynomial

The abstract unit inverse from `StarSchur` is identified here with an explicit
finite geometric polynomial.  The theorem below gives the uniform
annihilation bound `2*n+1`; it does not claim that this bound is minimal.
`StarCanaries` separately proves that a global response need not be cube-zero.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the certified response algebra. -/
local instance starDenseResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Unscaled local Schur-response numerator `xᵢ+yᵢ+xᵢyᵢ`. -/
noncomputable def localDelta {n : ℕ} (i : Fin n) :
    CellResponseTensorPower n :=
  localX i + localY i + localXY i

theorem localDelta_cube {n : ℕ} (i : Fin n) : localDelta i ^ 3 = 0 := by
  exact localPerturb_cube i

/-- Uniform nilpotence bound for a finite sum of commuting cube-zero
elements. -/
theorem finset_sum_cube_zero_pow
    {R : Type*} [CommSemiring R] {ι : Type*} [DecidableEq ι]
    (s : Finset ι) (f : ι → R) (hf : ∀ i ∈ s, f i ^ 3 = 0) :
    (∑ i ∈ s, f i) ^ (2 * s.card + 1) = 0 := by
  induction s using Finset.induction with
  | empty => simp
  | @insert a s ha ih =>
      rw [Finset.sum_insert ha, Finset.card_insert_of_notMem ha]
      have hfa : f a ^ 3 = 0 := hf a (by simp)
      have hsum : (∑ i ∈ s, f i) ^ (2 * s.card + 1) = 0 :=
        ih (fun i hi => hf i (by simp [hi]))
      have hpow := Commute.add_pow_add_eq_zero_of_pow_eq_zero
        (Commute.all (f a) (∑ i ∈ s, f i)) hfa hsum
      have hexponent : 2 * (s.card + 1) + 1 =
          3 + (2 * s.card + 1) - 1 := by omega
      rw [hexponent]
      exact hpow

/-- Sum of all unscaled local response directions. -/
noncomputable def denseResponseSum (n : ℕ) : CellResponseTensorPower n :=
  ∑ i, localDelta i

/-- The global response sum vanishes at degree `2*n+1`; no false global
cube-zero assumption is used. -/
theorem denseResponseSum_pow_zero (n : ℕ) :
    denseResponseSum n ^ (2 * n + 1) = 0 := by
  simpa [denseResponseSum] using
    finset_sum_cube_zero_pow (Finset.univ : Finset (Fin n)) localDelta
      (fun i _ => localDelta_cube i)

@[simp] theorem localDelta_permutation {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (i : Fin n) :
    cellPermutation n σ (localDelta i) = localDelta (σ i) := by
  simp [localDelta]

@[simp] theorem denseResponseSum_permutation (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (denseResponseSum n) = denseResponseSum n := by
  simp only [denseResponseSum, map_sum, localDelta_permutation]
  exact Equiv.sum_comp σ localDelta

/-- Dimensionless nilpotent correction in the factorized Schur element. -/
noncomputable def scaledDenseResponse (n : ℕ) : CellResponseTensorPower n :=
  algebraMap ℂ (CellResponseTensorPower n) (1 / (2 * (n + 2 : ℂ))) *
    denseResponseSum n

theorem scaledDenseResponse_pow_zero (n : ℕ) :
    scaledDenseResponse n ^ (2 * n + 1) = 0 := by
  unfold scaledDenseResponse
  rw [mul_pow, denseResponseSum_pow_zero, mul_zero]

/-- Finite geometric inverse of `1+s`, parametrized by a certified cutoff. -/
def finiteOneAddInverse {R : Type*} [CommRing R] (s : R) (N : ℕ) : R :=
  ∑ k ∈ Finset.range N, (-s) ^ k

theorem one_add_mul_finiteOneAddInverse
    {R : Type*} [CommRing R] (s : R) (N : ℕ) (hs : s ^ N = 0) :
    (1 + s) * finiteOneAddInverse s N = 1 := by
  have hneg : (-s) ^ N = 0 := by rw [neg_pow, hs, mul_zero]
  have hgeom := geom_sum_mul_neg (-s) N
  rw [mul_comm]
  rw [show 1 - -s = 1 + s by ring] at hgeom
  simpa only [finiteOneAddInverse, hneg, sub_zero] using hgeom

/-- Explicit finite dense compliance polynomial in the `4^n` carrier. -/
noncomputable def denseStarCompliance (n : ℕ) : CellResponseTensorPower n :=
  algebraMap ℂ (CellResponseTensorPower n) (2 / (n + 2 : ℂ)) *
    finiteOneAddInverse (scaledDenseResponse n) (2 * n + 1)

/-- The additive Schur definition equals its scalar-times-`(1+s)`
factorization. -/
theorem starSchur_eq_factorized (n : ℕ) :
    starSchur n =
      algebraMap ℂ (CellResponseTensorPower n) ((n + 2 : ℂ) / 2) *
        (1 + scaledDenseResponse n) := by
  unfold starSchur starSchurScalar starPerturbSum branchPerturb
  unfold scaledDenseResponse denseResponseSum localDelta
  rw [← Finset.mul_sum]
  have hn : (n + 2 : ℂ) ≠ 0 := by
    exact_mod_cast (show n + 2 ≠ 0 by omega)
  let φ := algebraMap ℂ (CellResponseTensorPower n)
  have hscale :
      φ ((n + 2 : ℂ) / 2) * φ (1 / (2 * (n + 2 : ℂ))) =
        φ (1 / 4) := by
    rw [← map_mul]
    congr 1
    field_simp
    ring
  change
    φ (((n + 2 : ℕ) : ℂ) / 2) +
        φ (1 / 4) * ∑ i, (localX i + localY i + localXY i) =
      φ ((n + 2 : ℂ) / 2) *
        (1 + φ (1 / (2 * (n + 2 : ℂ))) *
          ∑ i, (localX i + localY i + localXY i))
  rw [Nat.cast_add, Nat.cast_ofNat]
  rw [mul_add, mul_one, ← mul_assoc, hscale]

/-- The explicit finite polynomial is an exact inverse of `starSchur`. -/
theorem starSchur_mul_denseStarCompliance (n : ℕ) :
    starSchur n * denseStarCompliance n = 1 := by
  rw [starSchur_eq_factorized]
  unfold denseStarCompliance
  rw [show
      algebraMap ℂ (CellResponseTensorPower n) ((n + 2 : ℂ) / 2) *
          (1 + scaledDenseResponse n) *
          (algebraMap ℂ (CellResponseTensorPower n) (2 / (n + 2 : ℂ)) *
            finiteOneAddInverse (scaledDenseResponse n) (2 * n + 1)) =
        algebraMap ℂ (CellResponseTensorPower n)
            (((n + 2 : ℂ) / 2) * (2 / (n + 2 : ℂ))) *
          ((1 + scaledDenseResponse n) *
            finiteOneAddInverse (scaledDenseResponse n) (2 * n + 1)) by
        rw [map_mul]
        ring]
  rw [one_add_mul_finiteOneAddInverse _ _
    (scaledDenseResponse_pow_zero n)]
  simp only [mul_one]
  have hn : (n + 2 : ℂ) ≠ 0 := by
    exact_mod_cast (show n + 2 ≠ 0 by omega)
  field_simp

/-- The finite polynomial and abstract unit inverse are exactly the same
compliance element. -/
theorem denseStarCompliance_eq_starCompliance (n : ℕ) :
    denseStarCompliance n = starCompliance n := by
  apply (starSchur_isUnit n).mul_left_cancel
  rw [starSchur_mul_denseStarCompliance, starSchur_mul_compliance]

/-- Empty star response: one center, no leaves, unit compliance. -/
theorem denseStarCompliance_zero : denseStarCompliance 0 = 1 := by
  simp [denseStarCompliance, finiteOneAddInverse, scaledDenseResponse,
    denseResponseSum]

theorem starCompliance_zero : starCompliance 0 = 1 := by
  rw [← denseStarCompliance_eq_starCompliance, denseStarCompliance_zero]

@[simp] theorem denseStarCompliance_permutation (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (denseStarCompliance n) = denseStarCompliance n := by
  rw [denseStarCompliance_eq_starCompliance, starCompliance_permutation]

end RNT.V2.StarResponse
