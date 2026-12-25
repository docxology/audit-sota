import RNT.V2.Algebra.Model
import Mathlib.Algebra.Polynomial.Taylor

namespace RNT.V2

open Polynomial

/-- Local commutative-ring witness for polynomial evaluation. -/
local instance polynomialCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- The `k`th Hasse–Taylor coefficient of `p` at `x`, as a complex-linear map. -/
noncomputable def polynomialTaylorCoeff (x : ℂ) (k : ℕ) :
    ℂ[X] →ₗ[ℂ] ℂ :=
  (Polynomial.leval x).comp (Polynomial.hasseDeriv k)

@[simp] theorem polynomialTaylorCoeff_apply (x : ℂ) (k : ℕ) (p : ℂ[X]) :
    polynomialTaylorCoeff x k p = (Polynomial.hasseDeriv k p).eval x :=
  rfl

theorem eval₂_eq_orderTwo_of_cube_eq_zero
    {R S : Type*} [CommRing R] [CommRing S]
    (f : R →+* S) (p : R[X]) (n : S) (hn : n ^ 3 = 0) :
    p.eval₂ f n =
      f (p.coeff 0) + f (p.coeff 1) * n + f (p.coeff 2) * n ^ 2 := by
  induction p using Polynomial.induction_on' with
  | add p q hp hq =>
      simp only [Polynomial.eval₂_add, hp, hq, Polynomial.coeff_add,
        map_add]
      ring
  | monomial k a =>
      rcases k with _ | _ | _ | k
      · simp [Polynomial.coeff_monomial]
      · simp [Polynomial.coeff_monomial]
      · simp [Polynomial.coeff_monomial, pow_two]
      · have hk : n ^ (k + 3) = 0 :=
          pow_eq_zero_of_le (by omega) hn
        simp [Polynomial.eval₂_monomial, Polynomial.coeff_monomial, hk,
          Nat.succ_eq_add_one, Nat.add_assoc]

/-- Exact Hasse–Taylor evaluation on the cube-zero response ideal. -/
theorem polynomial_aeval_taylor_order_two
    (p : ℂ[X]) (x : ℂ) (n : ResponseAlgebra)
    (hn : n ∈ responseIdeal) :
    Polynomial.aeval (algebraMap ℂ ResponseAlgebra x + n) p =
      algebraMap ℂ ResponseAlgebra (polynomialTaylorCoeff x 0 p) +
        algebraMap ℂ ResponseAlgebra (polynomialTaylorCoeff x 1 p) * n +
        algebraMap ℂ ResponseAlgebra (polynomialTaylorCoeff x 2 p) * n ^ 2 := by
  have hn3 : n ^ 3 = 0 := by
    simpa [pow_succ, pow_two] using
      (responseIdeal_mul_three_eq_zero hn hn hn)
  rw [Polynomial.aeval_def, add_comm]
  calc
    p.eval₂ (algebraMap ℂ ResponseAlgebra)
          (n + algebraMap ℂ ResponseAlgebra x) =
        (p.comp (Polynomial.X + Polynomial.C x)).eval₂
          (algebraMap ℂ ResponseAlgebra) n := by
            rw [Polynomial.eval₂_comp']
            simp
    _ = (Polynomial.taylor x p).eval₂
          (algebraMap ℂ ResponseAlgebra) n := rfl
    _ = _ := by
      rw [eval₂_eq_orderTwo_of_cube_eq_zero
        (algebraMap ℂ ResponseAlgebra) (Polynomial.taylor x p) n hn3]
      simp only [Polynomial.taylor_coeff, polynomialTaylorCoeff_apply]


end RNT.V2
