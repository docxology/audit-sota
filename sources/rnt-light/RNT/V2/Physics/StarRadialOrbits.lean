import RNT.V2.Physics.StarRadialBridge

/-!
# Local-flip and factor-permutation orbits

The four local states are `1`, `x`, `y`, and `xy`.  Factor permutations alone
classify dense words by four occupation counts.  If independent local swaps
`x ↔ y` are also allowed, the orbit invariant collapses to the two statistics
`(active, mixed)`.

This file proves the orbit statement constructively, by normalizing every
single-active state to `x`, rather than importing semidirect-product or wreath-
product machinery.  It is a combinatorial symmetry theorem; it does not assert
that every physical operator is equivariant under these local swaps.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- Exchange the two first-order cell states and fix `1` and `xy`. -/
def cellXYSwap : CellState ≃ CellState where
  toFun s := if s = 1 then 2 else if s = 2 then 1 else s
  invFun s := if s = 1 then 2 else if s = 2 then 1 else s
  left_inv s := by fin_cases s <;> rfl
  right_inv s := by fin_cases s <;> rfl

@[simp] theorem cellXYSwap_zero : cellXYSwap 0 = 0 := rfl
@[simp] theorem cellXYSwap_one : cellXYSwap 1 = 2 := rfl
@[simp] theorem cellXYSwap_two : cellXYSwap 2 = 1 := rfl
@[simp] theorem cellXYSwap_three : cellXYSwap 3 = 3 := rfl

/-- Apply independent local `x/y` swaps selected by a Boolean mask. -/
def flipWord {n : ℕ} (mask : Fin n → Bool) (w : CellWord n) : CellWord n :=
  fun i => if mask i then cellXYSwap (w i) else w i

@[simp] theorem flipWord_apply {n : ℕ} (mask : Fin n → Bool)
    (w : CellWord n) (i : Fin n) :
    flipWord mask w i = if mask i then cellXYSwap (w i) else w i := rfl

theorem activeState_cellXYSwap (s : CellState) :
    activeState (cellXYSwap s) = activeState s := by
  fin_cases s <;> rfl

theorem mixedState_cellXYSwap (s : CellState) :
    mixedState (cellXYSwap s) = mixedState s := by
  fin_cases s <;> rfl

theorem wordActive_flipWord {n : ℕ} (mask : Fin n → Bool)
    (w : CellWord n) : wordActive (flipWord mask w) = wordActive w := by
  unfold wordActive flipWord
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : mask i = true
  · simp [h, activeState_cellXYSwap]
  · have hf : mask i = false := Bool.eq_false_of_not_eq_true h
    simp [hf]

theorem wordMixed_flipWord {n : ℕ} (mask : Fin n → Bool)
    (w : CellWord n) : wordMixed (flipWord mask w) = wordMixed w := by
  unfold wordMixed flipWord
  apply Finset.sum_congr rfl
  intro i _
  by_cases h : mask i = true
  · simp [h, mixedState_cellXYSwap]
  · have hf : mask i = false := Bool.eq_false_of_not_eq_true h
    simp [hf]

/-- Flip precisely the local states equal to `y`, replacing every
single-active state by the canonical state `x`. -/
def normalizeSingles {n : ℕ} (w : CellWord n) : CellWord n :=
  flipWord (fun i => decide (w i = 2)) w

theorem normalizeSingles_apply {n : ℕ} (w : CellWord n) (i : Fin n) :
    normalizeSingles w i = if w i = 2 then 1 else w i := by
  unfold normalizeSingles flipWord
  by_cases h : w i = 2
  · simp [h]
  · simp [h]

theorem wordActive_normalizeSingles {n : ℕ} (w : CellWord n) :
    wordActive (normalizeSingles w) = wordActive w :=
  wordActive_flipWord _ _

theorem wordMixed_normalizeSingles {n : ℕ} (w : CellWord n) :
    wordMixed (normalizeSingles w) = wordMixed w :=
  wordMixed_flipWord _ _

theorem wordStateCount_normalizeSingles_two {n : ℕ} (w : CellWord n) :
    wordStateCount (normalizeSingles w) 2 = 0 := by
  unfold wordStateCount
  rw [Finset.card_eq_zero]
  simp only [Finset.filter_eq_empty_iff, Finset.mem_univ, true_implies]
  intro i
  rw [normalizeSingles_apply]
  by_cases h : w i = 2
  · simp [h]
  · simp [h]

theorem wordStateCount_normalizeSingles_one {n : ℕ} (w : CellWord n) :
    wordStateCount (normalizeSingles w) 1 = wordActive w - wordMixed w := by
  have h := wordNonmixedActive_eq (normalizeSingles w)
  rw [wordStateCount_normalizeSingles_two, Nat.add_zero,
    wordActive_normalizeSingles, wordMixed_normalizeSingles] at h
  exact h

theorem wordStateCount_normalizeSingles_three {n : ℕ} (w : CellWord n) :
    wordStateCount (normalizeSingles w) 3 = wordMixed w := by
  rw [← wordMixed_eq_stateCount_three, wordMixed_normalizeSingles]

theorem wordStateCount_normalizeSingles_zero {n : ℕ} (w : CellWord n) :
    wordStateCount (normalizeSingles w) 0 = n - wordActive w := by
  let a := symOccupationEquiv n (wordOccupation (normalizeSingles w))
  have hsum := a.2
  rw [Fin.sum_univ_four] at hsum
  have h0 := occupation_count_word (normalizeSingles w) 0
  have h1 := occupation_count_word (normalizeSingles w) 1
  have h2 := occupation_count_word (normalizeSingles w) 2
  have h3 := occupation_count_word (normalizeSingles w) 3
  change a.1 0 = wordStateCount (normalizeSingles w) 0 at h0
  change a.1 1 = wordStateCount (normalizeSingles w) 1 at h1
  change a.1 2 = wordStateCount (normalizeSingles w) 2 at h2
  change a.1 3 = wordStateCount (normalizeSingles w) 3 at h3
  rw [h0, h1, h2, h3, wordStateCount_normalizeSingles_one,
    wordStateCount_normalizeSingles_two,
    wordStateCount_normalizeSingles_three] at hsum
  have hmle := wordMixed_le_active w
  omega

theorem wordOccupation_normalizeSingles_eq_of_radial {n : ℕ}
    {u v : CellWord n} (ha : wordActive u = wordActive v)
    (hm : wordMixed u = wordMixed v) :
    wordOccupation (normalizeSingles u) = wordOccupation (normalizeSingles v) := by
  apply (symOccupationEquiv n).injective
  apply Subtype.ext
  funext s
  rw [occupation_count_word, occupation_count_word]
  fin_cases s
  · change wordStateCount (normalizeSingles u) (0 : CellState) =
      wordStateCount (normalizeSingles v) 0
    rw [wordStateCount_normalizeSingles_zero,
      wordStateCount_normalizeSingles_zero, ha]
  · change wordStateCount (normalizeSingles u) (1 : CellState) =
      wordStateCount (normalizeSingles v) 1
    rw [wordStateCount_normalizeSingles_one,
      wordStateCount_normalizeSingles_one, ha, hm]
  · change wordStateCount (normalizeSingles u) (2 : CellState) =
      wordStateCount (normalizeSingles v) 2
    rw [wordStateCount_normalizeSingles_two,
      wordStateCount_normalizeSingles_two]
  · change wordStateCount (normalizeSingles u) (3 : CellState) =
      wordStateCount (normalizeSingles v) 3
    rw [wordStateCount_normalizeSingles_three,
      wordStateCount_normalizeSingles_three, hm]

/-- Words lie in the same local-flip/factor-permutation orbit when one can be
obtained from the other by coordinatewise `x/y` swaps and one permutation. -/
def SameFlipPermOrbit {n : ℕ} (u v : CellWord n) : Prop :=
  ∃ (mask : Fin n → Bool) (σ : Equiv.Perm (Fin n)),
    flipWord mask (u ∘ σ) = v

@[simp] theorem flipWord_selfInverse {n : ℕ} (mask : Fin n → Bool)
    (w : CellWord n) : flipWord mask (flipWord mask w) = w := by
  funext i
  by_cases h : mask i = true
  · generalize hs : w i = s
    fin_cases s <;> simp [flipWord, h, hs, cellXYSwap]
  · have hf : mask i = false := Bool.eq_false_of_not_eq_true h
    simp [flipWord, hf]

/-- The pair `(active, mixed)` is a complete invariant of the orbit generated
by independent local flips and factor permutations. -/
theorem radial_eq_iff_sameFlipPermOrbit {n : ℕ} (u v : CellWord n) :
    (wordActive u = wordActive v ∧ wordMixed u = wordMixed v) ↔
      SameFlipPermOrbit u v := by
  constructor
  · rintro ⟨ha, hm⟩
    obtain ⟨σ, hσ⟩ := (wordOccupation_eq_iff
      (normalizeSingles u) (normalizeSingles v)).mp
        (wordOccupation_normalizeSingles_eq_of_radial ha hm)
    let mu : Fin n → Bool := fun i => decide (u i = 2)
    let mv : Fin n → Bool := fun i => decide (v i = 2)
    refine ⟨fun i => Bool.xor (mu (σ i)) (mv i), σ, ?_⟩
    funext i
    have hpoint := congrFun hσ i
    dsimp [mu, mv] at hpoint ⊢
    generalize hu : u (σ i) = su at hpoint ⊢
    generalize hv : v i = sv at hpoint ⊢
    fin_cases su <;> fin_cases sv <;>
      simp [normalizeSingles_apply, flipWord, hu, hv] at hpoint ⊢
  · rintro ⟨mask, σ, h⟩
    constructor
    · rw [← h, wordActive_flipWord, wordActive_comp_perm]
    · rw [← h, wordMixed_flipWord, wordMixed_comp_perm]

end RNT.V2.StarResponse
