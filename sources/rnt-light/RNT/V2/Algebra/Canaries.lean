import RNT.V2.Algebra.FiniteInverse

/-!
# Exact algebraic canaries

These theorems make the quadratic inverse term observable: the linear
truncation fails on a concrete cube-zero element, while the quadratic formula
is exact.
-/

namespace RNT.V2

open RNT.Algebra
open RNT.Algebra.BasisAlgebra
open scoped BigOperators

/-- Local commutative-ring witness for exact canary normalization. -/
local instance canaryCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- A response element with all three first-order channels active. -/
def fullCanary : ResponseAlgebra :=
  basis .eps1 + basis .eps2 + basis .theta

theorem fullCanary_mem_responseIdeal : fullCanary ∈ responseIdeal := by
  apply (mem_responseIdeal_iff fullCanary).2
  change BasisAlgebra.add
    (BasisAlgebra.add (basis .eps1) (basis .eps2)) (basis .theta) .one = 0
  simp [BasisAlgebra.add, basis,
    show NilpotentDGBasis.eps1 ≠ .one by decide,
    show NilpotentDGBasis.eps2 ≠ .one by decide,
    show NilpotentDGBasis.theta ≠ .one by decide]

/-- Its square contains all three pairwise mixed channels. -/
theorem fullCanary_sq :
    fullCanary ^ 2 =
      (2 : ℂ) • (basis .eps1eps2 + basis .eps1theta + basis .eps2theta) := by
  have he1 : (basis .eps1 : ResponseAlgebra) * basis .eps1 = 0 :=
    eps1_sq_is_zero
  have he2 : (basis .eps2 : ResponseAlgebra) * basis .eps2 = 0 :=
    eps2_sq_is_zero
  have ht : (basis .theta : ResponseAlgebra) * basis .theta = 0 :=
    theta_sq_is_zero
  have h12 : (basis .eps1 : ResponseAlgebra) * basis .eps2 = basis .eps1eps2 :=
    basis_eps1eps2_is_prod.symm
  have h1t : (basis .eps1 : ResponseAlgebra) * basis .theta = basis .eps1theta :=
    basis_eps1theta_is_prod.symm
  have h2t : (basis .eps2 : ResponseAlgebra) * basis .theta = basis .eps2theta :=
    basis_eps2theta_is_prod.symm
  have h21 : (basis .eps2 : ResponseAlgebra) * basis .eps1 = basis .eps1eps2 := by
    rw [mul_comm]
    exact h12
  have ht1 : (basis .theta : ResponseAlgebra) * basis .eps1 = basis .eps1theta := by
    rw [mul_comm]
    exact h1t
  have ht2 : (basis .theta : ResponseAlgebra) * basis .eps2 = basis .eps2theta := by
    rw [mul_comm]
    exact h2t
  have hscalar :
      (algebraMap ℂ ResponseAlgebra) (2 : ℂ) = 1 + 1 := by
    rw [map_ofNat]
    norm_num
  unfold fullCanary
  rw [pow_two]
  rw [Algebra.smul_def]
  noncomm_ring [he1, he2, ht, h12, h1t, h2t, h21, ht1, ht2, hscalar]

@[simp] theorem fullCanary_cube : fullCanary ^ 3 = 0 := by
  simpa [pow_succ, pow_two] using responseIdeal_mul_three_eq_zero
    fullCanary_mem_responseIdeal fullCanary_mem_responseIdeal
    fullCanary_mem_responseIdeal

/-- Omitting the quadratic term is observably wrong. -/
theorem fullCanary_linear_inverse_fails :
    (1 + fullCanary) * (1 - fullCanary) ≠ 1 := by
  intro h
  rw [one_add_mul_linearTruncation] at h
  have hs : fullCanary ^ 2 = 0 := sub_eq_self.mp h
  rw [fullCanary_sq] at hs
  have hc : coeff .eps1eps2
      ((2 : ℂ) • (basis .eps1eps2 + basis .eps1theta + basis .eps2theta)) =
      coeff .eps1eps2 0 := congrArg (coeff .eps1eps2) hs
  rw [LinearMap.map_smul, LinearMap.map_zero, LinearMap.map_add,
    LinearMap.map_add] at hc
  norm_num [coeff, basis,
    show NilpotentDGBasis.eps1theta ≠ .eps1eps2 by decide,
    show NilpotentDGBasis.eps2theta ≠ .eps1eps2 by decide] at hc

/-- The quadratic inverse is exact on the same canary. -/
theorem fullCanary_quadratic_inverse :
    (1 + fullCanary) * (1 - fullCanary + fullCanary ^ 2) = 1 :=
  one_add_mul_finiteInverse fullCanary fullCanary_cube

/-- The one-factor two-channel cascade used by the executable canary. -/
def oneFactorCascade (n : ℕ) : ResponseAlgebra :=
  ∑ j ∈ Finset.range (n + 1),
    basis .eps1 ^ j * basis .eps2 ^ (n - j)

/-- Every one-factor cascade coefficient vanishes from total degree three onward. -/
theorem oneFactorCascade_eq_zero {n : ℕ} (hn : 3 ≤ n) :
    oneFactorCascade n = 0 := by
  unfold oneFactorCascade
  apply Finset.sum_eq_zero
  intro j hj
  simp only [Finset.mem_range] at hj
  by_cases h2j : 2 ≤ j
  · have hp : (basis .eps1 : ResponseAlgebra) ^ j = 0 :=
      pow_eq_zero_of_le h2j (by simpa [pow_two] using eps1_sq_is_zero)
    simp [hp]
  · have hdiff : 2 ≤ n - j := by omega
    have hp : (basis .eps2 : ResponseAlgebra) ^ (n - j) = 0 :=
      pow_eq_zero_of_le hdiff (by simpa [pow_two] using eps2_sq_is_zero)
    simp [hp]

end RNT.V2
