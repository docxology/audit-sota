import RNT.V2.Physics.StarRadialQuotient

/-!
# Fibres of the finite radial quotient

A radial state `(active, mixed)` fixes the zero and mixed occupation counts.
The remaining `active - mixed` single-active factors may be split between `x`
and `y` in exactly `active - mixed + 1` ways.  This file constructs that
equivalence and proves the fibre cardinality, making the `occupation → radial`
compression fully explicit.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- Local finite occupation witness used to enumerate radial fibres. -/
local instance radialFiberOccupationFinite (n : ℕ) : Fintype (Occupation n) :=
  occupationFintype n

/-- Occupations mapping to one chosen radial state. -/
abbrev StarRadialFiber {n : ℕ} (s : StarRadialState n) :=
  {a : Occupation n // occupationRadialState a = s}

theorem occupation_components_of_radialState_eq {n : ℕ}
    {a : Occupation n} {s : StarRadialState n}
    (h : occupationRadialState a = s) :
    a.1 0 = n - s.1.1 ∧
      a.1 3 = s.2.1 ∧
      a.1 1 + a.1 2 = s.1.1 - s.2.1 := by
  have ha : occupationActive a = s.1.1 := by
    exact congrArg (fun t : StarRadialState n => t.1.1) h
  have hm : occupationMixed a = s.2.1 := by
    exact congrArg (fun t : StarRadialState n => t.2.1) h
  have hsum := a.2
  rw [Fin.sum_univ_four] at hsum
  unfold occupationActive at ha
  unfold occupationMixed at hm
  omega

/-- The occupation with a prescribed split of the single-active count between
the `x` and `y` states. -/
def radialOccupationWithSplit {n : ℕ} (s : StarRadialState n)
    (k : Fin (s.1.1 - s.2.1 + 1)) : Occupation n :=
  ⟨fun i =>
      if i = 0 then n - s.1.1
      else if i = 1 then k.1
      else if i = 2 then s.1.1 - s.2.1 - k.1
      else s.2.1,
    by
      rw [Fin.sum_univ_four]
      have hactive : s.1.1 ≤ n := Nat.le_of_lt_succ s.1.2
      have hmixed : s.2.1 ≤ s.1.1 := Nat.le_of_lt_succ s.2.2
      have hk : k.1 ≤ s.1.1 - s.2.1 := Nat.le_of_lt_succ k.2
      simp
      omega⟩

@[simp] theorem radialOccupationWithSplit_zero {n : ℕ}
    (s : StarRadialState n) (k : Fin (s.1.1 - s.2.1 + 1)) :
    (radialOccupationWithSplit s k).1 0 = n - s.1.1 := by
  simp [radialOccupationWithSplit]

@[simp] theorem radialOccupationWithSplit_one {n : ℕ}
    (s : StarRadialState n) (k : Fin (s.1.1 - s.2.1 + 1)) :
    (radialOccupationWithSplit s k).1 1 = k.1 := by
  simp [radialOccupationWithSplit]

@[simp] theorem radialOccupationWithSplit_two {n : ℕ}
    (s : StarRadialState n) (k : Fin (s.1.1 - s.2.1 + 1)) :
    (radialOccupationWithSplit s k).1 2 = s.1.1 - s.2.1 - k.1 := by
  simp [radialOccupationWithSplit]

@[simp] theorem radialOccupationWithSplit_three {n : ℕ}
    (s : StarRadialState n) (k : Fin (s.1.1 - s.2.1 + 1)) :
    (radialOccupationWithSplit s k).1 3 = s.2.1 := by
  simp [radialOccupationWithSplit]

@[simp] theorem occupationRadialState_withSplit {n : ℕ}
    (s : StarRadialState n) (k : Fin (s.1.1 - s.2.1 + 1)) :
    occupationRadialState (radialOccupationWithSplit s k) = s := by
  have hactive :
      (occupationRadialState (radialOccupationWithSplit s k)).1 = s.1 := by
    apply Fin.ext
    change n - (n - s.1.1) = s.1.1
    have hs : s.1.1 ≤ n := Nat.le_of_lt_succ s.1.2
    omega
  apply Sigma.ext hactive
  apply (Fin.heq_ext_iff
    (congrArg (fun active : Fin (n + 1) => active.1 + 1) hactive)).2
  rfl

/-- A radial fibre is exactly the finite set of possible `x/y` splits of its
single-active count. -/
def radialOccupationFiberEquiv {n : ℕ} (s : StarRadialState n) :
    StarRadialFiber s ≃ Fin (s.1.1 - s.2.1 + 1) where
  toFun a := ⟨a.1.1 1, by
    have hc := occupation_components_of_radialState_eq a.2
    omega⟩
  invFun k := ⟨radialOccupationWithSplit s k,
    occupationRadialState_withSplit s k⟩
  left_inv a := by
    apply Subtype.ext
    apply Subtype.ext
    funext i
    have hc := occupation_components_of_radialState_eq a.2
    fin_cases i
    · simpa using hc.1.symm
    · simp [radialOccupationWithSplit]
    · simp [radialOccupationWithSplit]
      omega
    · simpa using hc.2.1.symm
  right_inv k := by
    apply Fin.ext
    simp [radialOccupationWithSplit]

/-- The exact number of occupation coordinates represented by one radial
coordinate. -/
theorem radialOccupationFiber_card {n : ℕ} (s : StarRadialState n) :
    Fintype.card (StarRadialFiber s) = s.1.1 - s.2.1 + 1 := by
  rw [Fintype.card_congr (radialOccupationFiberEquiv s)]
  simp

/-- Occupation coordinates decompose exactly into the disjoint fibres of the
radial quotient.  This equivalence records the quotient state together with
the original occupation as a witness in its fibre. -/
def occupationEquivRadialFiberSigma (n : ℕ) :
    Occupation n ≃ Σ s : StarRadialState n, StarRadialFiber s where
  toFun a := ⟨occupationRadialState a, ⟨a, rfl⟩⟩
  invFun x := x.2.1
  left_inv _ := rfl
  right_inv x := by
    rcases x with ⟨s, a, ha⟩
    cases ha
    rfl

/-- Summing the exact sizes of all radial fibres recovers the cardinality of
the full occupation carrier.  The many-to-one radial quotient identifies the
`x/y` split, while this dependent-sum equivalence records the discarded split
as a fibre witness and proves the resulting partition identity. -/
theorem sum_radialOccupationFiber_card (n : ℕ) :
    (∑ s : StarRadialState n, Fintype.card (StarRadialFiber s)) =
      Nat.choose (n + 3) 3 := by
  calc
    (∑ s : StarRadialState n, Fintype.card (StarRadialFiber s)) =
        Fintype.card (Σ s : StarRadialState n, StarRadialFiber s) := by
      rw [Fintype.card_sigma]
    _ = Fintype.card (Occupation n) := by
      rw [Fintype.card_congr (occupationEquivRadialFiberSigma n).symm]
    _ = Fintype.card (Sym CellState n) := by
      rw [Fintype.card_congr (symOccupationEquiv n).symm]
    _ = Nat.choose (n + 3) 3 := symCellState_card n

/-- At eleven factors, the `364` occupation coordinates are exactly partitioned
among the `78` radial states; their fibre sizes are not claimed to be equal. -/
theorem sum_radialOccupationFiber_card_eleven :
    (∑ s : StarRadialState 11, Fintype.card (StarRadialFiber s)) = 364 := by
  simpa using sum_radialOccupationFiber_card 11

end RNT.V2.StarResponse
