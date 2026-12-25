import RNT.V2.Algebra.OccupationConvolution
import Mathlib.Tactic.FieldSimp

/-!
# Closed occupation recurrence for star compliance

The coefficient formula and recurrence in this file are defined independently
of dense tensor encoding.  They provide the exact rational evaluator that the
later dense-to-occupation bridge identifies with the physical compliance.
-/

open scoped BigOperators

namespace RNT.V2

/-- First weighted Pascal identity used by the response recurrence. -/
theorem choose_pred_weight_right {r l : ℕ} (hr : 0 < r) :
    r * Nat.choose (r - 1) l = (r - l) * Nat.choose r l := by
  have h := Nat.choose_mul_succ_eq (r - 1) l
  have hrp : r - 1 + 1 = r := by omega
  rw [hrp] at h
  simpa [Nat.mul_comm] using h

/-- Second weighted Pascal identity, for a positive split count. -/
theorem choose_pred_weight_left {r l : ℕ}
    (hr : 0 < r) (hl : 0 < l) :
    r * Nat.choose (r - 1) (l - 1) = l * Nat.choose r l := by
  have h := Nat.succ_mul_choose_eq (r - 1) (l - 1)
  have hrp : (r - 1).succ = r := by omega
  have hlp : (l - 1).succ = l := by omega
  rw [hrp, hlp] at h
  simpa [Nat.mul_comm] using h

/-- The exact local predecessor count for a positive split degree. -/
theorem star_weighted_choose_identity {m r l : ℕ}
    (hrm : r ≤ m) (hl : 0 < l) (hlr : l ≤ r) :
    Nat.choose r l * (m + l) =
      (m - r) * Nat.choose r l +
        r * Nat.choose (r - 1) l +
        2 * r * Nat.choose (r - 1) (l - 1) := by
  have hr : 0 < r := lt_of_lt_of_le hl hlr
  rw [choose_pred_weight_right hr]
  have htwo : 2 * r * Nat.choose (r - 1) (l - 1) =
      2 * (l * Nat.choose r l) := by
    rw [mul_assoc, choose_pred_weight_left hr hl]
  rw [htwo]
  have harith : (m - r) + (r - l) + 2 * l = m + l := by omega
  calc
    Nat.choose r l * (m + l) =
        ((m - r) + (r - l) + 2 * l) * Nat.choose r l := by
      rw [harith, Nat.mul_comm]
    _ = (m - r) * Nat.choose r l +
        (r - l) * Nat.choose r l +
        2 * (l * Nat.choose r l) := by ring

/-- One summand of the ordered expansion count. -/
def starRawTerm (q : ℚ) (m r l : ℕ) : ℚ :=
  (Nat.choose r l : ℚ) * q ^ (m + l) *
    (Nat.factorial (m + l) : ℚ)

/-- The ordered expansion polynomial before the physical prefactor. -/
def starRawSum (q : ℚ) (m r : ℕ) : ℚ :=
  ∑ l ∈ Finset.range (r + 1), starRawTerm q m r l

/-- Binomial support makes every out-of-range raw term vanish. -/
theorem starRawTerm_eq_zero_of_lt (q : ℚ) (m : ℕ) {r l : ℕ}
    (h : r < l) : starRawTerm q m r l = 0 := by
  simp [starRawTerm, Nat.choose_eq_zero_of_lt h]

/-- Split the raw sum into its zero term and positive split degrees. -/
theorem starRawSum_eq_shifted_add_zero (q : ℚ) (m r : ℕ) :
    (∑ j ∈ Finset.range r, starRawTerm q m r (j + 1)) +
        starRawTerm q m r 0 = starRawSum q m r := by
  unfold starRawSum
  exact (Finset.sum_range_succ' (starRawTerm q m r) r).symm

/-- Extending the predecessor sum by its first impossible degree changes
nothing. -/
theorem starRawSum_pred_eq_shifted_add_zero (q : ℚ) (m : ℕ)
    {r : ℕ} (hr : 0 < r) :
    (∑ j ∈ Finset.range r, starRawTerm q m (r - 1) (j + 1)) +
        starRawTerm q m (r - 1) 0 = starRawSum q m (r - 1) := by
  rw [← Finset.sum_range_succ' (starRawTerm q m (r - 1)) r]
  rw [Finset.sum_range_succ]
  rw [starRawTerm_eq_zero_of_lt q m (by omega : r - 1 < r)]
  simp only [add_zero]
  unfold starRawSum
  rw [show r - 1 + 1 = r by omega]

/-- Direct range form of a predecessor raw sum. -/
theorem starRawSum_pred_eq_direct (q : ℚ) (m : ℕ)
    {r : ℕ} (hr : 0 < r) :
    starRawSum q m (r - 1) =
      ∑ j ∈ Finset.range r, starRawTerm q m (r - 1) j := by
  unfold starRawSum
  rw [show r - 1 + 1 = r by omega]

/-- Positive split-degree summands satisfy the three-predecessor recurrence. -/
theorem starRawTerm_recurrence_pos (q : ℚ) {m r l : ℕ}
    (hm : 0 < m) (hrm : r ≤ m) (hl : 0 < l) (hlr : l ≤ r) :
    starRawTerm q m r l =
      q * ((m - r : ℕ) * starRawTerm q (m - 1) r l +
        r * starRawTerm q (m - 1) (r - 1) l +
        2 * r * starRawTerm q m (r - 1) (l - 1)) := by
  have hk1 : m - 1 + l + 1 = m + l := by omega
  have hbase : m + (l - 1) = m - 1 + l := by omega
  have hfac : Nat.factorial (m + l) =
      (m + l) * Nat.factorial (m - 1 + l) := by
    conv_lhs => rw [← hk1, Nat.factorial_succ]
    rw [hk1]
  have hpow1 : q ^ (m + l) = q * q ^ (m - 1 + l) := by
    conv_lhs => rw [← hk1, pow_succ]
    ring
  have hcombQ : (Nat.choose r l : ℚ) * (m + l : ℚ) =
      (m - r : ℕ) * (Nat.choose r l : ℚ) +
        r * (Nat.choose (r - 1) l : ℚ) +
        2 * r * (Nat.choose (r - 1) (l - 1) : ℚ) := by
    exact_mod_cast star_weighted_choose_identity hrm hl hlr
  unfold starRawTerm
  rw [hfac]
  push_cast
  rw [hpow1]
  rw [hbase]
  linear_combination
    (q * q ^ (m - 1 + l) *
      (Nat.factorial (m - 1 + l) : ℚ)) * hcombQ

/-- Split degree zero has only the nonmixed and direct-mixed predecessors. -/
theorem starRawTerm_recurrence_zero (q : ℚ) {m r : ℕ}
    (hm : 0 < m) (hrm : r ≤ m) :
    starRawTerm q m r 0 =
      q * ((m - r : ℕ) * starRawTerm q (m - 1) r 0 +
        r * starRawTerm q (m - 1) (r - 1) 0) := by
  have hm1 : m - 1 + 1 = m := by omega
  have hfac : Nat.factorial m = m * Nat.factorial (m - 1) := by
    conv_lhs => rw [← hm1, Nat.factorial_succ]
    rw [hm1]
  have hpow : q ^ m = q * q ^ (m - 1) := by
    conv_lhs => rw [← hm1, pow_succ]
    ring
  have hsplitQ : (m : ℚ) = (m - r : ℕ) + r := by
    exact_mod_cast (Nat.sub_add_cancel hrm).symm
  unfold starRawTerm
  simp only [Nat.choose_zero_right, add_zero]
  rw [hfac]
  push_cast
  rw [hpow]
  linear_combination
    (q * q ^ (m - 1) * (Nat.factorial (m - 1) : ℚ)) * hsplitQ

/-- Raw recurrence when no target cell is mixed. -/
theorem starRawSum_recurrence_zero_mixed (q : ℚ) {m : ℕ} (hm : 0 < m) :
    starRawSum q m 0 =
      q * (m * starRawSum q (m - 1) 0) := by
  simpa [starRawSum] using
    (starRawTerm_recurrence_zero q hm (Nat.zero_le m))

/-- Universal ordered-count recurrence for every nonconstant target. -/
theorem starRawSum_recurrence (q : ℚ) {m r : ℕ}
    (hm : 0 < m) (hrm : r ≤ m) :
    starRawSum q m r =
      q * ((m - r : ℕ) * starRawSum q (m - 1) r +
        r * starRawSum q (m - 1) (r - 1) +
        2 * r * starRawSum q m (r - 1)) := by
  by_cases hr0 : r = 0
  · subst r
    simpa using starRawSum_recurrence_zero_mixed q hm
  · have hr : 0 < r := Nat.pos_of_ne_zero hr0
    rw [← starRawSum_eq_shifted_add_zero q m r]
    rw [← starRawSum_eq_shifted_add_zero q (m - 1) r]
    rw [← starRawSum_pred_eq_shifted_add_zero q (m - 1) hr]
    rw [starRawSum_pred_eq_direct q m hr]
    have hsum :
        (∑ j ∈ Finset.range r, starRawTerm q m r (j + 1)) =
          ∑ j ∈ Finset.range r,
            q * ((m - r : ℕ) * starRawTerm q (m - 1) r (j + 1) +
              r * starRawTerm q (m - 1) (r - 1) (j + 1) +
              2 * r * starRawTerm q m (r - 1) j) := by
      apply Finset.sum_congr rfl
      intro j hj
      apply starRawTerm_recurrence_pos q hm hrm
      · omega
      · have hjr : j < r := Finset.mem_range.mp hj
        omega
    rw [hsum, starRawTerm_recurrence_zero q hm hrm]
    simp only [mul_add, Finset.sum_add_distrib, ← Finset.mul_sum]
    ring

/-- The scalar center coefficient `(n+2)/2` of the star Schur complement. -/
def starCenterScalar (n : ℕ) : ℚ := ((n : ℚ) + 2) / 2

/-- Closed common-word coefficient, stated independently of occupation
encoding. -/
def starClosedCoefficient (n m r : ℕ) : ℚ :=
  2 / ((n : ℚ) + 2) *
    starRawSum (-1 / (2 * ((n : ℚ) + 2))) m r

/-- Radial coordinate action predicted for multiplication by
`Z = ∑_i (x_i + y_i + x_i*y_i)`.

The three coefficients count, respectively, nonmixed target cells, direct
mixed predecessors, and the two ordered ways to complete a mixed cell. -/
def starRadialZAction (F : ℕ → ℕ → ℚ) (m r : ℕ) : ℚ :=
  (m - r : ℕ) * F (m - 1) r +
    r * F (m - 1) (r - 1) +
    2 * r * F m (r - 1)

/-- Expanded binomial-factorial presentation of the closed coefficient. -/
theorem starClosedCoefficient_eq_formula (n m r : ℕ) :
    starClosedCoefficient n m r =
      2 / ((n : ℚ) + 2) *
        ∑ l ∈ Finset.range (r + 1),
          (Nat.choose r l : ℚ) *
            (-1 / (2 * ((n : ℚ) + 2))) ^ (m + l) *
              (Nat.factorial (m + l) : ℚ) := by
  rfl

/-- Constant coefficient of the inverse equation. -/
theorem starClosedCoefficient_base (n : ℕ) :
    starCenterScalar n * starClosedCoefficient n 0 0 = 1 := by
  have hd : (n : ℚ) + 2 ≠ 0 := by positivity
  simp [starCenterScalar, starClosedCoefficient, starRawSum, starRawTerm]
  field_simp [hd]

/-- Zero-leaf specialization: both the Schur scalar and compliance are one. -/
theorem starClosedCoefficient_zero :
    starCenterScalar 0 = 1 ∧ starClosedCoefficient 0 0 0 = 1 := by
  norm_num [starCenterScalar, starClosedCoefficient, starRawSum, starRawTerm]

/-- Exact inverse recurrence for every nonconstant valid occupation. -/
theorem starClosedCoefficient_recurrence (n : ℕ) {m r : ℕ}
    (hm : 0 < m) (hrm : r ≤ m) :
    starCenterScalar n * starClosedCoefficient n m r +
      (1 / 4 : ℚ) *
        ((m - r : ℕ) * starClosedCoefficient n (m - 1) r +
          r * starClosedCoefficient n (m - 1) (r - 1) +
          2 * r * starClosedCoefficient n m (r - 1)) = 0 := by
  have hd : (n : ℚ) + 2 ≠ 0 := by positivity
  have hraw := starRawSum_recurrence
    (-1 / (2 * ((n : ℚ) + 2))) hm hrm
  calc
    starCenterScalar n * starClosedCoefficient n m r +
        (1 / 4 : ℚ) *
          ((m - r : ℕ) * starClosedCoefficient n (m - 1) r +
            r * starClosedCoefficient n (m - 1) (r - 1) +
            2 * r * starClosedCoefficient n m (r - 1)) =
      starRawSum (-1 / (2 * ((n : ℚ) + 2))) m r -
        (-1 / (2 * ((n : ℚ) + 2))) *
          ((m - r : ℕ) *
              starRawSum (-1 / (2 * ((n : ℚ) + 2))) (m - 1) r +
            r * starRawSum (-1 / (2 * ((n : ℚ) + 2)))
              (m - 1) (r - 1) +
            2 * r * starRawSum (-1 / (2 * ((n : ℚ) + 2)))
              m (r - 1)) := by
        unfold starCenterScalar starClosedCoefficient
        rw [Nat.cast_sub hrm]
        field_simp [hd]
        ring
    _ = 0 := by rw [hraw]; ring

/-- Unified coefficient equation `D * F = 1`: the right side is the Kronecker
delta at the constant occupation. -/
theorem starClosedCoefficient_inverse_equation (n m r : ℕ) (hrm : r ≤ m) :
    starCenterScalar n * starClosedCoefficient n m r +
      (1 / 4 : ℚ) *
        ((m - r : ℕ) * starClosedCoefficient n (m - 1) r +
          r * starClosedCoefficient n (m - 1) (r - 1) +
          2 * r * starClosedCoefficient n m (r - 1)) =
      if m = 0 ∧ r = 0 then 1 else 0 := by
  by_cases hm : m = 0
  · subst m
    have hr : r = 0 := by omega
    subst r
    simpa using starClosedCoefficient_base n
  · rw [if_neg (by simp [hm])]
    exact starClosedCoefficient_recurrence n (Nat.pos_of_ne_zero hm) hrm

/-- Operator form of the same inverse equation. -/
theorem starClosedCoefficient_radial_inverse_equation
    (n m r : ℕ) (hrm : r ≤ m) :
    starCenterScalar n * starClosedCoefficient n m r +
      (1 / 4 : ℚ) *
        starRadialZAction (starClosedCoefficient n) m r =
      if m = 0 ∧ r = 0 then 1 else 0 := by
  exact starClosedCoefficient_inverse_equation n m r hrm

/-- Explicit nonconstant values entering the two-leaf mixed canary. -/
theorem starClosedCoefficient_two_values :
    starClosedCoefficient 2 2 1 = 5 / 512 ∧
      starClosedCoefficient 2 1 1 = -3 / 64 ∧
      starClosedCoefficient 2 1 0 = -1 / 16 ∧
      starClosedCoefficient 2 2 0 = 1 / 64 := by
  norm_num [starClosedCoefficient, starRawSum, starRawTerm,
    Finset.sum_range_succ, Nat.factorial]

/-- Numerical instance of the three-predecessor recurrence. -/
theorem starClosedCoefficient_two_recurrence_canary :
    starCenterScalar 2 * starClosedCoefficient 2 2 1 +
      (1 / 4 : ℚ) *
        (starClosedCoefficient 2 1 1 +
          starClosedCoefficient 2 1 0 +
          2 * starClosedCoefficient 2 2 0) = 0 := by
  simpa using starClosedCoefficient_recurrence 2 (m := 2) (r := 1)
    (by omega) (by omega)

/-- Exact three-leaf rational oracle, compressed to the ten valid `(m,r)`
classes rather than enumerating all twenty four-state occupations. -/
theorem starClosedCoefficient_three_table :
    starClosedCoefficient 3 0 0 = 2 / 5 ∧
      starClosedCoefficient 3 1 0 = -1 / 25 ∧
      starClosedCoefficient 3 1 1 = -4 / 125 ∧
      starClosedCoefficient 3 2 0 = 1 / 125 ∧
      starClosedCoefficient 3 2 1 = 7 / 1250 ∧
      starClosedCoefficient 3 2 2 = 13 / 3125 ∧
      starClosedCoefficient 3 3 0 = -3 / 1250 ∧
      starClosedCoefficient 3 3 1 = -9 / 6250 ∧
      starClosedCoefficient 3 3 2 = -3 / 3125 ∧
      starClosedCoefficient 3 3 3 = -21 / 31250 := by
  norm_num [starClosedCoefficient, starRawSum, starRawTerm,
    Finset.sum_range_succ, Nat.factorial]

end RNT.V2
