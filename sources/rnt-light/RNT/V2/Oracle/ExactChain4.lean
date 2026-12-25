import RNT.V2.Dynamics.AffineRelaxation
import RNT.V2.Jet.Response
import Mathlib.Data.Matrix.Notation
import Mathlib.Algebra.BigOperators.Field
import Mathlib.LinearAlgebra.Matrix.Nondegenerate
import Mathlib.LinearAlgebra.Matrix.NonsingularInverse
import Mathlib.Tactic.FinCases
import Mathlib.Tactic.NormNum

/-!
# Exact four-site response oracle

An exact rational oracle for the mass-shifted Dirichlet chain used by the
RNT-LIGHT demonstrator.  The three perturbations are the unit spring-edge
matrices on the adjacent edges `(0,1)`, `(1,2)`, and `(2,3)`.
-/

namespace RNT.V2.Oracle

open scoped Matrix
open scoped BigOperators
open RNT.Algebra

/-- Exact rational four-site vectors. -/
abbrev Vec4 := Fin 4 → ℚ
/-- Exact rational four-by-four matrices. -/
abbrev Mat4 := Matrix (Fin 4) (Fin 4) ℚ

/-- The mass-shifted Dirichlet chain `tridiag(-1,3,-1)`. -/
def A0 : Mat4 :=
  !![3, -1, 0, 0;
     -1, 3, -1, 0;
     0, -1, 3, -1;
     0, 0, -1, 3]

/-- Unit spring perturbation on edge `(0,1)`. -/
def B0 : Mat4 :=
  !![1, -1, 0, 0;
     -1, 1, 0, 0;
     0, 0, 0, 0;
     0, 0, 0, 0]

/-- Unit spring perturbation on edge `(1,2)`. -/
def B1 : Mat4 :=
  !![0, 0, 0, 0;
     0, 1, -1, 0;
     0, -1, 1, 0;
     0, 0, 0, 0]

/-- Unit spring perturbation on edge `(2,3)`. -/
def B2 : Mat4 :=
  !![0, 0, 0, 0;
     0, 0, 0, 0;
     0, 0, 1, -1;
     0, 0, -1, 1]

/-- Exact inverse of `A0`. -/
def G0 : Mat4 :=
  !![21 / 55, 8 / 55, 3 / 55, 1 / 55;
     8 / 55, 24 / 55, 9 / 55, 3 / 55;
     3 / 55, 9 / 55, 24 / 55, 8 / 55;
     1 / 55, 3 / 55, 8 / 55, 21 / 55]

theorem G0_mul_A0 : G0 * A0 = 1 := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    norm_num [G0, A0, Matrix.mul_apply, dotProduct, Fin.sum_univ_succ]

/-- The exact load `b_i = 1 + (i+1)/5`. -/
def load : Vec4 := ![6 / 5, 7 / 5, 8 / 5, 9 / 5]

/-- Base response. -/
def x0 : Vec4 := ![43 / 55, 63 / 55, 69 / 55, 56 / 55]

/-- First response in edge direction `B0`. -/
def xB0 : Vec4 := ![52 / 605, -64 / 605, -24 / 605, -8 / 605]

/-- First response in edge direction `B1`. -/
def xB1 : Vec4 := ![6 / 605, 18 / 605, -18 / 605, -6 / 605]

/-- First response in edge direction `B2`. -/
def xB2 : Vec4 := ![-26 / 3025, -78 / 3025, -208 / 3025, 169 / 3025]

/-- Pairwise mixed response in directions `B0,B1`. -/
def xB0B1 : Vec4 := ![356 / 33275, 408 / 33275, -672 / 33275, -224 / 33275]

/-- Pairwise mixed response in directions `B0,B2`. -/
def xB0B2 : Vec4 := ![-516 / 166375, 1312 / 166375, 1592 / 166375, -936 / 166375]

/-- Pairwise mixed response in directions `B1,B2`. -/
def xB1B2 : Vec4 := ![-106 / 33275, -318 / 33275, 582 / 33275, -26 / 33275]

theorem base_equation : A0 *ᵥ x0 = load := by
  ext i
  fin_cases i <;> norm_num [A0, x0, load, Matrix.mulVec, dotProduct, Fin.sum_univ_succ]

theorem first_B0_equation : A0 *ᵥ xB0 = -(B0 *ᵥ x0) := by
  ext i
  fin_cases i <;>
    norm_num [A0, B0, xB0, x0, Matrix.mulVec, dotProduct, Fin.sum_univ_succ]

theorem first_B1_equation : A0 *ᵥ xB1 = -(B1 *ᵥ x0) := by
  ext i
  fin_cases i <;>
    norm_num [A0, B1, xB1, x0, Matrix.mulVec, dotProduct, Fin.sum_univ_succ]

theorem first_B2_equation : A0 *ᵥ xB2 = -(B2 *ᵥ x0) := by
  ext i
  fin_cases i <;>
    norm_num [A0, B2, xB2, x0, Matrix.mulVec, dotProduct, Fin.sum_univ_succ]

theorem mixed_B0_B1_equation :
    A0 *ᵥ xB0B1 = -(B0 *ᵥ xB1 + B1 *ᵥ xB0) := by
  ext i
  fin_cases i <;>
    norm_num [A0, B0, B1, xB0B1, xB0, xB1, Matrix.mulVec, dotProduct,
      Fin.sum_univ_succ]

theorem mixed_B0_B2_equation :
    A0 *ᵥ xB0B2 = -(B0 *ᵥ xB2 + B2 *ᵥ xB0) := by
  ext i
  fin_cases i <;>
    norm_num [A0, B0, B2, xB0B2, xB0, xB2, Matrix.mulVec, dotProduct,
      Fin.sum_univ_succ]

theorem mixed_B1_B2_equation :
    A0 *ᵥ xB1B2 = -(B1 *ᵥ xB2 + B2 *ᵥ xB1) := by
  ext i
  fin_cases i <;>
    norm_num [A0, B1, B2, xB1B2, xB1, xB2, Matrix.mulVec, dotProduct,
      Fin.sum_univ_succ]

theorem det_A0_ne_zero : A0.det ≠ 0 := by
  exact Matrix.det_ne_zero_of_left_inverse G0_mul_A0

theorem mulVec_A0_injective : Function.Injective (A0 *ᵥ ·) := by
  intro x y hxy
  apply sub_eq_zero.mp
  apply Matrix.eq_zero_of_mulVec_eq_zero det_A0_ne_zero
  simpa [Matrix.mulVec_sub] using sub_eq_zero.mpr hxy

theorem solution_unique {x rhs : Vec4} (hx : A0 *ᵥ x = rhs) :
    ∃! y : Vec4, A0 *ᵥ y = rhs := by
  refine ⟨x, hx, ?_⟩
  intro y hy
  exact mulVec_A0_injective (hy.trans hx.symm)

theorem x0_unique {x : Vec4} (h : A0 *ᵥ x = load) : x = x0 :=
  mulVec_A0_injective (h.trans base_equation.symm)

theorem xB0_unique {x : Vec4} (h : A0 *ᵥ x = -(B0 *ᵥ x0)) : x = xB0 :=
  mulVec_A0_injective (h.trans first_B0_equation.symm)

theorem xB1_unique {x : Vec4} (h : A0 *ᵥ x = -(B1 *ᵥ x0)) : x = xB1 :=
  mulVec_A0_injective (h.trans first_B1_equation.symm)

theorem xB2_unique {x : Vec4} (h : A0 *ᵥ x = -(B2 *ᵥ x0)) : x = xB2 :=
  mulVec_A0_injective (h.trans first_B2_equation.symm)

theorem xB0B1_unique {x : Vec4}
    (h : A0 *ᵥ x = -(B0 *ᵥ xB1 + B1 *ᵥ xB0)) : x = xB0B1 :=
  mulVec_A0_injective (h.trans mixed_B0_B1_equation.symm)

theorem xB0B2_unique {x : Vec4}
    (h : A0 *ᵥ x = -(B0 *ᵥ xB2 + B2 *ᵥ xB0)) : x = xB0B2 :=
  mulVec_A0_injective (h.trans mixed_B0_B2_equation.symm)

theorem xB1B2_unique {x : Vec4}
    (h : A0 *ᵥ x = -(B1 *ᵥ xB2 + B2 *ᵥ xB1)) : x = xB1B2 :=
  mulVec_A0_injective (h.trans mixed_B1_B2_equation.symm)

/-- The complete seven-channel exact rational response equilibrium. -/
def exactResponseEquilibriumQ : Response Vec4
  | .one => x0
  | .eps1 => xB0
  | .eps2 => xB1
  | .theta => xB2
  | .eps1eps2 => xB0B1
  | .eps1theta => xB0B2
  | .eps2theta => xB1B2

/-- Real state space carrying all seven response channels at all four sites. -/
abbrev ExactResponseState := NilpotentDGBasis → Fin 4 → ℝ

/-- The exact rational response equilibrium embedded coordinatewise into `ℝ`. -/
def exactResponseEquilibrium : ExactResponseState :=
  fun b i => (exactResponseEquilibriumQ b i : ℝ)

/-- Coordinatewise affine half-step toward a seven-channel response equilibrium. -/
noncomputable def exactResponseStep (xHat u : ExactResponseState) : ExactResponseState :=
  fun b i => (u b i + xHat b i) / 2

lemma continuous_exactResponseStep (xHat : ExactResponseState) :
    Continuous (exactResponseStep xHat) := by
  apply continuous_pi
  intro b
  apply continuous_pi
  intro i
  have hbi : Continuous (fun u : ExactResponseState => u b i) :=
    (continuous_apply i).comp (continuous_apply b)
  exact (hbi.add continuous_const).div_const 2

/-- Forward flow on the complete exact response state. -/
noncomputable def exactResponseFlow : Flow ℕ ExactResponseState :=
  Flow.fromIter (continuous_exactResponseStep exactResponseEquilibrium)

@[simp] theorem exactResponseStep_fixed :
    exactResponseStep exactResponseEquilibrium exactResponseEquilibrium =
      exactResponseEquilibrium := by
  funext b i
  simp [exactResponseStep]

theorem exactResponseStep_ne_self {u : ExactResponseState}
    (h : u ≠ exactResponseEquilibrium) :
    exactResponseStep exactResponseEquilibrium u ≠ u := by
  intro heq
  apply h
  funext b i
  have hbi := congrArg (fun z : ExactResponseState => z b i) heq
  dsimp [exactResponseStep] at hbi
  linarith

/-- Closed form for the full seven-channel response flow. -/
theorem exactResponseFlow_iterate (u : ExactResponseState) (n : ℕ) :
    exactResponseFlow n u = fun b i =>
      exactResponseEquilibrium b i +
        (u b i - exactResponseEquilibrium b i) * ((1 / 2 : ℝ) ^ n) := by
  change (exactResponseStep exactResponseEquilibrium)^[n] u = _
  induction n generalizing u with
  | zero => simp
  | succ n ih =>
      rw [Function.iterate_succ_apply, ih, pow_succ]
      funext b i
      dsimp [exactResponseStep]
      ring

@[simp] theorem exactResponseFlow_fixed (n : ℕ) :
    exactResponseFlow n exactResponseEquilibrium = exactResponseEquilibrium := by
  rw [exactResponseFlow_iterate]
  funext b i
  ring

/-- Squared Euclidean energy across all sites and all seven response channels. -/
def exactResponseEnergy (u : ExactResponseState) : ℝ :=
  ∑ b, ∑ i, (u b i - exactResponseEquilibrium b i) ^ 2

/-- One full-state response step divides the exact energy by four. -/
theorem exactResponseEnergy_step (u : ExactResponseState) :
    exactResponseEnergy (exactResponseStep exactResponseEquilibrium u) =
      exactResponseEnergy u / 4 := by
  unfold exactResponseEnergy
  simp_rw [exactResponseStep]
  have hterm (b : NilpotentDGBasis) (i : Fin 4) :
      ((u b i + exactResponseEquilibrium b i) / 2 -
          exactResponseEquilibrium b i) ^ 2 =
        (u b i - exactResponseEquilibrium b i) ^ 2 / 4 := by
    ring
  simp_rw [hterm, Finset.sum_div]

/-- Every complete response trajectory converges to the exact rational oracle. -/
theorem exactResponseFlow_tendsto (u : ExactResponseState) :
    Filter.Tendsto (fun n : ℕ => exactResponseFlow n u) Filter.atTop
      (nhds exactResponseEquilibrium) := by
  rw [tendsto_pi_nhds]
  intro b
  rw [tendsto_pi_nhds]
  intro i
  simpa only [exactResponseFlow_iterate, relaxation_iterate_formula] using
    relaxation_tendsto (exactResponseEquilibrium b i) (u b i)

/-- One half-step toward an exact vector equilibrium. -/
def halfRelax (xHat u : Vec4) : Vec4 := (u + xHat) / 2

theorem halfRelax_fixed : halfRelax x0 x0 = x0 := by
  ext i
  fin_cases i <;> norm_num [halfRelax, x0]

/-- The first observable of the exact rational equilibrium, embedded in `ℝ`. -/
def certifiedScalarCenter : ℝ := x0 0

@[simp] theorem certifiedScalarCenter_value :
    certifiedScalarCenter = 43 / 55 := by
  norm_num [certifiedScalarCenter, x0]

/-- The public affine flow centered at a coefficient of the exact response oracle. -/
noncomputable def certifiedRelaxationFlow : Flow ℕ ℝ :=
  relaxationFlow certifiedScalarCenter

/-- The oracle-derived center is fixed by every time slice. -/
theorem certifiedRelaxationFlow_fixed (n : ℕ) :
    certifiedRelaxationFlow n certifiedScalarCenter = certifiedScalarCenter := by
  exact relaxationFlow_fixed certifiedScalarCenter n

end RNT.V2.Oracle
