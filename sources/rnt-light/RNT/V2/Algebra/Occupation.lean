import RNT.V2.Algebra.CellTensor
import Mathlib.Data.Finsupp.Multiset
import Mathlib.Data.Sym.Card
import Mathlib.Data.Fin.Tuple.Sort

/-!
# Occupation coordinates for permutation-invariant cell tensors

Dense four-state words are classified exactly by their occupation counts.
This module proves that the fixed-point subalgebra of `B4^{⊗ n}` is linearly
equivalent to functions on those occupations and therefore has dimension
`choose (n + 3) 3`.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2

/-- File-local ring structure used by the occupation-coordinate proofs. -/
local instance occupationResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Four occupation counts whose total is the number of tensor factors. -/
abbrev Occupation (n : ℕ) := {a : CellState → ℕ // ∑ i, a i = n}

/-- The unordered multiset represented by a dense cell word. -/
def wordOccupation {n : ℕ} (w : CellWord n) : Sym CellState n :=
  Sym.ofVector ((Equiv.vectorEquivFin CellState n).symm w)

/-- Reindexing a word does not change its occupation. -/
theorem wordOccupation_permutation {n : ℕ} (w : CellWord n)
    (σ : Equiv.Perm (Fin n)) : wordOccupation (w ∘ σ) = wordOccupation w := by
  apply Sym.sound
  change List.Perm (List.Vector.toList (List.Vector.ofFn (w ∘ σ)))
    (List.Vector.toList (List.Vector.ofFn w))
  simpa only [List.Vector.toList_ofFn] using σ.ofFn_comp_perm w

/-- Two dense words have the same occupation exactly when a factor
permutation relates them. -/
theorem wordOccupation_eq_iff {n : ℕ} (u v : CellWord n) :
    wordOccupation u = wordOccupation v ↔
      ∃ σ : Equiv.Perm (Fin n), u ∘ σ = v := by
  constructor
  · intro h
    change Sym.ofVector (List.Vector.ofFn u) =
      Sym.ofVector (List.Vector.ofFn v) at h
    have hm := congrArg Subtype.val h
    change (↑(List.Vector.toList (List.Vector.ofFn u)) : Multiset CellState) =
      ↑(List.Vector.toList (List.Vector.ofFn v)) at hm
    have hp : List.Perm (List.ofFn u) (List.ofFn v) := by
      simpa only [List.Vector.toList_ofFn] using Multiset.coe_eq_coe.mp hm
    have hs : List.Perm (List.ofFn (u ∘ Tuple.sort u))
        (List.ofFn (v ∘ Tuple.sort v)) :=
      (Tuple.sort u).ofFn_comp_perm u |>.trans
        (hp.trans ((Tuple.sort v).ofFn_comp_perm v).symm)
    have heq : u ∘ Tuple.sort u = v ∘ Tuple.sort v :=
      List.ofFn_injective <| List.eq_of_perm_of_sorted hs
        (Tuple.monotone_sort u).ofFn_sorted (Tuple.monotone_sort v).ofFn_sorted
    refine ⟨(Tuple.sort v).symm.trans (Tuple.sort u), ?_⟩
    funext i
    have hi := congrFun heq ((Tuple.sort v).symm i)
    simpa [Function.comp_def] using hi
  · rintro ⟨σ, hs⟩
    rw [← hs]
    exact (wordOccupation_permutation u σ).symm

/-- Every unordered occupation has a dense representative. -/
theorem wordOccupation_surjective (n : ℕ) :
    Function.Surjective
      (wordOccupation : CellWord n → Sym CellState n) := by
  intro a
  obtain ⟨v, hv⟩ := Quotient.exists_rep (Sym.symEquivSym' a)
  refine ⟨Equiv.vectorEquivFin CellState n v, ?_⟩
  have h := congrArg Sym.symEquivSym'.symm hv
  simpa [wordOccupation, Equiv.vectorEquivFin, Sym.symEquivSym', Sym.ofVector] using h

/-- A chosen dense representative of an unordered occupation. -/
noncomputable def wordRepresentative {n : ℕ} (a : Sym CellState n) :
    CellWord n :=
  Classical.choose (wordOccupation_surjective n a)

@[simp] theorem wordOccupation_representative {n : ℕ} (a : Sym CellState n) :
    wordOccupation (wordRepresentative a) = a :=
  Classical.choose_spec (wordOccupation_surjective n a)

/-- Dense coordinate functions fixed by all factor permutations. -/
def CellCoordinateInvariants (n : ℕ) : Submodule ℂ (CellWord n → ℂ) where
  carrier := {f | ∀ (σ : Equiv.Perm (Fin n)) w, f (w ∘ σ) = f w}
  zero_mem' := by simp
  add_mem' := by aesop
  smul_mem' := by aesop

/-- Orbit-constant dense functions are exactly functions on unordered
occupations. -/
noncomputable def coordinateInvariantEquiv (n : ℕ) :
    CellCoordinateInvariants n ≃ₗ[ℂ] (Sym CellState n → ℂ) where
  toFun f a := f.1 (wordRepresentative a)
  invFun g := ⟨fun w => g (wordOccupation w), by
    intro σ w
    change g (wordOccupation (w ∘ σ)) = g (wordOccupation w)
    rw [wordOccupation_permutation]⟩
  left_inv f := by
    apply Subtype.ext
    funext w
    obtain ⟨σ, hs⟩ := (wordOccupation_eq_iff
      (wordRepresentative (wordOccupation w)) w).mp
        (wordOccupation_representative _)
    exact (f.2 σ _).symm.trans (congrArg f.1 hs)
  right_inv g := by
    funext a
    simp
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Tensor invariants and orbit-constant dense coordinates are exactly
equivalent. -/
noncomputable def invariantCoordinateEquiv (n : ℕ) :
    CellTensorInvariants n ≃ₗ[ℂ] CellCoordinateInvariants n where
  toFun x := ⟨cellWordCoordinateEquiv n x.1, by
    intro σ w
    have hp := congrFun (cellWordCoordinate_permutation σ x.1) w
    rw [x.2 σ] at hp
    exact hp.symm⟩
  invFun f := ⟨(cellWordCoordinateEquiv n).symm f.1, by
    intro σ
    apply (cellWordCoordinateEquiv n).injective
    funext w
    change cellWordCoordinateLinear n
      (cellPermutation n σ ((cellWordCoordinateEquiv n).symm f.1)) w = _
    rw [congrFun
      (cellWordCoordinate_permutation σ ((cellWordCoordinateEquiv n).symm f.1)) w]
    exact ((congrFun ((cellWordCoordinateEquiv n).apply_symm_apply f.1)
      (w ∘ σ)).trans (f.2 σ w)).trans
      (congrFun ((cellWordCoordinateEquiv n).apply_symm_apply f.1) w).symm⟩
  left_inv x := by
    apply Subtype.ext
    exact (cellWordCoordinateEquiv n).symm_apply_apply x.1
  right_inv f := by
    apply Subtype.ext
    exact (cellWordCoordinateEquiv n).apply_symm_apply f.1
  map_add' x y := by
    apply Subtype.ext
    exact (cellWordCoordinateEquiv n).map_add x.1 y.1
  map_smul' c x := by
    apply Subtype.ext
    exact (cellWordCoordinateEquiv n).map_smul c x.1

/-- Unordered four-state words are exactly four occupation counts summing to
`n`. -/
def symOccupationEquiv (n : ℕ) : Sym CellState n ≃ Occupation n :=
  Sym.equivNatSumOfFintype CellState n

/-- Named finite enumeration witness for occupation vectors. -/
noncomputable def occupationFintype (n : ℕ) : Fintype (Occupation n) :=
  Fintype.ofEquiv (Sym CellState n) (symOccupationEquiv n)

/-- File-local finite enumeration of occupation indices. -/
local instance occupationFinite (n : ℕ) : Fintype (Occupation n) :=
  occupationFintype n

/-- Reindex functions along the exact equivalence between unordered words and
occupation vectors. -/
def symOccupationFunctionEquiv (n : ℕ) :
    (Sym CellState n → ℂ) ≃ₗ[ℂ] (Occupation n → ℂ) where
  toFun f a := f ((symOccupationEquiv n).symm a)
  invFun g a := g (symOccupationEquiv n a)
  left_inv f := by
    funext a
    simp
  right_inv g := by
    funext a
    simp
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Exact occupation-coordinate representation of the invariant tensor
subalgebra.  Its values are common dense-word coefficients, not orbit totals
or orbit averages. -/
noncomputable def occupationCoordinateEquiv (n : ℕ) :
    CellTensorInvariants n ≃ₗ[ℂ] (Occupation n → ℂ) :=
  (invariantCoordinateEquiv n).trans
    ((coordinateInvariantEquiv n).trans (symOccupationFunctionEquiv n))

/-- Reading the occupation of a word returns that word's common coefficient. -/
theorem occupationCoordinateEquiv_apply_word {n : ℕ}
    (x : CellTensorInvariants n) (w : CellWord n) :
    occupationCoordinateEquiv n x
        (symOccupationEquiv n (wordOccupation w)) =
      cellWordCoordinateLinear n x.1 w := by
  change cellWordCoordinateLinear n x.1
      (wordRepresentative
        ((symOccupationEquiv n).symm
          (symOccupationEquiv n (wordOccupation w)))) =
    cellWordCoordinateLinear n x.1 w
  rw [Equiv.symm_apply_apply]
  obtain ⟨σ, hσ⟩ := (wordOccupation_eq_iff
    (wordRepresentative (wordOccupation w)) w).mp
      (wordOccupation_representative _)
  have hfixed := (invariantCoordinateEquiv n x).2 σ
    (wordRepresentative (wordOccupation w))
  exact hfixed.symm.trans (congrArg (cellWordCoordinateLinear n x.1) hσ)

/-- The invariant basis vector whose selected occupation has common
coefficient one and whose other occupations have coefficient zero. -/
noncomputable def occupationOrbitBasis {n : ℕ} (a : Occupation n) :
    CellTensorInvariants n :=
  (occupationCoordinateEquiv n).symm (Pi.single a 1)

@[simp] theorem occupationCoordinate_orbitBasis {n : ℕ} (a : Occupation n) :
    occupationCoordinateEquiv n (occupationOrbitBasis a) = Pi.single a 1 :=
  (occupationCoordinateEquiv n).apply_symm_apply _

/-- Dense coordinates of an occupation basis vector are exactly the indicator
of its word orbit. -/
theorem cellWordCoordinate_orbitBasis {n : ℕ} (a : Occupation n)
    (w : CellWord n) :
    cellWordCoordinateLinear n (occupationOrbitBasis a).1 w =
      if symOccupationEquiv n (wordOccupation w) = a then 1 else 0 := by
  have h := congrFun (occupationCoordinate_orbitBasis a)
    (symOccupationEquiv n (wordOccupation w))
  rw [occupationCoordinateEquiv_apply_word] at h
  simpa [Pi.single_apply] using h

/-- Dense words belonging to one occupation orbit. -/
def wordsOfOccupation {n : ℕ} (a : Occupation n) : Finset (CellWord n) :=
  Finset.univ.filter fun w =>
    symOccupationEquiv n (wordOccupation w) = a

/-- The literal unnormalized sum of all dense word basis vectors in one
occupation orbit. -/
noncomputable def occupationOrbitSum {n : ℕ} (a : Occupation n) :
    CellResponseTensorPower n :=
  ∑ w ∈ wordsOfOccupation a, cellWordBasisElement w

theorem cellWordCoordinate_occupationOrbitSum {n : ℕ}
    (a : Occupation n) (w : CellWord n) :
    cellWordCoordinateLinear n (occupationOrbitSum a) w =
      if symOccupationEquiv n (wordOccupation w) = a then 1 else 0 := by
  simp only [occupationOrbitSum, map_sum, Finset.sum_apply,
    cellWordCoordinate_wordBasisElement, Pi.single_apply]
  simp [wordsOfOccupation]

/-- Decoding a unit occupation coordinate is the unnormalized orbit sum: each
dense word in the orbit occurs once. -/
theorem occupationOrbitBasis_eq_orbitSum {n : ℕ} (a : Occupation n) :
    (occupationOrbitBasis a).1 = occupationOrbitSum a := by
  apply (cellWordCoordinateEquiv n).injective
  funext w
  change cellWordCoordinateLinear n (occupationOrbitBasis a).1 w =
    cellWordCoordinateLinear n (occupationOrbitSum a) w
  rw [cellWordCoordinate_orbitBasis,
    cellWordCoordinate_occupationOrbitSum]

@[simp] theorem cellBasis_mul_coordinate {i j k : CellState} :
    b4CoordinateEquiv (cellBasisElement i * cellBasisElement j) k =
      if cellStateMul i j = some k then 1 else 0 := by
  fin_cases i <;> fin_cases j <;> fin_cases k <;>
    simp [cellStateMul, cellBasisElement_mul, Pi.single_apply, eq_comm]

/-- Pointwise compatibility of two input words with one output word under the
local `B4` multiplication table. -/
def Compatible {n : ℕ} (u v w : CellWord n) : Prop :=
  ∀ i, cellStateMul (u i) (v i) = some (w i)

/-- Constructive pointwise decision procedure for word compatibility. -/
local instance compatibleDecidable {n : ℕ} (u v w : CellWord n) :
    Decidable (Compatible u v w) := by
  exact Fintype.decidableForallFintype

theorem wordBasis_mul_coordinate {n : ℕ} (u v w : CellWord n) :
    cellWordCoordinateLinear n
        (cellWordBasisElement u * cellWordBasisElement v) w =
      if Compatible u v w then 1 else 0 := by
  unfold cellWordBasisElement
  rw [PiTensorProduct.tprod_mul_tprod, cellWordCoordinateLinear_tprod]
  change (∏ i, b4CoordinateEquiv
    (cellBasisElement (u i) * cellBasisElement (v i)) (w i)) = _
  simp_rw [cellBasis_mul_coordinate]
  by_cases h : Compatible u v w
  · rw [if_pos h]
    exact Finset.prod_eq_one fun i _ => if_pos (h i)
  · rw [if_neg h]
    have hn : ∃ i, cellStateMul (u i) (v i) ≠ some (w i) := by
      simpa [Compatible] using h
    obtain ⟨i, hi⟩ := hn
    exact Finset.prod_eq_zero (Finset.mem_univ i) (if_neg hi)

/-- Ordered compatible dense factorizations of an output word with prescribed
input occupations. -/
def occupationFactorizations {n : ℕ} (a b : Occupation n)
    (w : CellWord n) : Finset (CellWord n × CellWord n) :=
  ((wordsOfOccupation a).product (wordsOfOccupation b)).filter fun uv =>
    Compatible uv.1 uv.2 w

/-- Integral factorization count underlying occupation multiplication. -/
def occupationFactorizationCount {n : ℕ} (a b : Occupation n)
    (w : CellWord n) : ℕ :=
  (occupationFactorizations a b w).card

theorem occupationOrbitSum_mul_coordinate {n : ℕ}
    (a b : Occupation n) (w : CellWord n) :
    cellWordCoordinateLinear n (occupationOrbitSum a * occupationOrbitSum b) w =
      (occupationFactorizationCount a b w : ℂ) := by
  simp only [occupationOrbitSum, Finset.sum_mul, Finset.mul_sum, map_sum,
    Finset.sum_apply, wordBasis_mul_coordinate]
  rw [Finset.sum_comm]
  calc
    (∑ u ∈ wordsOfOccupation a, ∑ v ∈ wordsOfOccupation b,
        if Compatible u v w then 1 else 0) =
        ∑ uv ∈ (wordsOfOccupation a).product (wordsOfOccupation b),
          if Compatible uv.1 uv.2 w then 1 else 0 :=
      (Finset.sum_product (wordsOfOccupation a) (wordsOfOccupation b)
        (fun uv => if Compatible uv.1 uv.2 w then (1 : ℂ) else 0)).symm
    _ = ((occupationFactorizations a b w).card : ℂ) := by
      unfold occupationFactorizations
      exact Finset.sum_boole (α := ℂ)
        (fun uv : CellWord n × CellWord n => Compatible uv.1 uv.2 w)
        ((wordsOfOccupation a).product (wordsOfOccupation b))
    _ = (occupationFactorizationCount a b w : ℂ) := rfl

/-- The factorization count is constant on every output occupation orbit. -/
theorem occupationFactorizationCount_permutation {n : ℕ}
    (a b : Occupation n) (w : CellWord n) (σ : Equiv.Perm (Fin n)) :
    occupationFactorizationCount a b (w ∘ σ) =
      occupationFactorizationCount a b w := by
  unfold occupationFactorizationCount
  apply Finset.card_bij
      (fun uv _ => (uv.1 ∘ σ.symm, uv.2 ∘ σ.symm))
  · intro uv huv
    rcases Finset.mem_filter.mp huv with ⟨huv, hcomp⟩
    rcases Finset.mem_product.mp huv with ⟨hu, hv⟩
    have hua := (Finset.mem_filter.mp hu).2
    have hvb := (Finset.mem_filter.mp hv).2
    apply Finset.mem_filter.mpr
    refine ⟨Finset.mem_product.mpr ⟨?_, ?_⟩, ?_⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by
        simpa only [wordOccupation_permutation] using hua⟩
    · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by
        simpa only [wordOccupation_permutation] using hvb⟩
    · intro i
      have hi := hcomp (σ.symm i)
      simpa [Function.comp_def] using hi
  · intro uv₁ _ uv₂ _ heq
    apply Prod.ext
    · funext i
      have hi := congrArg (fun p => p.1 (σ i)) heq
      simpa [Function.comp_def] using hi
    · funext i
      have hi := congrArg (fun p => p.2 (σ i)) heq
      simpa [Function.comp_def] using hi
  · intro uv huv
    refine ⟨(uv.1 ∘ σ, uv.2 ∘ σ), ?_, ?_⟩
    · rcases Finset.mem_filter.mp huv with ⟨huv, hcomp⟩
      rcases Finset.mem_product.mp huv with ⟨hu, hv⟩
      have hua := (Finset.mem_filter.mp hu).2
      have hvb := (Finset.mem_filter.mp hv).2
      apply Finset.mem_filter.mpr
      refine ⟨Finset.mem_product.mpr ⟨?_, ?_⟩, ?_⟩
      · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by
          simpa only [wordOccupation_permutation] using hua⟩
      · exact Finset.mem_filter.mpr ⟨Finset.mem_univ _, by
          simpa only [wordOccupation_permutation] using hvb⟩
      · intro i
        have hi := hcomp (σ i)
        simpa [Function.comp_def] using hi
    · apply Prod.ext <;> funext i <;> simp [Function.comp_def]

/-- The explicit integral structure coefficient for three occupations.  It
counts ordered compatible dense factorizations of one chosen output word;
permutation invariance makes the representative immaterial. -/
def occupationMulCoeff {n : ℕ}
    (a b c : Occupation n) : ℕ :=
  occupationFactorizationCount a b
    (wordRepresentative ((symOccupationEquiv n).symm c))

theorem occupationFactorizationCount_eq_coeff {n : ℕ}
    (a b : Occupation n) (w : CellWord n) :
    occupationFactorizationCount a b w =
      occupationMulCoeff a b (symOccupationEquiv n (wordOccupation w)) := by
  obtain ⟨σ, hσ⟩ := (wordOccupation_eq_iff
    (wordRepresentative (wordOccupation w)) w).mp
      (wordOccupation_representative _)
  unfold occupationMulCoeff
  simp only [Equiv.symm_apply_apply]
  calc
    occupationFactorizationCount a b w =
        occupationFactorizationCount a b
          (wordRepresentative (wordOccupation w) ∘ σ) :=
      congrArg (occupationFactorizationCount a b) hσ.symm
    _ = occupationFactorizationCount a b
        (wordRepresentative (wordOccupation w)) :=
      occupationFactorizationCount_permutation _ _ _ _

/-- Explicit multiplication law for the unnormalized occupation basis. -/
theorem occupationOrbitSum_mul {n : ℕ} (a b : Occupation n) :
    occupationOrbitSum a * occupationOrbitSum b =
      ∑ c : Occupation n,
        (occupationMulCoeff a b c : ℂ) • occupationOrbitSum c := by
  apply (cellWordCoordinateEquiv n).injective
  funext w
  change cellWordCoordinateLinear n (occupationOrbitSum a * occupationOrbitSum b) w =
    cellWordCoordinateLinear n
      (∑ c : Occupation n,
        (occupationMulCoeff a b c : ℂ) • occupationOrbitSum c) w
  rw [occupationOrbitSum_mul_coordinate]
  simp only [map_sum, Finset.sum_apply, map_smul, Pi.smul_apply,
    cellWordCoordinate_occupationOrbitSum, smul_eq_mul]
  rw [occupationFactorizationCount_eq_coeff]
  simp

/-- Equivalent multiplication law stated inside the actual invariant
subalgebra. -/
theorem occupationOrbitBasis_mul {n : ℕ} (a b : Occupation n) :
    occupationOrbitBasis a * occupationOrbitBasis b =
      ∑ c : Occupation n,
        (occupationMulCoeff a b c : ℂ) • occupationOrbitBasis c := by
  apply Subtype.ext
  change (Subalgebra.val (CellTensorInvariants n))
      (occupationOrbitBasis a * occupationOrbitBasis b) =
    (Subalgebra.val (CellTensorInvariants n))
      (∑ c : Occupation n,
        (occupationMulCoeff a b c : ℂ) • occupationOrbitBasis c)
  rw [map_mul, map_sum]
  simp_rw [map_smul]
  have hval (c : Occupation n) :
      (Subalgebra.val (CellTensorInvariants n)) (occupationOrbitBasis c) =
        occupationOrbitSum c :=
    occupationOrbitBasis_eq_orbitSum c
  simp_rw [hval]
  exact occupationOrbitSum_mul a b

/-- The repeated-state target used to detect a missing factor of two. -/
noncomputable def orbitCanaryXX : CellResponseTensorPower 2 :=
  cellWordBasisElement ![1, 1]

/-- The square of the two-word orbit sum has multiplicity two.  Orbit
averaging or unordered-factor counting fails this identity. -/
theorem orbitCanaryX_sq :
    orbitCanaryX * orbitCanaryX = (2 : ℂ) • orbitCanaryXX := by
  apply (cellWordCoordinateEquiv 2).injective
  funext w
  change cellWordCoordinateLinear 2 (orbitCanaryX * orbitCanaryX) w =
    cellWordCoordinateLinear 2 ((2 : ℂ) • orbitCanaryXX) w
  simp only [orbitCanaryX, add_mul, mul_add, map_add,
    map_smul, Pi.smul_apply, Pi.add_apply, orbitCanaryXX,
    cellWordCoordinate_wordBasisElement, Pi.single_apply]
  simp_rw [wordBasis_mul_coordinate]
  rw [show w = ![w 0, w 1] by funext i; fin_cases i <;> rfl]
  generalize w 0 = i
  generalize w 1 = j
  fin_cases i <;> fin_cases j <;>
    simp [Compatible, Fin.forall_fin_two, cellStateMul, Fin.cons_inj,
      Matrix.cons_val_zero, Matrix.cons_val_one] <;> norm_num
  all_goals
    intro h
    have hp := congrArg
      (fun f : CellWord 2 => (Fin.val (f 0), Fin.val (f 1))) h
    norm_num at hp
    try omega

/-- Number of four-state occupations at tensor degree `n`. -/
theorem symCellState_card (n : ℕ) :
    Fintype.card (Sym CellState n) = Nat.choose (n + 3) 3 := by
  rw [Sym.card_sym_eq_choose]
  norm_num
  calc
    (3 + n).choose n = (n + 3).choose n := by rw [Nat.add_comm 3 n]
    _ = (n + 3).choose ((n + 3) - n) :=
      (Nat.choose_symm (by omega : n ≤ n + 3)).symm
    _ = (n + 3).choose 3 := by
      congr 1
      omega

/-- Dimension of orbit-constant dense coordinate functions. -/
theorem cellCoordinateInvariants_finrank (n : ℕ) :
    Module.finrank ℂ (CellCoordinateInvariants n) = Nat.choose (n + 3) 3 := by
  rw [LinearEquiv.finrank_eq (coordinateInvariantEquiv n)]
  rw [Module.finrank_fintype_fun_eq_card]
  exact symCellState_card n

/-- The permutation-invariant cell tensor algebra has cubic dimension
`choose (n + 3) 3`. -/
theorem cellTensorInvariants_finrank (n : ℕ) :
    Module.finrank ℂ (CellTensorInvariants n) = Nat.choose (n + 3) 3 := by
  rw [LinearEquiv.finrank_eq (invariantCoordinateEquiv n)]
  exact cellCoordinateInvariants_finrank n

end RNT.V2
