import Mathlib.Analysis.Normed.Operator.BoundedLinearMaps

/-!
# Quantitative defect of an approximate symmetry

Exact equivariance makes a solution invariant.  This file records the
corresponding deterministic error identity when an invertible bounded linear
operator only approximately commutes with a bounded linear map `P` fixing the
right-hand side.  The result is generic analytic infrastructure: a small
commutator gives a small symmetry defect after multiplication by the inverse
operator norm.
-/

namespace RNT.V2

/-- The symmetry defect of a solved state is the inverse image of the
operator commutator. -/
theorem commutator_solution_defect
    {k V : Type*} [NontriviallyNormedField k]
    [SeminormedAddCommGroup V] [NormedSpace k V]
    (H : V ≃L[k] V) (P : V →L[k] V) {b x : V}
    (hx : H x = b) (hb : P b = b) :
    x - P x = H.symm
      ((P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P) x) := by
  apply H.injective
  simp only [map_sub, ContinuousLinearEquiv.apply_symm_apply,
    ContinuousLinearMap.sub_apply, ContinuousLinearMap.comp_apply]
  rw [hx]
  exact congrArg (fun y => y - H (P x))
    (hb.symm.trans (congrArg (fun y => P y) hx).symm)

/-- A commutator-norm bound for the defect of a solved state. -/
theorem commutator_solution_defect_norm_le
    {k V : Type*} [NontriviallyNormedField k]
    [SeminormedAddCommGroup V] [NormedSpace k V]
    (H : V ≃L[k] V) (P : V →L[k] V) {b x : V}
    (hx : H x = b) (hb : P b = b) :
    ‖x - P x‖ ≤
      ‖H.symm.toContinuousLinearMap‖ *
        ‖P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P‖ * ‖x‖ := by
  rw [commutator_solution_defect H P hx hb]
  calc
    ‖H.symm ((P.comp H.toContinuousLinearMap -
        H.toContinuousLinearMap.comp P) x)‖
        ≤ ‖H.symm.toContinuousLinearMap‖ *
            ‖(P.comp H.toContinuousLinearMap -
              H.toContinuousLinearMap.comp P) x‖ :=
          H.symm.toContinuousLinearMap.le_opNorm _
    _ ≤ ‖H.symm.toContinuousLinearMap‖ *
          (‖P.comp H.toContinuousLinearMap -
            H.toContinuousLinearMap.comp P‖ * ‖x‖) := by
          exact mul_le_mul_of_nonneg_left
            ((P.comp H.toContinuousLinearMap -
              H.toContinuousLinearMap.comp P).le_opNorm x)
            (norm_nonneg _)
    _ = _ := by ring

/-- The same bound specialized to the unique solution `H⁻¹ b`. -/
theorem inverse_solution_defect_norm_le
    {k V : Type*} [NontriviallyNormedField k]
    [SeminormedAddCommGroup V] [NormedSpace k V]
    (H : V ≃L[k] V) (P : V →L[k] V) (b : V)
    (hb : P b = b) :
    ‖H.symm b - P (H.symm b)‖ ≤
      ‖H.symm.toContinuousLinearMap‖ *
        ‖P.comp H.toContinuousLinearMap - H.toContinuousLinearMap.comp P‖ *
          ‖H.symm b‖ := by
  exact commutator_solution_defect_norm_le H P (H.apply_symm_apply b) hb

end RNT.V2
