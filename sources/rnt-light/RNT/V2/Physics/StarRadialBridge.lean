import RNT.V2.Physics.StarDenseCompliance
import RNT.V2.Physics.StarOccupationRecurrence
import RNT.V2.Algebra.Occupation

/-!
# Dense-to-occupation star compliance bridge

A literal dense tensor perturbation is evaluated on radial word families,
then identified with an independently defined rational occupation recurrence.
The final theorem equates every physical compliance coefficient with that
evaluator; no dense encoding occurs in the evaluator definition.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the response algebra. -/
local instance radialResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- File-local ring witness for the tensor carrier. -/
local instance radialTensorCommRing (n : ℕ) :
    CommRing (CellResponseTensorPower n) :=
  cellTensorCommRing n

/-- File-local constructive decision procedure for word compatibility. -/
local instance radialCompatibleDecidable {n : ℕ}
    (u v w : CellWord n) : Decidable (Compatible u v w) :=
  Fintype.decidableForallFintype

/-- Every genuine cell tensor is the finite sum of its dense word
coordinates against the genuine word basis. -/
theorem cellWordBasis_expansion {n : ℕ} (x : CellResponseTensorPower n) :
    x = ∑ w : CellWord n,
      cellWordCoordinateLinear n x w • cellWordBasisElement w := by
  apply (cellWordCoordinateEquiv n).injective
  change cellWordCoordinateLinear n x =
    cellWordCoordinateLinear n
      (∑ w : CellWord n,
        cellWordCoordinateLinear n x w • cellWordBasisElement w)
  funext v
  simp only [map_sum, Finset.sum_apply, map_smul, Pi.smul_apply,
    cellWordCoordinate_wordBasisElement, Pi.single_apply]
  simp

/-- Dense coordinate of left multiplication by a pure word. -/
theorem cellWordCoordinate_wordBasis_mul {n : ℕ}
    (u : CellWord n) (x : CellResponseTensorPower n) (w : CellWord n) :
    cellWordCoordinateLinear n (cellWordBasisElement u * x) w =
      ∑ v : CellWord n,
        cellWordCoordinateLinear n x v *
          if Compatible u v w then 1 else 0 := by
  conv_lhs => rw [cellWordBasis_expansion x]
  simp only [Finset.mul_sum, Algebra.mul_smul_comm, map_sum,
    Finset.sum_apply, map_smul, Pi.smul_apply, wordBasis_mul_coordinate,
    smul_eq_mul]

/-- Replace one target factor by a prescribed predecessor state. -/
def predecessorWord {n : ℕ} (w : CellWord n) (i : Fin n)
    (s : CellState) : CellWord n :=
  Function.update w i s

@[simp] theorem cellStateMul_zero_left (a : CellState) :
    cellStateMul 0 a = some a := by
  fin_cases a <;> rfl

theorem compatible_localX_iff {n : ℕ} (i : Fin n)
    (v w : CellWord n) :
    Compatible (localResponseWord i 1) v w ↔
      (w i = 1 ∧ v = predecessorWord w i 0) ∨
        (w i = 3 ∧ v = predecessorWord w i 2) := by
  constructor
  · intro h
    have hrest (j : Fin n) (hji : j ≠ i) : v j = w j := by
      have hj := h j
      rw [show localResponseWord i 1 j = 0 by
        simp [localResponseWord, hji]] at hj
      rw [cellStateMul_zero_left] at hj
      exact Option.some.inj hj
    have hvupdate (s : CellState) (hvi : v i = s) :
        v = predecessorWord w i s := by
      funext j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, hvi]
      · simp [predecessorWord, Function.update_of_ne hji, hrest j hji]
    have hi := h i
    rw [show localResponseWord i 1 i = 1 by
      simp [localResponseWord]] at hi
    have htable (a b : CellState)
        (hab : cellStateMul 1 a = some b) :
        (b = 1 ∧ a = 0) ∨ (b = 3 ∧ a = 2) := by
      fin_cases a <;> fin_cases b <;>
        simp [cellStateMul] at hab ⊢
    rcases htable (v i) (w i) hi with
      (⟨hwi, hvi⟩ | ⟨hwi, hvi⟩)
    · exact Or.inl ⟨hwi, hvupdate 0 hvi⟩
    · exact Or.inr ⟨hwi, hvupdate 2 hvi⟩
  · rintro (⟨hwi, hv⟩ | ⟨hwi, hv⟩)
    · subst v
      intro j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, localResponseWord, hwi, cellStateMul]
      · simp [predecessorWord, localResponseWord, hji]
    · subst v
      intro j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, localResponseWord, hwi, cellStateMul]
      · simp [predecessorWord, localResponseWord, hji]

theorem cellWordCoordinate_localX_mul {n : ℕ} (i : Fin n)
    (x : CellResponseTensorPower n) (w : CellWord n) :
    cellWordCoordinateLinear n (localX i * x) w =
      if w i = 1 then
        cellWordCoordinateLinear n x (predecessorWord w i 0)
      else if w i = 3 then
        cellWordCoordinateLinear n x (predecessorWord w i 2)
      else 0 := by
  rw [localX, cellWordCoordinate_wordBasis_mul]
  simp only [compatible_localX_iff]
  by_cases h1 : w i = 1
  · simp [h1]
  · by_cases h3 : w i = 3
    · simp [h1, h3]
    · simp [h1, h3]

theorem compatible_localY_iff {n : ℕ} (i : Fin n)
    (v w : CellWord n) :
    Compatible (localResponseWord i 2) v w ↔
      (w i = 2 ∧ v = predecessorWord w i 0) ∨
        (w i = 3 ∧ v = predecessorWord w i 1) := by
  constructor
  · intro h
    have hrest (j : Fin n) (hji : j ≠ i) : v j = w j := by
      have hj := h j
      rw [show localResponseWord i 2 j = 0 by
        simp [localResponseWord, hji]] at hj
      rw [cellStateMul_zero_left] at hj
      exact Option.some.inj hj
    have hvupdate (s : CellState) (hvi : v i = s) :
        v = predecessorWord w i s := by
      funext j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, hvi]
      · simp [predecessorWord, Function.update_of_ne hji, hrest j hji]
    have hi := h i
    rw [show localResponseWord i 2 i = 2 by
      simp [localResponseWord]] at hi
    have htable (a b : CellState)
        (hab : cellStateMul 2 a = some b) :
        (b = 2 ∧ a = 0) ∨ (b = 3 ∧ a = 1) := by
      fin_cases a <;> fin_cases b <;>
        simp [cellStateMul] at hab ⊢
    rcases htable (v i) (w i) hi with
      (⟨hwi, hvi⟩ | ⟨hwi, hvi⟩)
    · exact Or.inl ⟨hwi, hvupdate 0 hvi⟩
    · exact Or.inr ⟨hwi, hvupdate 1 hvi⟩
  · rintro (⟨hwi, hv⟩ | ⟨hwi, hv⟩)
    · subst v
      intro j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, localResponseWord, hwi, cellStateMul]
      · simp [predecessorWord, localResponseWord, hji]
    · subst v
      intro j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, localResponseWord, hwi, cellStateMul]
      · simp [predecessorWord, localResponseWord, hji]

theorem cellWordCoordinate_localY_mul {n : ℕ} (i : Fin n)
    (x : CellResponseTensorPower n) (w : CellWord n) :
    cellWordCoordinateLinear n (localY i * x) w =
      if w i = 2 then
        cellWordCoordinateLinear n x (predecessorWord w i 0)
      else if w i = 3 then
        cellWordCoordinateLinear n x (predecessorWord w i 1)
      else 0 := by
  rw [localY, cellWordCoordinate_wordBasis_mul]
  simp only [compatible_localY_iff]
  by_cases h2 : w i = 2
  · simp [h2]
  · by_cases h3 : w i = 3
    · simp [h2, h3]
    · simp [h2, h3]

theorem compatible_localXY_iff {n : ℕ} (i : Fin n)
    (v w : CellWord n) :
    Compatible (localResponseWord i 3) v w ↔
      w i = 3 ∧ v = predecessorWord w i 0 := by
  constructor
  · intro h
    have hrest (j : Fin n) (hji : j ≠ i) : v j = w j := by
      have hj := h j
      rw [show localResponseWord i 3 j = 0 by
        simp [localResponseWord, hji]] at hj
      rw [cellStateMul_zero_left] at hj
      exact Option.some.inj hj
    have hvupdate (s : CellState) (hvi : v i = s) :
        v = predecessorWord w i s := by
      funext j
      by_cases hji : j = i
      · subst j
        simp [predecessorWord, hvi]
      · simp [predecessorWord, Function.update_of_ne hji, hrest j hji]
    have hi := h i
    rw [show localResponseWord i 3 i = 3 by
      simp [localResponseWord]] at hi
    have htable (a b : CellState)
        (hab : cellStateMul 3 a = some b) : b = 3 ∧ a = 0 := by
      fin_cases a <;> fin_cases b <;>
        simp [cellStateMul] at hab ⊢
    rcases htable (v i) (w i) hi with ⟨hwi, hvi⟩
    exact ⟨hwi, hvupdate 0 hvi⟩
  · rintro ⟨hwi, hv⟩
    subst v
    intro j
    by_cases hji : j = i
    · subst j
      simp [predecessorWord, localResponseWord, hwi, cellStateMul]
    · simp [predecessorWord, localResponseWord, hji]

theorem cellWordCoordinate_localXY_mul {n : ℕ} (i : Fin n)
    (x : CellResponseTensorPower n) (w : CellWord n) :
    cellWordCoordinateLinear n (localXY i * x) w =
      if w i = 3 then
        cellWordCoordinateLinear n x (predecessorWord w i 0)
      else 0 := by
  rw [localXY, cellWordCoordinate_wordBasis_mul]
  simp only [compatible_localXY_iff]
  by_cases h3 : w i = 3 <;> simp [h3]

/-- Indicator of a nonconstant local response state. -/
def activeState (s : CellState) : ℕ := if s = 0 then 0 else 1

/-- Indicator of the same-factor mixed state. -/
def mixedState (s : CellState) : ℕ := if s = 3 then 1 else 0

/-- Number of active factors in a dense response word. -/
def wordActive {n : ℕ} (w : CellWord n) : ℕ :=
  ∑ i, activeState (w i)

/-- Number of same-factor mixed states in a dense response word. -/
def wordMixed {n : ℕ} (w : CellWord n) : ℕ :=
  ∑ i, mixedState (w i)

theorem sum_predecessorWord {n : ℕ} (g : CellState → ℕ)
    (w : CellWord n) (i : Fin n) (s : CellState) :
    (∑ j, g (predecessorWord w i s j)) =
      (∑ j ∈ (Finset.univ : Finset (Fin n)).erase i, g (w j)) + g s := by
  rw [← Finset.sum_erase_add (Finset.univ : Finset (Fin n))
    (fun j => g (predecessorWord w i s j)) (Finset.mem_univ i)]
  congr 1
  · apply Finset.sum_congr rfl
    intro j hj
    have hji : j ≠ i := Finset.ne_of_mem_erase hj
    simp [predecessorWord, Function.update_of_ne hji]
  · simp [predecessorWord]

theorem sum_word_eq_erase_add {n : ℕ} (g : CellState → ℕ)
    (w : CellWord n) (i : Fin n) :
    (∑ j, g (w j)) =
      (∑ j ∈ (Finset.univ : Finset (Fin n)).erase i, g (w j)) + g (w i) := by
  exact (Finset.sum_erase_add (Finset.univ : Finset (Fin n))
    (fun j => g (w j)) (Finset.mem_univ i)).symm

theorem wordActive_predecessor_zero {n : ℕ} (w : CellWord n)
    (i : Fin n) (hwi : w i ≠ 0) :
    wordActive (predecessorWord w i 0) = wordActive w - 1 := by
  rw [wordActive, sum_predecessorWord, wordActive,
    sum_word_eq_erase_add activeState w i]
  simp [activeState, hwi]

theorem wordActive_predecessor_active {n : ℕ} (w : CellWord n)
    (i : Fin n) (s : CellState) (hwi : w i ≠ 0) (hs : s ≠ 0) :
    wordActive (predecessorWord w i s) = wordActive w := by
  rw [wordActive, sum_predecessorWord, wordActive,
    sum_word_eq_erase_add activeState w i]
  simp [activeState, hwi, hs]

theorem wordMixed_predecessor_nonmixed {n : ℕ} (w : CellWord n)
    (i : Fin n) (s : CellState) (hwi : w i ≠ 3) (hs : s ≠ 3) :
    wordMixed (predecessorWord w i s) = wordMixed w := by
  rw [wordMixed, sum_predecessorWord, wordMixed,
    sum_word_eq_erase_add mixedState w i]
  simp [mixedState, hwi, hs]

theorem wordMixed_predecessor_mixed_to_nonmixed {n : ℕ}
    (w : CellWord n) (i : Fin n) (s : CellState)
    (hwi : w i = 3) (hs : s ≠ 3) :
    wordMixed (predecessorWord w i s) = wordMixed w - 1 := by
  rw [wordMixed, sum_predecessorWord, wordMixed,
    sum_word_eq_erase_add mixedState w i]
  simp [mixedState, hwi, hs]

/-- Dense tensor whose word coefficient depends only on the active and mixed
counts.  This definition contains no physical multiplication or solve. -/
noncomputable def radialTensor (n : ℕ) (F : ℕ → ℕ → ℂ) :
    CellResponseTensorPower n :=
  (cellWordCoordinateEquiv n).symm
    (fun w => F (wordActive w) (wordMixed w))

@[simp] theorem radialTensor_coordinate (n : ℕ) (F : ℕ → ℕ → ℂ)
    (w : CellWord n) :
    cellWordCoordinateLinear n (radialTensor n F) w =
      F (wordActive w) (wordMixed w) := by
  have h := congrFun ((cellWordCoordinateEquiv n).apply_symm_apply
    (fun v => F (wordActive v) (wordMixed v))) w
  exact h

theorem localX_mul_radial_coordinate {n : ℕ} (i : Fin n)
    (F : ℕ → ℕ → ℂ) (w : CellWord n) :
    cellWordCoordinateLinear n (localX i * radialTensor n F) w =
      if w i = 1 then F (wordActive w - 1) (wordMixed w)
      else if w i = 3 then F (wordActive w) (wordMixed w - 1)
      else 0 := by
  rw [cellWordCoordinate_localX_mul]
  by_cases h1 : w i = 1
  · have h10 : w i ≠ 0 := by rw [h1]; decide
    have h13 : w i ≠ 3 := by rw [h1]; decide
    rw [if_pos h1, radialTensor_coordinate,
      wordActive_predecessor_zero w i h10,
      wordMixed_predecessor_nonmixed w i 0 h13 (by decide)]
    simp [h1]
  · rw [if_neg h1]
    by_cases h3 : w i = 3
    · have h30 : w i ≠ 0 := by rw [h3]; decide
      rw [if_pos h3, radialTensor_coordinate,
        wordActive_predecessor_active w i 2 h30 (by decide),
        wordMixed_predecessor_mixed_to_nonmixed w i 2 h3 (by decide)]
      simp [h1, h3]
    · rw [if_neg h3]
      simp [h1, h3]

theorem localY_mul_radial_coordinate {n : ℕ} (i : Fin n)
    (F : ℕ → ℕ → ℂ) (w : CellWord n) :
    cellWordCoordinateLinear n (localY i * radialTensor n F) w =
      if w i = 2 then F (wordActive w - 1) (wordMixed w)
      else if w i = 3 then F (wordActive w) (wordMixed w - 1)
      else 0 := by
  rw [cellWordCoordinate_localY_mul]
  by_cases h2 : w i = 2
  · have h20 : w i ≠ 0 := by rw [h2]; decide
    have h23 : w i ≠ 3 := by rw [h2]; decide
    rw [if_pos h2, radialTensor_coordinate,
      wordActive_predecessor_zero w i h20,
      wordMixed_predecessor_nonmixed w i 0 h23 (by decide)]
    simp [h2]
  · rw [if_neg h2]
    by_cases h3 : w i = 3
    · have h30 : w i ≠ 0 := by rw [h3]; decide
      rw [if_pos h3, radialTensor_coordinate,
        wordActive_predecessor_active w i 1 h30 (by decide),
        wordMixed_predecessor_mixed_to_nonmixed w i 1 h3 (by decide)]
      simp [h2, h3]
    · rw [if_neg h3]
      simp [h2, h3]

theorem localXY_mul_radial_coordinate {n : ℕ} (i : Fin n)
    (F : ℕ → ℕ → ℂ) (w : CellWord n) :
    cellWordCoordinateLinear n (localXY i * radialTensor n F) w =
      if w i = 3 then F (wordActive w - 1) (wordMixed w - 1)
      else 0 := by
  rw [cellWordCoordinate_localXY_mul]
  by_cases h3 : w i = 3
  · have h30 : w i ≠ 0 := by rw [h3]; decide
    rw [if_pos h3, radialTensor_coordinate,
      wordActive_predecessor_zero w i h30,
      wordMixed_predecessor_mixed_to_nonmixed w i 0 h3 (by decide)]
    simp [h3]
  · rw [if_neg h3]
    simp [h3]

/-- Number of occurrences of one local state in a dense word. -/
def wordStateCount {n : ℕ} (w : CellWord n) (s : CellState) : ℕ :=
  ((Finset.univ : Finset (Fin n)).filter fun i => w i = s).card

theorem wordMixed_eq_stateCount_three {n : ℕ} (w : CellWord n) :
    wordMixed w = wordStateCount w 3 := by
  unfold wordMixed wordStateCount mixedState
  rw [Finset.card_filter]

theorem wordActive_eq_stateCounts {n : ℕ} (w : CellWord n) :
    wordActive w =
      wordStateCount w 1 + wordStateCount w 2 + wordStateCount w 3 := by
  unfold wordActive wordStateCount activeState
  simp_rw [Finset.card_filter]
  rw [← Finset.sum_add_distrib, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro i _
  have hstate (s : CellState) :
      activeState s =
        (if s = 1 then 1 else 0) +
          (if s = 2 then 1 else 0) +
            (if s = 3 then 1 else 0) := by
    fin_cases s <;> decide
  exact hstate (w i)

theorem wordNonmixedActive_eq {n : ℕ} (w : CellWord n) :
    wordStateCount w 1 + wordStateCount w 2 =
      wordActive w - wordMixed w := by
  rw [wordActive_eq_stateCounts, wordMixed_eq_stateCount_three]
  omega

theorem sum_state_indicator {n : ℕ} (w : CellWord n)
    (s : CellState) (z : ℂ) :
    (∑ i, if w i = s then z else 0) =
      (wordStateCount w s : ℂ) * z := by
  rw [← Finset.sum_filter]
  simp [wordStateCount]

/-- Exact dense word-coordinate action of the independently defined physical
perturbation `Z = Σᵢ(xᵢ+yᵢ+xᵢyᵢ)` on a radial coefficient family. -/
theorem denseResponseSum_mul_radial_coordinate (n : ℕ)
    (F : ℕ → ℕ → ℂ) (w : CellWord n) :
    cellWordCoordinateLinear n
        (denseResponseSum n * radialTensor n F) w =
      ((wordActive w - wordMixed w : ℕ) : ℂ) *
          F (wordActive w - 1) (wordMixed w) +
        (wordMixed w : ℂ) *
          F (wordActive w - 1) (wordMixed w - 1) +
        (2 * wordMixed w : ℕ) *
          F (wordActive w) (wordMixed w - 1) := by
  unfold denseResponseSum localDelta
  rw [Finset.sum_mul]
  simp only [map_sum, Finset.sum_apply, add_mul, map_add, Pi.add_apply,
    localX_mul_radial_coordinate, localY_mul_radial_coordinate,
    localXY_mul_radial_coordinate]
  rw [Finset.sum_add_distrib, Finset.sum_add_distrib]
  have h1 := sum_state_indicator w 1
    (F (wordActive w - 1) (wordMixed w))
  have h2 := sum_state_indicator w 2
    (F (wordActive w - 1) (wordMixed w))
  have h3a := sum_state_indicator w 3
    (F (wordActive w) (wordMixed w - 1))
  have h3b := sum_state_indicator w 3
    (F (wordActive w - 1) (wordMixed w - 1))
  simp_rw [show ∀ i : Fin n,
      (if w i = 1 then F (wordActive w - 1) (wordMixed w)
        else if w i = 3 then F (wordActive w) (wordMixed w - 1) else 0) =
      (if w i = 1 then F (wordActive w - 1) (wordMixed w) else 0) +
        (if w i = 3 then F (wordActive w) (wordMixed w - 1) else 0) by
      intro i
      by_cases hwi1 : w i = 1
      · simp [hwi1]
      · simp [hwi1]]
  simp_rw [show ∀ i : Fin n,
      (if w i = 2 then F (wordActive w - 1) (wordMixed w)
        else if w i = 3 then F (wordActive w) (wordMixed w - 1) else 0) =
      (if w i = 2 then F (wordActive w - 1) (wordMixed w) else 0) +
        (if w i = 3 then F (wordActive w) (wordMixed w - 1) else 0) by
      intro i
      by_cases hwi2 : w i = 2
      · simp [hwi2]
      · simp [hwi2]]
  simp_rw [Finset.sum_add_distrib]
  rw [h1, h2, h3a, h3b]
  have hnon :
      (wordStateCount w 1 : ℂ) + (wordStateCount w 2 : ℂ) =
        ((wordActive w - wordMixed w : ℕ) : ℂ) := by
    exact_mod_cast wordNonmixedActive_eq w
  have hmix : (wordStateCount w 3 : ℂ) = (wordMixed w : ℂ) := by
    exact_mod_cast (wordMixed_eq_stateCount_three w).symm
  rw [hmix, ← hnon]
  push_cast
  ring

theorem wordActive_comp_perm {n : ℕ} (w : CellWord n)
    (σ : Equiv.Perm (Fin n)) :
    wordActive (w ∘ σ) = wordActive w := by
  unfold wordActive
  simpa only [Function.comp_apply] using
    Equiv.sum_comp σ (fun i => activeState (w i))

theorem wordMixed_comp_perm {n : ℕ} (w : CellWord n)
    (σ : Equiv.Perm (Fin n)) :
    wordMixed (w ∘ σ) = wordMixed w := by
  unfold wordMixed
  simpa only [Function.comp_apply] using
    Equiv.sum_comp σ (fun i => mixedState (w i))

@[simp] theorem radialTensor_permutation (n : ℕ) (F : ℕ → ℕ → ℂ)
    (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (radialTensor n F) = radialTensor n F := by
  apply (cellWordCoordinateEquiv n).injective
  funext w
  change cellWordCoordinateLinear n
      (cellPermutation n σ (radialTensor n F)) w =
    cellWordCoordinateLinear n (radialTensor n F) w
  rw [congrFun (cellWordCoordinate_permutation σ (radialTensor n F)) w]
  rw [radialTensor_coordinate, radialTensor_coordinate,
    wordActive_comp_perm, wordMixed_comp_perm]

/-- The independently dense perturbation, packaged only after its invariance
has been proved. -/
noncomputable def starZInvariant (n : ℕ) : CellTensorInvariants n :=
  ⟨denseResponseSum n, denseResponseSum_permutation n⟩

/-- A radial family packaged as an invariant tensor. -/
noncomputable def radialInvariant (n : ℕ) (F : ℕ → ℕ → ℂ) :
    CellTensorInvariants n :=
  ⟨radialTensor n F, radialTensor_permutation n F⟩

theorem list_count_ofFn {α : Type*} [DecidableEq α]
    (s : α) (n : ℕ) (w : Fin n → α) :
    List.count s (List.ofFn w) = ∑ i, if w i = s then 1 else 0 := by
  induction n with
  | zero => simp
  | succ n ih =>
      rw [List.ofFn_succ, List.count_cons, Fin.sum_univ_succ,
        ih (fun i => w i.succ)]
      simp only [beq_iff_eq]
      by_cases h : w 0 = s <;> simp [h, eq_comm, Nat.add_comm]

/-- Direct occupation coordinates count occurrences of each local state. -/
theorem occupation_count_word {n : ℕ} (w : CellWord n) (s : CellState) :
    (symOccupationEquiv n (wordOccupation w)).1 s =
      wordStateCount w s := by
  unfold wordStateCount
  rw [Finset.card_filter]
  change (symOccupationEquiv n
    (Sym.ofVector (List.Vector.ofFn w))).1 s = _
  unfold symOccupationEquiv
  rw [Sym.coe_equivNatSumOfFintype_apply_apply]
  rw [show (↑(Sym.ofVector (List.Vector.ofFn w)) : Multiset CellState) =
      ↑((List.Vector.ofFn w).val) by rfl]
  rw [Multiset.coe_count]
  change List.count s (List.Vector.ofFn w).toList = _
  rw [List.Vector.toList_ofFn]
  exact list_count_ofFn s n w

theorem wordMixed_eq_occupation {n : ℕ} (w : CellWord n) :
    wordMixed w =
      (symOccupationEquiv n (wordOccupation w)).1 3 := by
  rw [wordMixed_eq_stateCount_three, occupation_count_word]

theorem wordActive_eq_occupation {n : ℕ} (w : CellWord n) :
    wordActive w =
      n - (symOccupationEquiv n (wordOccupation w)).1 0 := by
  have hsum := (symOccupationEquiv n (wordOccupation w)).2
  rw [Fin.sum_univ_four] at hsum
  rw [wordActive_eq_stateCounts]
  rw [← occupation_count_word w 1, ← occupation_count_word w 2,
    ← occupation_count_word w 3]
  omega

/-- Executable active count of an occupation. -/
def occupationActive {n : ℕ} (a : Occupation n) : ℕ :=
  n - a.1 0

/-- Executable same-factor mixed count of an occupation. -/
def occupationMixed {n : ℕ} (a : Occupation n) : ℕ :=
  a.1 3

@[simp] theorem occupationCoordinate_radialInvariant {n : ℕ}
    (F : ℕ → ℕ → ℂ) (a : Occupation n) :
    occupationCoordinateEquiv n (radialInvariant n F) a =
      F (occupationActive a) (occupationMixed a) := by
  let w := wordRepresentative ((symOccupationEquiv n).symm a)
  have h := occupationCoordinateEquiv_apply_word
    (x := radialInvariant n F) w
  have hw : symOccupationEquiv n (wordOccupation w) = a := by
    unfold w
    rw [wordOccupation_representative, Equiv.apply_symm_apply]
  rw [hw] at h
  change occupationCoordinateEquiv n (radialInvariant n F) a =
    cellWordCoordinateLinear n (radialTensor n F) w at h
  rw [radialTensor_coordinate] at h
  rw [wordActive_eq_occupation, wordMixed_eq_occupation, hw] at h
  simpa [radialInvariant, occupationActive, occupationMixed] using h

/-- Non-tautological dense-to-occupation bridge.  The left factor is the
literal dense sum of local generators, while the right side is the independent
radial predecessor action. -/
theorem occupationCoordinate_starZ_mul_radial {n : ℕ}
    (F : ℕ → ℕ → ℂ) (a : Occupation n) :
    occupationCoordinateEquiv n
        (starZInvariant n * radialInvariant n F) a =
      ((occupationActive a - occupationMixed a : ℕ) : ℂ) *
          F (occupationActive a - 1) (occupationMixed a) +
        (occupationMixed a : ℂ) *
          F (occupationActive a - 1) (occupationMixed a - 1) +
        (2 * occupationMixed a : ℕ) *
          F (occupationActive a) (occupationMixed a - 1) := by
  let w := wordRepresentative ((symOccupationEquiv n).symm a)
  have h := occupationCoordinateEquiv_apply_word
    (x := starZInvariant n * radialInvariant n F) w
  have hw : symOccupationEquiv n (wordOccupation w) = a := by
    unfold w
    rw [wordOccupation_representative, Equiv.apply_symm_apply]
  rw [hw] at h
  rw [show ((starZInvariant n * radialInvariant n F :
      CellTensorInvariants n) : CellResponseTensorPower n) =
      denseResponseSum n * radialTensor n F by rfl] at h
  rw [denseResponseSum_mul_radial_coordinate] at h
  rw [wordActive_eq_occupation, wordMixed_eq_occupation, hw] at h
  simpa [occupationActive, occupationMixed] using h

/-- No-leaf edge case: the dense perturbation vanishes. -/
theorem starZInvariant_zero : starZInvariant 0 = 0 := by
  apply Subtype.ext
  simp [starZInvariant, denseResponseSum]

/-- No-leaf edge case: the sole radial coefficient is the scalar `F 0 0`. -/
theorem occupationCoordinate_radialInvariant_zero
    (F : ℕ → ℕ → ℂ) (a : Occupation 0) :
    occupationCoordinateEquiv 0 (radialInvariant 0 F) a = F 0 0 := by
  rw [occupationCoordinate_radialInvariant]
  have ha : occupationActive a = 0 := by
    unfold occupationActive
    simp
  have hm : occupationMixed a = 0 := by
    unfold occupationMixed
    have hsum := a.2
    rw [Fin.sum_univ_four] at hsum
    omega
  rw [ha, hm]

theorem wordMixed_le_active {n : ℕ} (w : CellWord n) :
    wordMixed w ≤ wordActive w := by
  unfold wordMixed wordActive
  apply Finset.sum_le_sum
  intro i _
  have hstate (s : CellState) : mixedState s ≤ activeState s := by
    fin_cases s <;> decide
  exact hstate (w i)

theorem occupationMixed_le_active {n : ℕ} (a : Occupation n) :
    occupationMixed a ≤ occupationActive a := by
  unfold occupationMixed occupationActive
  have hsum := a.2
  rw [Fin.sum_univ_four] at hsum
  omega

/-- Independent rational closed formula, embedded into complex coefficients. -/
def starClosedComplex (n m r : ℕ) : ℂ :=
  (starClosedCoefficient n m r : ℂ)

/-- Independent executable occupation evaluator.  Its definition mentions
neither dense tensors nor occupation encoding. -/
def starOccupationEvaluator (n : ℕ) (a : Occupation n) : ℂ :=
  starClosedComplex n (occupationActive a) (occupationMixed a)

theorem starClosedComplex_inverse_equation (n m r : ℕ) (hrm : r ≤ m) :
    (starCenterScalar n : ℂ) * starClosedComplex n m r +
      (1 / 4 : ℂ) *
        (((m - r : ℕ) : ℂ) * starClosedComplex n (m - 1) r +
          (r : ℂ) * starClosedComplex n (m - 1) (r - 1) +
          ((2 * r : ℕ) : ℂ) * starClosedComplex n m (r - 1)) =
      if m = 0 ∧ r = 0 then 1 else 0 := by
  unfold starClosedComplex
  have h := congrArg (fun q : ℚ => (q : ℂ))
    (starClosedCoefficient_inverse_equation n m r hrm)
  push_cast at h
  by_cases hp : m = 0 ∧ r = 0
  · simp [hp] at h ⊢
    exact h
  · simp [hp] at h ⊢
    exact h

/-- The independently defined closed evaluator decoded only as a radial tensor. -/
noncomputable def closedRadialTensor (n : ℕ) : CellResponseTensorPower n :=
  radialTensor n (starClosedComplex n)

/-- The Schur element is its scalar part plus one quarter of the independently
dense response sum. -/
theorem starSchur_eq_scalar_add_dense (n : ℕ) :
    starSchur n =
      algebraMap ℂ (CellResponseTensorPower n) (((n + 2 : ℕ) : ℂ) / 2) +
        algebraMap ℂ (CellResponseTensorPower n) (1 / 4 : ℂ) *
          denseResponseSum n := by
  unfold starSchur starSchurScalar starPerturbSum branchPerturb
  unfold denseResponseSum localDelta
  rw [← Finset.mul_sum]

theorem starCenterScalar_cast (n : ℕ) :
    (starCenterScalar n : ℂ) = (((n + 2 : ℕ) : ℂ) / 2) := by
  unfold starCenterScalar
  push_cast
  ring

theorem cellBasisElement_zero_eq_one : cellBasisElement 0 = 1 := by
  apply Subtype.ext
  funext q
  change RNT.Algebra.BasisAlgebra.basis .one q =
    RNT.Algebra.BasisAlgebra.one q
  fin_cases q <;>
    simp [RNT.Algebra.BasisAlgebra.basis, RNT.Algebra.BasisAlgebra.one]

/-- The all-constant dense word is the multiplicative unit. -/
theorem zeroWordBasis_eq_one (n : ℕ) :
    cellWordBasisElement (fun _ : Fin n => (0 : CellState)) = 1 := by
  unfold cellWordBasisElement
  rw [PiTensorProduct.one_def]
  congr 1
  funext i
  exact cellBasisElement_zero_eq_one

theorem wordActive_eq_zero_iff {n : ℕ} (w : CellWord n) :
    wordActive w = 0 ↔ w = fun _ => 0 := by
  constructor
  · intro hw
    funext i
    have hi : activeState (w i) = 0 :=
      (Finset.sum_eq_zero_iff_of_nonneg
        (fun j (_ : j ∈ (Finset.univ : Finset (Fin n))) =>
          Nat.zero_le (activeState (w j)))).mp hw i (Finset.mem_univ i)
    unfold activeState at hi
    by_contra hwi
    simp [hwi] at hi
  · intro hw
    subst w
    simp [wordActive, activeState]

theorem cellWordCoordinate_one {n : ℕ} (w : CellWord n) :
    cellWordCoordinateLinear n 1 w =
      if wordActive w = 0 ∧ wordMixed w = 0 then 1 else 0 := by
  rw [← zeroWordBasis_eq_one n]
  simp only [cellWordCoordinate_wordBasisElement, Pi.single_apply]
  by_cases hw : wordActive w = 0
  · have hw0 : w = fun _ => 0 := (wordActive_eq_zero_iff w).mp hw
    subst w
    simp [wordActive, wordMixed, activeState, mixedState]
  · have hne : w ≠ fun _ => 0 := by
      intro h
      apply hw
      exact (wordActive_eq_zero_iff w).mpr h
    simp [hw, hne]

/-- The independently defined closed radial tensor is an exact right inverse
of the physical Schur element. -/
theorem starSchur_mul_closedRadialTensor (n : ℕ) :
    starSchur n * closedRadialTensor n = 1 := by
  apply (cellWordCoordinateEquiv n).injective
  funext w
  change cellWordCoordinateLinear n
      (starSchur n * closedRadialTensor n) w =
    cellWordCoordinateLinear n 1 w
  rw [starSchur_eq_scalar_add_dense, add_mul]
  simp only [map_add, Pi.add_apply]
  rw [show
      algebraMap ℂ (CellResponseTensorPower n) (((n + 2 : ℕ) : ℂ) / 2) *
          closedRadialTensor n =
        (((n + 2 : ℕ) : ℂ) / 2) • closedRadialTensor n by
      rw [Algebra.smul_def]]
  rw [show
      (algebraMap ℂ (CellResponseTensorPower n) (1 / 4 : ℂ) *
          denseResponseSum n) * closedRadialTensor n =
        (1 / 4 : ℂ) •
          (denseResponseSum n * closedRadialTensor n) by
      rw [Algebra.smul_def]
      ring]
  simp only [map_smul, Pi.smul_apply]
  unfold closedRadialTensor
  rw [radialTensor_coordinate, denseResponseSum_mul_radial_coordinate,
    cellWordCoordinate_one, ← starCenterScalar_cast]
  exact starClosedComplex_inverse_equation n (wordActive w) (wordMixed w)
    (wordMixed_le_active w)

/-- The closed radial tensor is the canonical compliance by uniqueness of the
inverse of the certified Schur unit. -/
theorem closedRadialTensor_eq_starCompliance (n : ℕ) :
    closedRadialTensor n = starCompliance n := by
  apply (starSchur_isUnit n).mul_left_cancel
  rw [starSchur_mul_closedRadialTensor, starSchur_mul_compliance]

/-- Independently computed occupation formula for the named physical
compliance, coefficientwise for every occupation. -/
theorem invariantStarCompliance_occupation_formula {n : ℕ}
    (a : Occupation n) :
    occupationCoordinateEquiv n (invariantStarCompliance n) a =
      starClosedComplex n (occupationActive a) (occupationMixed a) := by
  rw [← occupationCoordinate_radialInvariant
    (F := starClosedComplex n) (a := a)]
  apply congrArg (fun x : CellTensorInvariants n =>
    occupationCoordinateEquiv n x a)
  apply Subtype.ext
  change starCompliance n = radialTensor n (starClosedComplex n)
  exact (closedRadialTensor_eq_starCompliance n).symm

/-- Public coefficientwise commuting theorem against the independently
defined evaluator. -/
theorem invariantStarCompliance_eq_starOccupationEvaluator (n : ℕ) :
    occupationCoordinateEquiv n (invariantStarCompliance n) =
      starOccupationEvaluator n := by
  funext a
  exact invariantStarCompliance_occupation_formula a

/-- No-leaf formula: the sole physical compliance coefficient is one. -/
theorem invariantStarCompliance_occupation_zero (a : Occupation 0) :
    occupationCoordinateEquiv 0 (invariantStarCompliance 0) a = 1 := by
  rw [invariantStarCompliance_occupation_formula]
  have ha : occupationActive a = 0 := by simp [occupationActive]
  have hm : occupationMixed a = 0 := by
    unfold occupationMixed
    have hsum := a.2
    rw [Fin.sum_univ_four] at hsum
    omega
  rw [ha, hm]
  norm_num [starClosedComplex, starClosedCoefficient, starRawSum, starRawTerm]


end RNT.V2.StarResponse
