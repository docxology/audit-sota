import RNT.V2.Algebra.DimensionCanaries
import Mathlib.Data.Nat.Choose.Bounds
import Mathlib.Algebra.Order.Monoid.Unbundled.Pow

/-!
# All-degree growth of exact response carriers

The dense `B4` tensor carrier has dimension `4^n`, whereas its permutation-
occupation and star-radial carriers have dimensions `choose (n + 3) 3` and
`choose (n + 2) 2`.  This file proves both the named ten-thousand threshold
and the stronger threshold-independent statement that the corresponding
coordinate-count ratios are unbounded.

These are cardinality theorems.  They do not identify coordinate ratio with
wall time, memory use, or universal algorithmic acceleration.
-/

namespace RNT.V2

private lemma cube_step (n : ℕ) (hn : 1 ≤ n) :
    (n + 4) ^ 3 < 2 * (n + 3) ^ 3 := by
  have h' : ((n : ℤ) + 4) ^ 3 < 2 * (((n : ℤ) + 3) ^ 3) := by
    have hn' : (1 : ℤ) ≤ n := by exact_mod_cast hn
    have hpoly :
        2 * (((n : ℤ) + 3) ^ 3) - ((n : ℤ) + 4) ^ 3 =
          (n : ℤ) ^ 3 + 6 * (n : ℤ) ^ 2 + 6 * (n : ℤ) - 10 := by
      ring_nf
    have hpos : 0 < (n : ℤ) ^ 3 + 6 * (n : ℤ) ^ 2 + 6 * (n : ℤ) - 10 := by
      nlinarith
    nlinarith [hpos, hpoly]
  exact_mod_cast h'

private lemma square_step (n : ℕ) (hn : 1 ≤ n) :
    (n + 3) ^ 2 < 2 * (n + 2) ^ 2 := by
  have h' : ((n : ℤ) + 3) ^ 2 < 2 * (((n : ℤ) + 2) ^ 2) := by
    have hn' : (1 : ℤ) ≤ n := by exact_mod_cast hn
    have hpoly :
        2 * (((n : ℤ) + 2) ^ 2) - ((n : ℤ) + 3) ^ 2 =
          (n : ℤ) ^ 2 + 2 * (n : ℤ) - 1 := by
      ring_nf
    have hpos : 0 < (n : ℤ) ^ 2 + 2 * (n : ℤ) - 1 := by
      nlinarith
    nlinarith [hpos, hpoly]
  exact_mod_cast h'

private theorem cubic_lt_two_pow (n : ℕ) (hn : 12 ≤ n) :
    (n + 3) ^ 3 < 2 ^ n := by
  refine Nat.le_induction ?_ ?_ n hn
  · norm_num
  · intro m hm ih
    have hm1 : 1 ≤ m := le_trans (by norm_num) hm
    calc
      (m + 4) ^ 3 < 2 * (m + 3) ^ 3 := cube_step m hm1
      _ < 2 * 2 ^ m := Nat.mul_lt_mul_of_pos_left ih (by norm_num)
      _ = 2 ^ (m + 1) := by rw [Nat.pow_succ, Nat.mul_comm]

private theorem square_lt_two_pow (n : ℕ) (hn : 7 ≤ n) :
    (n + 2) ^ 2 < 2 ^ n := by
  refine Nat.le_induction ?_ ?_ n hn
  · norm_num
  · intro m hm ih
    have hm1 : 1 ≤ m := le_trans (by norm_num) hm
    calc
      (m + 3) ^ 2 < 2 * (m + 2) ^ 2 := square_step m hm1
      _ < 2 * 2 ^ m := Nat.mul_lt_mul_of_pos_left ih (by norm_num)
      _ = 2 ^ (m + 1) := by rw [Nat.pow_succ, Nat.mul_comm]

private theorem choose_three_lt_two_pow (n : ℕ) (hn : 12 ≤ n) :
    Nat.choose (n + 3) 3 < 2 ^ n :=
  lt_of_le_of_lt (Nat.choose_le_pow (n + 3) 3) (cubic_lt_two_pow n hn)

private theorem choose_two_shift_lt_two_pow (n : ℕ) (hn : 7 ≤ n) :
    Nat.choose (n + 2) 2 < 2 ^ n :=
  lt_of_le_of_lt (Nat.choose_le_pow (n + 2) 2) (square_lt_two_pow n hn)

/-- Beyond the release threshold, one Pascal step grows the cubic occupation
count by at most a factor of two. -/
theorem choose_three_step_le_two (n : ℕ) (hn : 11 ≤ n) :
    Nat.choose (n + 4) 3 ≤ 2 * Nat.choose (n + 3) 3 := by
  rw [Nat.choose_succ_succ' (n + 3) 2]
  have hmono : Nat.choose (n + 3) 2 ≤ Nat.choose (n + 3) 3 := by
    have hhalf : 2 < (n + 3) / 2 := by omega
    simpa using
      (Nat.choose_le_succ_of_lt_half_left (r := 2) (n := n + 3) hhalf)
  calc
    Nat.choose (n + 3) 2 + Nat.choose (n + 3) 3
        ≤ Nat.choose (n + 3) 3 + Nat.choose (n + 3) 3 :=
          Nat.add_le_add hmono le_rfl
    _ = 2 * Nat.choose (n + 3) 3 := by ring

/-- The release's `10 000` coordinate threshold holds at every degree from
eleven onward, not only at the benchmark endpoint. -/
theorem dense_to_occupation_ratio_gt_ten_thousand_of_ge_eleven
    (n : ℕ) (hn : 11 ≤ n) :
    10000 * Nat.choose (n + 3) 3 < 4 ^ n := by
  refine Nat.le_induction ?_ ?_ n hn
  · simpa using dense_to_occupation_ratio_gt_ten_thousand
  · intro m hm ih
    calc
      10000 * Nat.choose (m + 4) 3
          ≤ 10000 * (2 * Nat.choose (m + 3) 3) := by
            exact Nat.mul_le_mul_left _ (choose_three_step_le_two m hm)
      _ = 2 * (10000 * Nat.choose (m + 3) 3) := by ring
      _ < 2 * 4 ^ m := Nat.mul_lt_mul_of_pos_left ih (by norm_num)
      _ < 4 * 4 ^ m :=
        Nat.mul_lt_mul_of_pos_right (by norm_num : 2 < 4) (pow_pos (by norm_num) _)
      _ = 4 ^ (m + 1) := by rw [Nat.pow_succ, Nat.mul_comm]

/-- Every finite dense-to-occupation coordinate threshold is eventually
exceeded.  This division-free formulation is the exact natural-number meaning
of an unbounded ratio. -/
theorem dense_to_occupation_coordinate_ratio_unbounded (K : ℕ) :
    ∃ N : ℕ, ∀ n ≥ N,
      K * Nat.choose (n + 3) 3 < 4 ^ n := by
  refine ⟨max 12 (K + 1), ?_⟩
  intro n hn
  have h12 : 12 ≤ n := le_trans (Nat.le_max_left 12 (K + 1)) hn
  have hK1 : K + 1 ≤ n := le_trans (Nat.le_max_right 12 (K + 1)) hn
  have hK : K < 2 ^ n := by
    have hKn : K < n := lt_of_lt_of_le (Nat.lt_succ_self K) hK1
    exact lt_trans hKn Nat.lt_two_pow_self
  have hchoose : Nat.choose (n + 3) 3 < 2 ^ n :=
    choose_three_lt_two_pow n h12
  calc
    K * Nat.choose (n + 3) 3 < 2 ^ n * 2 ^ n :=
      Nat.mul_lt_mul_of_lt_of_lt hK hchoose
    _ = (2 * 2) ^ n := by simpa using (mul_pow 2 2 n).symm
    _ = 4 ^ n := by norm_num

/-- Every finite dense-to-radial coordinate threshold is eventually exceeded. -/
theorem dense_to_radial_coordinate_ratio_unbounded (K : ℕ) :
    ∃ N : ℕ, ∀ n ≥ N,
      K * Nat.choose (n + 2) 2 < 4 ^ n := by
  refine ⟨max 7 (K + 1), ?_⟩
  intro n hn
  have h7 : 7 ≤ n := le_trans (Nat.le_max_left 7 (K + 1)) hn
  have hK1 : K + 1 ≤ n := le_trans (Nat.le_max_right 7 (K + 1)) hn
  have hK : K < 2 ^ n := by
    have hKn : K < n := lt_of_lt_of_le (Nat.lt_succ_self K) hK1
    exact lt_trans hKn Nat.lt_two_pow_self
  have hchoose : Nat.choose (n + 2) 2 < 2 ^ n :=
    choose_two_shift_lt_two_pow n h7
  calc
    K * Nat.choose (n + 2) 2 < 2 ^ n * 2 ^ n :=
      Nat.mul_lt_mul_of_lt_of_lt hK hchoose
    _ = (2 * 2) ^ n := by simpa using (mul_pow 2 2 n).symm
    _ = 4 ^ n := by norm_num

/-- Even the second exact reduction, from occupation coordinates to radial
coordinates, has no finite family-level ratio ceiling. -/
theorem occupation_to_radial_coordinate_ratio_unbounded (K : ℕ) :
    ∃ N : ℕ, ∀ n ≥ N,
      K * Nat.choose (n + 2) 2 < Nat.choose (n + 3) 3 := by
  refine ⟨3 * K, ?_⟩
  intro n hn
  have hfactor : 3 * K < n + 3 := by omega
  have hpositive : 0 < Nat.choose (n + 2) 2 :=
    Nat.choose_pos (by omega)
  have hscaled :
      3 * (K * Nat.choose (n + 2) 2) <
        3 * Nat.choose (n + 3) 3 := by
    calc
      3 * (K * Nat.choose (n + 2) 2)
          = (3 * K) * Nat.choose (n + 2) 2 := by ring
      _ < (n + 3) * Nat.choose (n + 2) 2 :=
        Nat.mul_lt_mul_of_pos_right hfactor hpositive
      _ = Nat.choose (n + 3) 3 * 3 := by
        simpa only [Nat.succ_eq_add_one] using
          (Nat.succ_mul_choose_eq (n + 2) 2)
      _ = 3 * Nat.choose (n + 3) 3 := by ring
  exact lt_of_mul_lt_mul_left hscaled (by norm_num)

end RNT.V2
