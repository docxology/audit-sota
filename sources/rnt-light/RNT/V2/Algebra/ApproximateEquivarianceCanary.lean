import RNT.V2.Algebra.ApproximateEquivariance
import Mathlib.Topology.Algebra.Module.FiniteDimension
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

/-!
# Exact canary for approximate equivariance

This two-dimensional real example separates exact equivariance from a merely
small commutator.  The load is fixed by the averaging projection, while the
diagonal operator does not commute with it; consequently the exact solution
has a nonzero symmetry defect.  The final identity is a direct specialization
of `commutator_solution_defect`.
-/

noncomputable section

namespace RNT.V2.ApproximateCanary

/-- The two-dimensional real carrier used by the canary. -/
abbrev E := ℝ × ℝ

/-- The diagonal forward map `(x₁,x₂) ↦ (x₁,2x₂)`. -/
def Hlin : E →ₗ[ℝ] E where
  toFun v := (v.1, 2 * v.2)
  map_add' x y := by
    ext <;> simp [mul_add]
  map_smul' a v := by
    ext <;> simp
    ring

/-- The inverse diagonal map `(x₁,x₂) ↦ (x₁,x₂/2)`. -/
def HlinInv : E →ₗ[ℝ] E where
  toFun v := (v.1, (1 / 2 : ℝ) * v.2)
  map_add' x y := by
    ext <;> simp [mul_add]
  map_smul' a v := by
    ext <;> simp
    ring

private lemma Hlin_comp_HlinInv : Hlin.comp HlinInv = LinearMap.id := by
  ext <;> simp [Hlin, HlinInv]

private lemma HlinInv_comp_Hlin : HlinInv.comp Hlin = LinearMap.id := by
  ext <;> simp [Hlin, HlinInv]

/-- The continuous linear equivalence represented by `diag(1,2)`. -/
def H : E ≃L[ℝ] E :=
  (LinearEquiv.ofLinear Hlin HlinInv Hlin_comp_HlinInv HlinInv_comp_Hlin).toContinuousLinearEquiv

/-- The average functional `(x₁+x₂)/2`. -/
def avg : E →ₗ[ℝ] ℝ :=
  (1 / 2 : ℝ) • (LinearMap.fst ℝ ℝ ℝ + LinearMap.snd ℝ ℝ ℝ)

/-- Projection onto the diagonal line, represented by
`(1/2) [[1,1],[1,1]]`. -/
def P : E →L[ℝ] E := LinearMap.toContinuousLinearMap (avg.prod avg)

/-- The invariant load `(1,1)`. -/
def b : E := (1, 1)

/-- A coordinate vector witnessing a nonzero commutator. -/
def e0 : E := (1, 0)

/-- The exact solution `H⁻¹ b`. -/
def x : E := H.symm b

private lemma avg_apply (v : E) : avg v = (v.1 + v.2) / 2 := by
  simp [avg, div_eq_mul_inv]
  ring

private lemma P_apply (v : E) :
    P v = (((v.1 + v.2) / 2 : ℝ), ((v.1 + v.2) / 2 : ℝ)) := by
  ext <;> simp [P, avg_apply]

/-- The averaging projection fixes the chosen load exactly. -/
theorem load_fixed : P b = b := by
  ext <;> norm_num [P_apply, b]

private lemma x_coords : x = (1, (1 / 2 : ℝ)) := by
  ext <;> simp [x, b, H, HlinInv]

/-- The exact solution has symmetry defect `(1/4,-1/4)`. -/
theorem solution_defect_coords : x - P x = ((1 / 4 : ℝ), (-1 / 4 : ℝ)) := by
  ext <;> norm_num [P_apply, x_coords]

/-- The exact solution is not fixed by the averaging projection. -/
theorem solution_defect_ne_zero : x - P x ≠ 0 := by
  have hx1 : (x - P x).1 = (1 / 4 : ℝ) := by
    simp [solution_defect_coords]
  intro h
  rw [h] at hx1
  norm_num at hx1

/-- The operator/projection commutator sends `e₀` to `(0,-1/2)`. -/
theorem commutator_e0_coords :
    ((P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P) e0) =
      ((0 : ℝ), (-1 / 2 : ℝ)) := by
  ext <;> norm_num [P_apply, H, Hlin, e0]

/-- Exact equivariance fails: the operator/projection commutator is nonzero. -/
theorem commutator_ne_zero :
    (P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P) ≠ 0 := by
  have h2 :
      (((P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P) e0).2) =
        (-1 / 2 : ℝ) := by
    simp [commutator_e0_coords]
  intro h
  have h0 := congrArg (fun T => T e0) h
  have h1 := congrArg Prod.snd h0
  rw [h1] at h2
  norm_num at h2

private lemma solution_equation : H x = b := by
  simp [x]

/-- In this concrete non-equivariant system, the solution defect is exactly
the inverse image of the commutator applied to the solution. -/
theorem defect_identity :
    x - P x =
      H.symm ((P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P) x) := by
  simpa using RNT.V2.commutator_solution_defect H P solution_equation load_fixed

end RNT.V2.ApproximateCanary
