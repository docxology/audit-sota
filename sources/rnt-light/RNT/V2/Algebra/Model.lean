import RNT.Internal.ResponseAlgebra
import Mathlib.LinearAlgebra.Dimension.Constructions
import Mathlib.RingTheory.Ideal.Operations

/-!
# The native RNT-LIGHT response algebra

This module packages the internal seven-coordinate carrier and separates the
augmentation-ideal response order from the RNT weight assigned to basis
coordinates.
-/

namespace RNT.V2

open RNT.Algebra
open RNT.Algebra.BasisAlgebra

/-- The existing seven-coordinate algebra, exposed under the V2 namespace. -/
abbrev ResponseAlgebra := BasisAlgebra

/-- Multiplication is commutative on all seven-coordinate elements.

This is deliberately a named witness rather than a global instance, keeping
commutativity explicit at the response-calculus boundary.
-/
def responseAlgebraCommRing : CommRing ResponseAlgebra :=
  { inferInstanceAs (Ring ResponseAlgebra) with
    mul_comm := by
      intro a b
      change BasisAlgebra.mul a b = BasisAlgebra.mul b a
      ext c
      cases c <;> simp only [BasisAlgebra.mul] <;> ring }

/-- Local commutative-ring witness for the concrete V2 algebra proofs. -/
local instance modelCommRing : CommRing ResponseAlgebra := responseAlgebraCommRing

/-- The coordinate representation is a complex-linear equivalence. -/
def coordinateEquiv :
    ResponseAlgebra ≃ₗ[ℂ] (NilpotentDGBasis → ℂ) where
  toFun z := z
  invFun z := z
  left_inv _ := rfl
  right_inv _ := rfl
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- The coordinate basis of the response algebra. -/
noncomputable def coordinateBasis : Basis NilpotentDGBasis ℂ ResponseAlgebra :=
  Basis.ofEquivFun coordinateEquiv

/-- A named finiteness witness; it is deliberately not installed globally. -/
theorem responseAlgebraFinite : Module.Finite ℂ ResponseAlgebra :=
  Module.Finite.of_basis coordinateBasis

/-- The actual complex dimension of the response algebra is seven. -/
theorem finrank_responseAlgebra : Module.finrank ℂ ResponseAlgebra = 7 := by
  rw [Module.finrank_eq_card_basis coordinateBasis]
  exact RNT.Algebra.BasisAlgebra.basis_cardinality

/-- Extract one named coefficient as a complex-linear map. -/
def coeff (b : NilpotentDGBasis) : ResponseAlgebra →ₗ[ℂ] ℂ where
  toFun z := z b
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- The augmentation forgets all infinitesimal coordinates. -/
def augmentation : ResponseAlgebra →ₐ[ℂ] ℂ where
  toFun z := z .one
  map_one' := rfl
  map_mul' _ _ := rfl
  map_zero' := rfl
  map_add' _ _ := rfl
  commutes' x := by
    change x * (if NilpotentDGBasis.one = .one then 1 else 0) = x
    simp

/-- The augmentation ideal is the response ideal. -/
def responseIdeal : Ideal ResponseAlgebra :=
  RingHom.ker augmentation.toRingHom

/-- The augmentation reaches every complex scalar. -/
theorem augmentation_surjective : Function.Surjective augmentation := by
  intro c
  refine ⟨algebraMap ℂ ResponseAlgebra c, ?_⟩
  change c * (if NilpotentDGBasis.one = .one then 1 else 0) = c
  simp

/-- The response ideal is maximal because its residue field is `ℂ`. -/
theorem responseIdeal_isMaximal : responseIdeal.IsMaximal := by
  exact RingHom.ker_isMaximal_of_surjective augmentation.toRingHom
    augmentation_surjective

/-- Remove the base-field coordinate from a response value. -/
def nilPart (z : ResponseAlgebra) : ResponseAlgebra :=
  z - algebraMap ℂ ResponseAlgebra (augmentation z)

@[simp] theorem augmentation_basis_one :
    augmentation (basis .one) = 1 := by
  rfl

@[simp] theorem augmentation_basis_eps1 :
    augmentation (basis .eps1) = 0 := by
  rfl

@[simp] theorem augmentation_basis_eps2 :
    augmentation (basis .eps2) = 0 := by
  rfl

@[simp] theorem augmentation_basis_theta :
    augmentation (basis .theta) = 0 := by
  rfl

@[simp] theorem augmentation_nilPart (z : ResponseAlgebra) :
    augmentation (nilPart z) = 0 := by
  simp [nilPart]

theorem mem_responseIdeal_iff (z : ResponseAlgebra) :
    z ∈ responseIdeal ↔ z .one = 0 := by
  change augmentation z = 0 ↔ z .one = 0
  rfl

/-- The product of three elements of the response ideal is zero. -/
theorem responseIdeal_mul_three_eq_zero
    {a b c : ResponseAlgebra}
    (ha : a ∈ responseIdeal) (hb : b ∈ responseIdeal)
    (hc : c ∈ responseIdeal) :
    a * b * c = 0 := by
  rw [mem_responseIdeal_iff] at ha hb hc
  change BasisAlgebra.mul (BasisAlgebra.mul a b) c = BasisAlgebra.zero
  ext d
  cases d <;>
    simp [BasisAlgebra.mul, BasisAlgebra.zero, ha, hb, hc]

/-- Every infinitesimal part is cube-zero. -/
theorem nilPart_pow_three (z : ResponseAlgebra) :
    nilPart z ^ 3 = 0 := by
  have hn : nilPart z ∈ responseIdeal := by
    rw [mem_responseIdeal_iff]
    have h := augmentation_nilPart z
    exact h
  simpa [pow_succ, pow_two] using
    (responseIdeal_mul_three_eq_zero hn hn hn)

/-- The response ideal is not square-zero. -/
theorem responseIdeal_sq_ne_bot : responseIdeal ^ 2 ≠ ⊥ := by
  intro h
  have he1 : basis .eps1 ∈ responseIdeal := by
    exact (mem_responseIdeal_iff _).2 rfl
  have he2 : basis .eps2 ∈ responseIdeal := by
    exact (mem_responseIdeal_iff _).2 rfl
  have hp : basis .eps1 * basis .eps2 ∈ responseIdeal ^ 2 := by
    simpa [pow_two] using Ideal.mul_mem_mul he1 he2
  rw [h] at hp
  have hz : basis .eps1 * basis .eps2 = 0 := hp
  change BasisAlgebra.mul (basis .eps1) (basis .eps2) = BasisAlgebra.zero at hz
  rw [← basis_eps1eps2_is_prod] at hz
  have := congrFun hz NilpotentDGBasis.eps1eps2
  norm_num [basis, BasisAlgebra.zero] at this

/-- `theta` is a nonzero zero divisor. -/
theorem theta_ne_zero : basis .theta ≠ (0 : ResponseAlgebra) := by
  intro h
  have ht := congrArg (fun z : ResponseAlgebra => z .theta) h
  change (1 : ℂ) = 0 at ht
  exact one_ne_zero ht

@[simp] theorem theta_sq_eq_zero : (basis .theta : ResponseAlgebra) ^ 2 = 0 := by
  simpa [pow_two] using theta_sq_is_zero

/-- Response order records the augmentation filtration, not the RNT weight. -/
def responseDegree : NilpotentDGBasis → ℕ
  | .one => 0
  | .eps1 | .eps2 | .theta => 1
  | .eps1eps2 | .eps1theta | .eps2theta => 2

/-- The independent RNT weight grading. -/
def rntWeight : NilpotentDGBasis → ℕ
  | .one => 0
  | .eps1 | .eps2 => 1
  | .theta | .eps1eps2 => 2
  | .eps1theta | .eps2theta => 3

@[simp] theorem responseDegree_theta : responseDegree .theta = 1 := rfl

@[simp] theorem rntWeight_theta : rntWeight .theta = 2 := rfl

/-- The full basis has response-layer dimensions `1 + 3 + 3`. -/
theorem response_layer_cardinalities :
    ({b | responseDegree b = 0} : Finset NilpotentDGBasis).card = 1 ∧
    ({b | responseDegree b = 1} : Finset NilpotentDGBasis).card = 3 ∧
    ({b | responseDegree b = 2} : Finset NilpotentDGBasis).card = 3 := by
  decide

/-- The RNT weight pieces have dimensions `1, 2, 2, 2`. -/
theorem rnt_weight_cardinalities :
    ({b | rntWeight b = 0} : Finset NilpotentDGBasis).card = 1 ∧
    ({b | rntWeight b = 1} : Finset NilpotentDGBasis).card = 2 ∧
    ({b | rntWeight b = 2} : Finset NilpotentDGBasis).card = 2 ∧
    ({b | rntWeight b = 3} : Finset NilpotentDGBasis).card = 2 := by
  decide

end RNT.V2
