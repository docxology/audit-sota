import RNT.V2.Algebra.Model
import Mathlib.Data.Matrix.Basic
import Mathlib.Tactic.NoncommRing

/-!
# Exact finite inverse

The quadratic term is required whenever the cube-zero element has a nonzero
square.  The theorem is valid in an arbitrary (possibly noncommutative) ring.
-/

namespace RNT.V2

/-- Local commutative-ring witness for entrywise ideal calculations. -/
local instance finiteInverseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Right finite geometric inverse for a cube-zero element. -/
theorem one_add_mul_finiteInverse
    {R : Type*} [Ring R] (n : R) (hn : n ^ 3 = 0) :
    (1 + n) * (1 - n + n ^ 2) = 1 := by
  have hcube : n * (n * n) = 0 := by
    simpa [pow_succ, mul_assoc] using hn
  noncomm_ring [hcube]

/-- Left finite geometric inverse for a cube-zero element. -/
theorem finiteInverse_mul_one_add
    {R : Type*} [Ring R] (n : R) (hn : n ^ 3 = 0) :
    (1 - n + n ^ 2) * (1 + n) = 1 := by
  have hcube : n * (n * n) = 0 := by
    simpa [pow_succ, mul_assoc] using hn
  noncomm_ring [hcube]

/-- The linear truncation fails exactly by the quadratic term. -/
theorem one_add_mul_linearTruncation
    {R : Type*} [Ring R] (n : R) :
    (1 + n) * (1 - n) = 1 - n ^ 2 := by
  noncomm_ring

/-- Exact inverse of `H₀ + N`, stated without any commutativity assumption on matrices. -/
theorem perturbed_inverse_formula
    {R : Type*} [Ring R]
    (H₀ G N : R)
    (h₀G : H₀ * G = 1)
    (hcube : (G * N) ^ 3 = 0) :
    (H₀ + N) * (G - G * N * G + G * N * G * N * G) = 1 := by
  have hfactor : H₀ + N = H₀ * (1 + G * N) := by
    symm
    simp only [mul_add, mul_one, ← mul_assoc, h₀G, one_mul]
  have hcand :
      G - G * N * G + G * N * G * N * G =
        (1 - G * N + (G * N) ^ 2) * G := by
    noncomm_ring
  rw [hfactor, hcand]
  calc
    H₀ * (1 + G * N) * ((1 - G * N + (G * N) ^ 2) * G) =
        H₀ * ((1 + G * N) * (1 - G * N + (G * N) ^ 2)) * G := by
          noncomm_ring
    _ = H₀ * 1 * G := by rw [one_add_mul_finiteInverse (G * N) hcube]
    _ = 1 := by simpa using h₀G

/-- The same finite formula is also a left inverse when `N * G` is cube-zero. -/
theorem perturbed_inverse_formula_left
    {R : Type*} [Ring R]
    (H₀ G N : R)
    (hG₀ : G * H₀ = 1)
    (hcube : (N * G) ^ 3 = 0) :
    (G - G * N * G + G * N * G * N * G) * (H₀ + N) = 1 := by
  have hfactor : H₀ + N = (1 + N * G) * H₀ := by
    symm
    simp only [add_mul, one_mul, mul_assoc, hG₀, mul_one]
  have hcand :
      G - G * N * G + G * N * G * N * G =
        G * (1 - N * G + (N * G) ^ 2) := by
    noncomm_ring
  rw [hfactor, hcand]
  calc
    G * (1 - N * G + (N * G) ^ 2) * ((1 + N * G) * H₀) =
        G * ((1 - N * G + (N * G) ^ 2) * (1 + N * G)) * H₀ := by
          noncomm_ring
    _ = G * 1 * H₀ := by rw [finiteInverse_mul_one_add (N * G) hcube]
    _ = 1 := by simpa using hG₀

/-- A matrix whose entries lie in the response ideal is cube-zero. -/
theorem matrix_pow_three_eq_zero_of_mem_responseIdeal
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (M : Matrix ι ι ResponseAlgebra)
    (hM : ∀ i j, M i j ∈ responseIdeal) :
    M ^ 3 = 0 := by
  have hpow : M ^ 3 = M * M * M := by noncomm_ring
  rw [hpow]
  apply Matrix.ext
  intro i j
  rw [Matrix.mul_apply]
  apply Finset.sum_eq_zero
  intro k _
  rw [Matrix.mul_apply, Finset.sum_mul]
  apply Finset.sum_eq_zero
  intro l _
  exact responseIdeal_mul_three_eq_zero (hM i l) (hM l k) (hM k j)

/-- Left multiplication by an arbitrary matrix preserves ideal-valued entries. -/
theorem matrix_mul_mem_responseIdeal
    {ι : Type*} [Fintype ι]
    (G N : Matrix ι ι ResponseAlgebra)
    (hN : ∀ i j, N i j ∈ responseIdeal) :
    ∀ i j, (G * N) i j ∈ responseIdeal := by
  intro i j
  rw [Matrix.mul_apply]
  apply Submodule.sum_mem
  intro k _
  exact responseIdeal.mul_mem_left (G i k) (hN k j)

/-- Right multiplication by an arbitrary matrix preserves ideal-valued entries. -/
theorem matrix_mem_responseIdeal_mul
    {ι : Type*} [Fintype ι]
    (N G : Matrix ι ι ResponseAlgebra)
    (hN : ∀ i j, N i j ∈ responseIdeal) :
    ∀ i j, (N * G) i j ∈ responseIdeal := by
  intro i j
  rw [Matrix.mul_apply]
  apply Submodule.sum_mem
  intro k _
  exact responseIdeal.mul_mem_right (G k j) (hN i k)

/--
Exact quadratic inverse for an ideal-valued matrix perturbation.  Matrix
commutativity is neither assumed nor used.
-/
theorem matrix_perturbed_inverse_formula
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (H₀ G N : Matrix ι ι ResponseAlgebra)
    (h₀G : H₀ * G = 1)
    (hN : ∀ i j, N i j ∈ responseIdeal) :
    (H₀ + N) * (G - G * N * G + G * N * G * N * G) = 1 := by
  apply perturbed_inverse_formula H₀ G N h₀G
  exact matrix_pow_three_eq_zero_of_mem_responseIdeal (G * N)
    (matrix_mul_mem_responseIdeal G N hN)

/-- The corresponding left-inverse statement for an ideal-valued perturbation. -/
theorem matrix_perturbed_inverse_formula_left
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (H₀ G N : Matrix ι ι ResponseAlgebra)
    (hG₀ : G * H₀ = 1)
    (hN : ∀ i j, N i j ∈ responseIdeal) :
    (G - G * N * G + G * N * G * N * G) * (H₀ + N) = 1 := by
  apply perturbed_inverse_formula_left H₀ G N hG₀
  exact matrix_pow_three_eq_zero_of_mem_responseIdeal (N * G)
    (matrix_mem_responseIdeal_mul N G hN)

/--
The quadratic candidate is a two-sided inverse when `G` is a two-sided
inverse of the base matrix.  No commutativity assumption on matrices appears.
-/
theorem matrix_perturbed_inverse_formula_two_sided
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (H₀ G N : Matrix ι ι ResponseAlgebra)
    (h₀G : H₀ * G = 1)
    (hG₀ : G * H₀ = 1)
    (hN : ∀ i j, N i j ∈ responseIdeal) :
    (H₀ + N) * (G - G * N * G + G * N * G * N * G) = 1 ∧
      (G - G * N * G + G * N * G * N * G) * (H₀ + N) = 1 := by
  exact ⟨matrix_perturbed_inverse_formula H₀ G N h₀G hN,
    matrix_perturbed_inverse_formula_left H₀ G N hG₀ hN⟩

end RNT.V2
