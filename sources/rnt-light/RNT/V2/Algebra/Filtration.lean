import RNT.V2.Algebra.Model
import Mathlib.LinearAlgebra.Isomorphisms
import Mathlib.RingTheory.Ideal.Maps
import Mathlib.RingTheory.Ideal.Quotient.Operations

/-!
# Augmentation filtration and Weil width

This module proves the local-algebra statements behind the response-order
interpretation: residue field `ℂ`, nonzero square, cube-zero maximal ideal, and
three-dimensional cotangent space `m/m²`.
-/

noncomputable section

namespace RNT.V2

open RNT.Algebra
open RNT.Algebra.BasisAlgebra

/-- Local commutative-ring witness used only while proving filtration results. -/
local instance filtrationCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

theorem responseAlgebra_algebraMap_apply
    (c : ℂ) (i : NilpotentDGBasis) :
    (algebraMap ℂ ResponseAlgebra c) i = if i = .one then c else 0 := by
  change c * (if i = .one then 1 else 0) = if i = .one then c else 0
  by_cases h : i = .one <;> simp [h]

/-- The residue map induced by augmentation. -/
def residueAlgHom : ResponseAlgebra ⧸ responseIdeal →ₐ[ℂ] ℂ :=
  Ideal.Quotient.liftₐ responseIdeal augmentation (by
    intro z hz
    exact hz)

@[simp] theorem residueAlgHom_mk (z : ResponseAlgebra) :
    residueAlgHom (Ideal.Quotient.mk responseIdeal z) = augmentation z := by
  rfl

theorem residueAlgHom_surjective : Function.Surjective residueAlgHom := by
  intro c
  refine ⟨Ideal.Quotient.mk responseIdeal (algebraMap ℂ ResponseAlgebra c), ?_⟩
  simp [residueAlgHom]

theorem residueAlgHom_injective : Function.Injective residueAlgHom := by
  intro q₁ q₂ h
  obtain ⟨z₁, rfl⟩ := Ideal.Quotient.mk_surjective q₁
  obtain ⟨z₂, rfl⟩ := Ideal.Quotient.mk_surjective q₂
  rw [Ideal.Quotient.eq]
  change augmentation (z₁ - z₂) = 0
  simpa using sub_eq_zero.mpr h

/-- The augmentation quotient is exactly the base field. -/
def residueEquiv : (ResponseAlgebra ⧸ responseIdeal) ≃ₐ[ℂ] ℂ :=
  AlgEquiv.ofBijective residueAlgHom
    ⟨residueAlgHom_injective, residueAlgHom_surjective⟩

/-- Elements of the augmentation ideal, as a named response type. -/
abbrev Infinitesimal := responseIdeal

/-- Explicit candidate for `m²`: only mixed coordinates may be nonzero. -/
def responseSquareIdeal : Ideal ResponseAlgebra where
  carrier := {z | z .one = 0 ∧ z .eps1 = 0 ∧ z .eps2 = 0 ∧ z .theta = 0}
  zero_mem' := ⟨rfl, rfl, rfl, rfl⟩
  add_mem' := by
    intro x y hx hy
    rcases hx with ⟨hx0, hx1, hx2, hxt⟩
    rcases hy with ⟨hy0, hy1, hy2, hyt⟩
    refine ⟨?_, ?_, ?_, ?_⟩
    · change BasisAlgebra.add x y .one = 0
      simp [BasisAlgebra.add, hx0, hy0]
    · change BasisAlgebra.add x y .eps1 = 0
      simp [BasisAlgebra.add, hx1, hy1]
    · change BasisAlgebra.add x y .eps2 = 0
      simp [BasisAlgebra.add, hx2, hy2]
    · change BasisAlgebra.add x y .theta = 0
      simp [BasisAlgebra.add, hxt, hyt]
  smul_mem' := by
    intro a x hx
    rcases hx with ⟨hx0, hx1, hx2, hxt⟩
    refine ⟨?_, ?_, ?_, ?_⟩ <;>
      change BasisAlgebra.mul a x _ = 0 <;>
      simp [BasisAlgebra.mul, hx0, hx1, hx2, hxt]

theorem responseIdeal_mul_self_le_square :
    responseIdeal * responseIdeal ≤ responseSquareIdeal := by
  rw [Ideal.mul_le]
  intro x hx y hy
  change x .one = 0 at hx
  change y .one = 0 at hy
  refine ⟨?_, ?_, ?_, ?_⟩
  · change BasisAlgebra.mul x y .one = 0
    simp [BasisAlgebra.mul, hx, hy]
  · change BasisAlgebra.mul x y .eps1 = 0
    simp [BasisAlgebra.mul, hx, hy]
  · change BasisAlgebra.mul x y .eps2 = 0
    simp [BasisAlgebra.mul, hx, hy]
  · change BasisAlgebra.mul x y .theta = 0
    simp [BasisAlgebra.mul, hx, hy]

theorem square_le_responseIdeal_mul_self :
    responseSquareIdeal ≤ responseIdeal * responseIdeal := by
  intro z hz
  rcases hz with ⟨hz0, hz1, hz2, hzt⟩
  obtain ⟨c12, c1t, c2t, hdecomp⟩ :=
    decompose_if_low_coords_zero z hz0 hz1 hz2 hzt
  rw [hdecomp]
  have he1 : basis .eps1 ∈ responseIdeal :=
    (mem_responseIdeal_iff _).2 rfl
  have he2 : basis .eps2 ∈ responseIdeal :=
    (mem_responseIdeal_iff _).2 rfl
  have het : basis .theta ∈ responseIdeal :=
    (mem_responseIdeal_iff _).2 rfl
  have he12 : basis .eps1eps2 ∈ responseIdeal * responseIdeal := by
    rw [basis_eps1eps2_is_prod]
    exact Ideal.mul_mem_mul he1 he2
  have he1t : basis .eps1theta ∈ responseIdeal * responseIdeal := by
    rw [basis_eps1theta_is_prod]
    exact Ideal.mul_mem_mul he1 het
  have he2t : basis .eps2theta ∈ responseIdeal * responseIdeal := by
    rw [basis_eps2theta_is_prod]
    exact Ideal.mul_mem_mul he2 het
  have hc12 : c12 • basis .eps1eps2 ∈ responseIdeal * responseIdeal := by
    rw [Algebra.smul_def]
    exact (responseIdeal * responseIdeal).mul_mem_left _ he12
  have hc1t : c1t • basis .eps1theta ∈ responseIdeal * responseIdeal := by
    rw [Algebra.smul_def]
    exact (responseIdeal * responseIdeal).mul_mem_left _ he1t
  have hc2t : c2t • basis .eps2theta ∈ responseIdeal * responseIdeal := by
    rw [Algebra.smul_def]
    exact (responseIdeal * responseIdeal).mul_mem_left _ he2t
  exact Ideal.add_mem _ (Ideal.add_mem _ hc12 hc1t) hc2t

/-- The square of the response ideal is precisely the three mixed channels. -/
theorem responseIdeal_sq_eq_square :
    responseIdeal ^ 2 = responseSquareIdeal := by
  rw [show 2 = 1 + 1 by omega, Submodule.pow_succ, Submodule.pow_one]
  exact le_antisymm responseIdeal_mul_self_le_square
    square_le_responseIdeal_mul_self

theorem square_mul_responseIdeal_eq_bot :
    responseSquareIdeal * responseIdeal = ⊥ := by
  apply le_antisymm ?_ bot_le
  rw [Ideal.mul_le]
  intro x hx y hy
  rcases hx with ⟨hx0, hx1, hx2, hxt⟩
  rw [mem_responseIdeal_iff] at hy
  simp only [Submodule.mem_bot]
  apply BasisAlgebra.ext
  intro b
  change BasisAlgebra.mul x y b = BasisAlgebra.zero b
  cases b <;>
    simp [BasisAlgebra.mul, BasisAlgebra.zero, hx0, hx1, hx2, hxt, hy]

/-- The third power of the augmentation ideal vanishes. -/
theorem responseIdeal_pow_three_eq_bot : responseIdeal ^ 3 = ⊥ := by
  apply le_antisymm ?_ bot_le
  rw [show 3 = 2 + 1 by omega, Submodule.pow_succ]
  rw [show 2 = 1 + 1 by omega, Submodule.pow_succ, Submodule.pow_one]
  calc
    (responseIdeal * responseIdeal) * responseIdeal
        ≤ responseSquareIdeal * responseIdeal :=
      Ideal.mul_mono responseIdeal_mul_self_le_square le_rfl
    _ ≤ ⊥ := by rw [square_mul_responseIdeal_eq_bot]

/-- `theta` is first-order: it does not belong to `m²`. -/
theorem theta_not_mem_responseIdeal_sq :
    basis .theta ∉ responseIdeal ^ 2 := by
  rw [responseIdeal_sq_eq_square]
  intro h
  have ht := h.2.2.2
  change basis .theta .theta = 0 at ht
  simp [basis] at ht

/-- The copy of `m²` inside the subtype `m`. -/
def cotangentSquare : Submodule ℂ Infinitesimal where
  carrier := {n | n.1 ∈ responseSquareIdeal}
  zero_mem' := responseSquareIdeal.zero_mem
  add_mem' := by
    intro x y hx hy
    exact responseSquareIdeal.add_mem hx hy
  smul_mem' := by
    intro c x hx
    change c • (x.1 : ResponseAlgebra) ∈ responseSquareIdeal
    rw [Algebra.smul_def]
    exact responseSquareIdeal.mul_mem_left _ hx

/-- First-order coordinates `[eps1, eps2, theta]` on `m`. -/
def cotangentCoordinates : Infinitesimal →ₗ[ℂ] (ℂ × ℂ × ℂ) where
  toFun n := (n.1 .eps1, n.1 .eps2, n.1 .theta)
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

theorem ker_cotangentCoordinates :
    LinearMap.ker cotangentCoordinates = cotangentSquare := by
  ext n
  have hn0 : n.1 .one = 0 := by
    exact (mem_responseIdeal_iff n.1).1 n.2
  simp [LinearMap.mem_ker, cotangentCoordinates, cotangentSquare,
    responseSquareIdeal, hn0]

theorem cotangentCoordinates_surjective :
    Function.Surjective cotangentCoordinates := by
  rintro ⟨x, y, t⟩
  let z : ResponseAlgebra := fun b =>
    match b with
    | .eps1 => x
    | .eps2 => y
    | .theta => t
    | _ => 0
  have hz : z ∈ responseIdeal := by
    exact (mem_responseIdeal_iff z).2 rfl
  exact ⟨⟨z, hz⟩, rfl⟩

/-- The cotangent space `m/m²`, using the proved kernel description. -/
abbrev Cotangent :=
  Infinitesimal ⧸ LinearMap.ker cotangentCoordinates

/-- Coordinates identify `m/m²` with three copies of `ℂ`. -/
def cotangentEquiv : Cotangent ≃ₗ[ℂ] (ℂ × ℂ × ℂ) :=
  cotangentCoordinates.quotKerEquivOfSurjective cotangentCoordinates_surjective

/-- The Weil width of the response algebra is three. -/
theorem cotangent_finrank : Module.finrank ℂ Cotangent = 3 := by
  rw [LinearEquiv.finrank_eq cotangentEquiv]
  simp

end RNT.V2
