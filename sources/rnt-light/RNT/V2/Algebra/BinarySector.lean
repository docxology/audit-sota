import RNT.V2.Algebra.Occupation
import Mathlib.Data.Fintype.Powerset

/-!
# The all-active binary sector

This module gives the all-active permutation-symmetric construction corresponding
to the original `n + 1` sector ansatz, inside the much larger
permutation-invariant `B4` tensor algebra.  The sums are unnormalized and
satisfy the exact complement-pairing law.
-/

noncomputable section

open scoped TensorProduct BigOperators

namespace RNT.V2

/-- File-local ring structure used by the binary-sector proofs. -/
local instance binarySectorResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- A binary word places `ε₁` on `S` and `ε₂` on its complement. -/
def binaryWord {n : ℕ} (S : Finset (Fin n)) : CellWord n :=
  fun i => if i ∈ S then 1 else 2

/-- The word with `ε₁ε₂` active in every factor. -/
def binaryTopWord (n : ℕ) : CellWord n := fun _ => 3

/-- The all-mixed top tensor `(ε₁ε₂)^{⊗ n}`. -/
noncomputable def binaryTop (n : ℕ) : CellResponseTensorPower n :=
  cellWordBasisElement (binaryTopWord n)

/-- Unnormalized sum of all binary words with exactly `j` copies of `ε₁`. -/
noncomputable def binarySector (n j : ℕ) : CellResponseTensorPower n :=
  ∑ S ∈ Finset.univ.powersetCard j, cellWordBasisElement (binaryWord S)

theorem binaryWord_finsetCongr {n : ℕ} (σ : Equiv.Perm (Fin n))
    (S : Finset (Fin n)) :
    binaryWord S ∘ σ.symm = binaryWord (σ.finsetCongr S) := by
  funext i
  simp [binaryWord, Equiv.finsetCongr_apply]

/-- Every binary sector sum is fixed by factor permutations. -/
theorem binarySector_fixed (n j : ℕ) (σ : Equiv.Perm (Fin n)) :
    cellPermutation n σ (binarySector n j) = binarySector n j := by
  simp only [binarySector, map_sum, cellPermutation_wordBasisElement]
  apply Finset.sum_equiv σ.finsetCongr
  · intro S
    simp [Finset.mem_powersetCard, Equiv.finsetCongr_apply]
  · intro S _
    rw [binaryWord_finsetCongr]

/-- The binary sector sum as an element of the actual invariant subalgebra. -/
noncomputable def binarySectorInvariant (n j : ℕ) :
    CellTensorInvariants n :=
  ⟨binarySector n j, binarySector_fixed n j⟩

theorem binaryWord_injective {n : ℕ} :
    Function.Injective (@binaryWord n) := by
  intro S T h
  ext i
  have hi := congrFun h i
  by_cases hs : i ∈ S <;> by_cases ht : i ∈ T <;>
    simp [binaryWord, hs, ht] at hi ⊢

/-- A binary-sector sum has coefficient one exactly on binary words of the
selected cardinality. -/
theorem binarySector_coordinate {n j : ℕ} (S : Finset (Fin n)) :
    cellWordCoordinateLinear n (binarySector n j) (binaryWord S) =
      if S.card = j then 1 else 0 := by
  simp only [binarySector, map_sum, Finset.sum_apply,
    cellWordCoordinate_wordBasisElement, Pi.single_apply]
  by_cases hcard : S.card = j
  · rw [if_pos hcard]
    have hmem : S ∈ Finset.univ.powersetCard j := by simp [hcard]
    rw [Finset.sum_eq_single S]
    · simp
    · intro T _ hne
      have hne' : S ≠ T := Ne.symm hne
      simp [binaryWord_injective.eq_iff, hne']
    · simp [hmem]
  · rw [if_neg hcard]
    apply Finset.sum_eq_zero
    intro T hT
    have hTS : T ≠ S := by
      intro heq
      subst T
      exact hcard (Finset.mem_powersetCard.mp hT).2
    have hST : S ≠ T := Ne.symm hTS
    simp [binaryWord_injective.eq_iff, hST]

/-- Canonical subset with cardinality `j`, including the endpoints `0` and
`n`. -/
def binaryInitialSet (n : ℕ) (j : Fin (n + 1)) : Finset (Fin n) :=
  (Finset.univ : Finset (Fin j.val)).map
    (Fin.castLEEmb (by omega : j.val ≤ n))

@[simp] theorem binaryInitialSet_card (n : ℕ) (j : Fin (n + 1)) :
    (binaryInitialSet n j).card = j.val := by
  simp [binaryInitialSet]

/-- Read one canonical coefficient from each binary sector. -/
def binarySectorProbe (n : ℕ) :
    CellTensorInvariants n →ₗ[ℂ] (Fin (n + 1) → ℂ) where
  toFun x j := cellWordCoordinateLinear n x.1
    (binaryWord (binaryInitialSet n j))
  map_add' x y := by funext j; simp
  map_smul' c x := by funext j; simp

@[simp] theorem binarySectorProbe_apply (n : ℕ) (j : Fin (n + 1)) :
    binarySectorProbe n (binarySectorInvariant n j.val) =
      (Pi.single j (1 : ℂ) : Fin (n + 1) → ℂ) := by
  funext k
  change cellWordCoordinateLinear n (binarySector n j.val)
      (binaryWord (binaryInitialSet n k)) =
    (Pi.single j (1 : ℂ) : Fin (n + 1) → ℂ) k
  rw [binarySector_coordinate]
  simp only [binaryInitialSet_card, Pi.single_apply]
  by_cases h : k = j
  · subst k
    simp
  · rw [if_neg h]
    have hv : k.val ≠ j.val := fun heq => h (Fin.ext heq)
    rw [if_neg hv]

/-- The `n + 1` all-active binary sector sums are linearly independent. -/
theorem binarySector_linearIndependent (n : ℕ) :
    LinearIndependent ℂ
      (fun j : Fin (n + 1) => binarySectorInvariant n j.val) := by
  apply LinearIndependent.of_comp (binarySectorProbe n)
  simpa [Function.comp_def] using
    (Pi.linearIndependent_single_one (Fin (n + 1)) ℂ)

/-- Linear span of the reconstructed all-active binary sectors inside the
full `B4` invariant algebra. -/
def BinarySectorSpan (n : ℕ) :
    Submodule ℂ (CellTensorInvariants n) :=
  Submodule.span ℂ (Set.range
    (fun j : Fin (n + 1) => binarySectorInvariant n j.val))

/-- The all-active binary span has dimension exactly `n + 1`. -/
theorem binarySectorSpan_finrank (n : ℕ) :
    Module.finrank ℂ (BinarySectorSpan n) = n + 1 := by
  rw [BinarySectorSpan,
    finrank_span_eq_card (binarySector_linearIndependent n)]
  simp

theorem binaryWord_mul_compl {n : ℕ} (S : Finset (Fin n)) :
    cellWordBasisElement (binaryWord S) *
      cellWordBasisElement (binaryWord Sᶜ) = binaryTop n := by
  apply cellWordBasisElement_mul_of_stateMul
  intro i
  simp only [binaryWord, binaryTopWord]
  by_cases hi : i ∈ S <;> simp [hi, cellStateMul]

theorem exists_same_membership_of_ne_compl {n : ℕ}
    {S T : Finset (Fin n)} (h : T ≠ Sᶜ) :
    ∃ i, (i ∈ S ↔ i ∈ T) := by
  by_contra hn
  push_neg at hn
  apply h
  ext i
  simp only [Finset.mem_compl]
  rcases hn i with hi | hi <;> simp_all

theorem binaryWord_mul_ne_compl {n : ℕ} (S T : Finset (Fin n))
    (h : T ≠ Sᶜ) :
    cellWordBasisElement (binaryWord S) *
      cellWordBasisElement (binaryWord T) = 0 := by
  unfold cellWordBasisElement
  rw [PiTensorProduct.tprod_mul_tprod]
  obtain ⟨i, hi⟩ := exists_same_membership_of_ne_compl h
  change PiTensorProduct.tprodCoeff ℂ 1
    (fun j => cellBasisElement (binaryWord S j) *
      cellBasisElement (binaryWord T j)) = 0
  apply PiTensorProduct.zero_tprodCoeff' 1 _ i
  rcases hi with ⟨hst, hts⟩
  by_cases hs : i ∈ S
  · have ht := hst hs
    simp [binaryWord, hs, ht, cellBasisElement_mul, cellStateMul]
  · have ht : i ∉ T := by
      intro hit
      exact hs (hts hit)
    simp [binaryWord, hs, ht, cellBasisElement_mul, cellStateMul]

/-- Two binary words multiply to the top tensor exactly when their supports
are complements. -/
theorem binaryWord_mul {n : ℕ} (S T : Finset (Fin n)) :
    cellWordBasisElement (binaryWord S) *
      cellWordBasisElement (binaryWord T) =
        if T = Sᶜ then binaryTop n else 0 := by
  by_cases h : T = Sᶜ
  · subst T
    simp [binaryWord_mul_compl]
  · simp [h, binaryWord_mul_ne_compl S T h]

theorem binarySector_pairing_of_eq (n j k : ℕ) (hjk : j + k = n) :
    binarySector n j * binarySector n k =
      (Nat.choose n j : ℂ) • binaryTop n := by
  simp only [binarySector, Finset.sum_mul, Finset.mul_sum]
  simp_rw [binaryWord_mul]
  calc
    (∑ T ∈ Finset.univ.powersetCard k,
        ∑ S ∈ Finset.univ.powersetCard j,
          if T = Sᶜ then binaryTop n else 0) =
        ∑ _T ∈ Finset.univ.powersetCard k, binaryTop n := by
      apply Finset.sum_congr rfl
      intro T hT
      simp_rw [show ∀ S : Finset (Fin n), T = Sᶜ ↔ S = Tᶜ by
        intro S
        constructor
        · intro h
          ext i
          have hi := congrArg (fun U : Finset (Fin n) => i ∈ U) h
          simp only [Finset.mem_compl] at hi ⊢
          tauto
        · intro h
          ext i
          have hi := congrArg (fun U : Finset (Fin n) => i ∈ U) h
          simp only [Finset.mem_compl] at hi ⊢
          tauto]
      rw [Finset.sum_ite_eq']
      have hcomp : Tᶜ ∈ Finset.univ.powersetCard j := by
        apply Finset.mem_powersetCard.mpr
        refine ⟨Finset.subset_univ _, ?_⟩
        have hcard := (Finset.mem_powersetCard.mp hT).2
        rw [Finset.card_compl, Fintype.card_fin, hcard]
        omega
      simp [hcomp]
    _ = (Nat.choose n j : ℂ) • binaryTop n := by
      rw [Finset.sum_const, Finset.card_powersetCard,
        Finset.card_univ, Fintype.card_fin]
      have hchoose : Nat.choose n k = Nat.choose n j := by
        calc
          Nat.choose n k = Nat.choose n (n - k) :=
            (Nat.choose_symm (by omega : k ≤ n)).symm
          _ = Nat.choose n j := by
            congr 1
            omega
      rw [hchoose]
      exact (Nat.cast_smul_eq_nsmul ℂ (Nat.choose n j) (binaryTop n)).symm

theorem binarySector_pairing_of_ne (n j k : ℕ) (hjk : j + k ≠ n) :
    binarySector n j * binarySector n k = 0 := by
  simp only [binarySector, Finset.sum_mul, Finset.mul_sum]
  apply Finset.sum_eq_zero
  intro T hT
  apply Finset.sum_eq_zero
  intro S hS
  rw [binaryWord_mul]
  rw [if_neg]
  intro hTS
  have hScard := (Finset.mem_powersetCard.mp hS).2
  have hTcard := (Finset.mem_powersetCard.mp hT).2
  have hjn : j ≤ n := by
    calc
      j = S.card := hScard.symm
      _ ≤ Finset.univ.card := Finset.card_le_card (Finset.subset_univ S)
      _ = n := Fintype.card_fin n
  rw [hTS, Finset.card_compl, Fintype.card_fin, hScard] at hTcard
  apply hjk
  omega

/-- Exact complement pairing of the reconstructed all-active binary sector
sums, including `n = 0` and out-of-range zero sectors. -/
theorem binarySector_complement_pairing (n j k : ℕ) :
    binarySector n j * binarySector n k =
      if j + k = n then
        (Nat.choose n j : ℂ) • binaryTop n
      else 0 := by
  by_cases h : j + k = n
  · rw [if_pos h]
    exact binarySector_pairing_of_eq n j k h
  · rw [if_neg h]
    exact binarySector_pairing_of_ne n j k h

end RNT.V2
