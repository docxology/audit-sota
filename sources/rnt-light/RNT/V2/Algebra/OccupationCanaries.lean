import RNT.V2.Algebra.BinarySector

/-!
# Semantic canaries for tensor occupations

These theorems reject three tempting but false identifications: fixed tensors
with coinvariant quotients, a one-cell cube-zero ideal with its tensor-power
counterpart, and asymmetric inputs with permutation-compressible inputs.
-/

noncomputable section

open scoped BigOperators TensorProduct

namespace RNT.V2

open RNT.Algebra

/-- File-local ring structure used by the semantic canaries. -/
local instance occupationCanariesResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Restriction of the certified `A7` augmentation to the actual `B4`
subalgebra. -/
def b4Augmentation : B4 →ₐ[ℂ] ℂ :=
  augmentation.comp B4Subalgebra.val

@[simp] theorem b4Augmentation_cellBasisElement (s : CellState) :
    b4Augmentation (cellBasisElement s) = if s = 0 then 1 else 0 := by
  fin_cases s <;> rfl

/-- Multilinear product of the local `B4` augmentations. -/
def cellTensorAugmentationMultilinear (n : ℕ) :
    MultilinearMap ℂ (fun _ : Fin n => B4) ℂ :=
  (MultilinearMap.mkPiAlgebra ℂ (Fin n) ℂ).compLinearMap
    fun _ => b4Augmentation.toLinearMap

/-- Tensor-product augmentation obtained by multiplying all local
augmentations. -/
def cellTensorAugmentation (n : ℕ) :
    CellResponseTensorPower n →ₐ[ℂ] ℂ :=
  PiTensorProduct.liftAlgHom (cellTensorAugmentationMultilinear n)
    (by simp [cellTensorAugmentationMultilinear,
      MultilinearMap.mkPiAlgebra_apply])
    (by
      intro x y
      simp only [cellTensorAugmentationMultilinear,
        MultilinearMap.compLinearMap_apply,
        MultilinearMap.mkPiAlgebra_apply, LinearMap.coe_coe,
        AlgHom.toLinearMap_apply, map_mul]
      exact Finset.prod_mul_distrib)

@[simp] theorem cellTensorAugmentation_tprod (n : ℕ) (x : Fin n → B4) :
    cellTensorAugmentation n (PiTensorProduct.tprod ℂ x) =
      ∏ i, b4Augmentation (x i) := by
  simp [cellTensorAugmentation, cellTensorAugmentationMultilinear,
    MultilinearMap.mkPiAlgebra_apply]

/-- The actual augmentation ideal of the genuine `B4` tensor power. -/
def CellTensorResponseIdeal (n : ℕ) : Ideal (CellResponseTensorPower n) :=
  RingHom.ker (cellTensorAugmentation n).toRingHom

/-- Pure two-cell tensor with `x` active in the first factor. -/
noncomputable def tensorX0 : CellResponseTensorPower 2 :=
  cellWordBasisElement ![1, 0]

/-- Pure two-cell tensor with `y` active in the first factor. -/
noncomputable def tensorY0 : CellResponseTensorPower 2 :=
  cellWordBasisElement ![2, 0]

/-- Pure two-cell tensor with `x` active in the second factor. -/
noncomputable def tensorX1 : CellResponseTensorPower 2 :=
  cellWordBasisElement ![0, 1]

theorem tensorX0_mem_responseIdeal :
    tensorX0 ∈ CellTensorResponseIdeal 2 := by
  change cellTensorAugmentation 2 tensorX0 = 0
  simp [tensorX0, cellWordBasisElement]

theorem tensorY0_mem_responseIdeal :
    tensorY0 ∈ CellTensorResponseIdeal 2 := by
  change cellTensorAugmentation 2 tensorY0 = 0
  simp [tensorY0, cellWordBasisElement]

theorem tensorX1_mem_responseIdeal :
    tensorX1 ∈ CellTensorResponseIdeal 2 := by
  change cellTensorAugmentation 2 tensorX1 = 0
  simp [tensorX1, cellWordBasisElement]

/-- Three active tensor directions survive although each local factor is
nilpotent. -/
theorem tensor_active_triple_ne_zero :
    tensorX0 * tensorY0 * tensorX1 ≠ 0 := by
  rw [show tensorX0 * tensorY0 = cellWordBasisElement ![3, 0] by
      apply cellWordBasisElement_mul_of_stateMul
      intro i
      fin_cases i <;> rfl]
  rw [show cellWordBasisElement ![3, 0] * tensorX1 =
      cellWordBasisElement ![3, 1] by
      apply cellWordBasisElement_mul_of_stateMul
      intro i
      fin_cases i <;> rfl]
  intro hzero
  have hcoord := congrFun
    (congrArg (cellWordCoordinateLinear 2) hzero) ![3, 1]
  simp at hcoord

theorem tensor_active_triple_mem_cube :
    tensorX0 * tensorY0 * tensorX1 ∈ (CellTensorResponseIdeal 2) ^ 3 := by
  rw [show 3 = 2 + 1 by norm_num, pow_succ, pow_two]
  exact Ideal.mul_mem_mul
    (Ideal.mul_mem_mul tensorX0_mem_responseIdeal tensorY0_mem_responseIdeal)
    tensorX1_mem_responseIdeal

/-- Unlike the one-cell response ideal, the global tensor augmentation ideal
is not cube-zero already at two factors. -/
theorem cellTensorResponseIdeal_cube_ne_bot :
    (CellTensorResponseIdeal 2) ^ 3 ≠ ⊥ := by
  intro hbot
  have hmem : tensorX0 * tensorY0 * tensorX1 ∈
      (⊥ : Ideal (CellResponseTensorPower 2)) := by
    rw [← hbot]
    exact tensor_active_triple_mem_cube
  exact tensor_active_triple_ne_zero (Ideal.mem_bot.mp hmem)

/-- The first factor of a tensor power known to have at least two factors. -/
def firstTensorIndex {n : ℕ} (h : 2 ≤ n) : Fin n :=
  ⟨0, by omega⟩

/-- The second factor of a tensor power known to have at least two factors. -/
def secondTensorIndex {n : ℕ} (h : 2 ≤ n) : Fin n :=
  ⟨1, by omega⟩

theorem firstTensorIndex_ne_secondTensorIndex {n : ℕ} (h : 2 ≤ n) :
    firstTensorIndex h ≠ secondTensorIndex h := by
  intro heq
  have hv := congrArg Fin.val heq
  change (0 : ℕ) = 1 at hv
  omega

/-- A cell word supported at one tensor factor. -/
def singletonCellWord {n : ℕ} (i : Fin n) (s : CellState) : CellWord n :=
  fun j => if j = i then s else 0

/-- The word with the mixed `xy` state in the first factor. -/
def xyAtFirstWord {n : ℕ} (h : 2 ≤ n) : CellWord n :=
  singletonCellWord (firstTensorIndex h) 3

/-- The nonzero target word for the global cube-nilpotence canary. -/
def survivingTripleWord {n : ℕ} (h : 2 ≤ n) : CellWord n :=
  fun j => if j = firstTensorIndex h then 3
    else if j = secondTensorIndex h then 1 else 0

/-- Tensor-basis element with `x` active in the first factor. -/
noncomputable def tensorXAtFirst {n : ℕ} (h : 2 ≤ n) :
    CellResponseTensorPower n :=
  cellWordBasisElement (singletonCellWord (firstTensorIndex h) 1)

/-- Tensor-basis element with `y` active in the first factor. -/
noncomputable def tensorYAtFirst {n : ℕ} (h : 2 ≤ n) :
    CellResponseTensorPower n :=
  cellWordBasisElement (singletonCellWord (firstTensorIndex h) 2)

/-- Tensor-basis element with `x` active in the second factor. -/
noncomputable def tensorXAtSecond {n : ℕ} (h : 2 ≤ n) :
    CellResponseTensorPower n :=
  cellWordBasisElement (singletonCellWord (secondTensorIndex h) 1)

theorem tensorXAtFirst_mem {n : ℕ} (h : 2 ≤ n) :
    tensorXAtFirst h ∈ CellTensorResponseIdeal n := by
  change cellTensorAugmentation n (tensorXAtFirst h) = 0
  unfold tensorXAtFirst cellWordBasisElement
  rw [cellTensorAugmentation_tprod]
  apply Finset.prod_eq_zero (Finset.mem_univ (firstTensorIndex h))
  simp [singletonCellWord]

theorem tensorYAtFirst_mem {n : ℕ} (h : 2 ≤ n) :
    tensorYAtFirst h ∈ CellTensorResponseIdeal n := by
  change cellTensorAugmentation n (tensorYAtFirst h) = 0
  unfold tensorYAtFirst cellWordBasisElement
  rw [cellTensorAugmentation_tprod]
  apply Finset.prod_eq_zero (Finset.mem_univ (firstTensorIndex h))
  simp [singletonCellWord]

theorem tensorXAtSecond_mem {n : ℕ} (h : 2 ≤ n) :
    tensorXAtSecond h ∈ CellTensorResponseIdeal n := by
  change cellTensorAugmentation n (tensorXAtSecond h) = 0
  unfold tensorXAtSecond cellWordBasisElement
  rw [cellTensorAugmentation_tprod]
  apply Finset.prod_eq_zero (Finset.mem_univ (secondTensorIndex h))
  simp [singletonCellWord]

theorem tensor_first_product {n : ℕ} (h : 2 ≤ n) :
    tensorXAtFirst h * tensorYAtFirst h =
      cellWordBasisElement (xyAtFirstWord h) := by
  apply cellWordBasisElement_mul_of_stateMul
  intro j
  by_cases hj : j = firstTensorIndex h <;>
    simp [tensorXAtFirst, tensorYAtFirst, singletonCellWord,
      xyAtFirstWord, hj, cellStateMul]

theorem tensor_surviving_product {n : ℕ} (h : 2 ≤ n) :
    cellWordBasisElement (xyAtFirstWord h) * tensorXAtSecond h =
      cellWordBasisElement (survivingTripleWord h) := by
  apply cellWordBasisElement_mul_of_stateMul
  intro j
  by_cases hj0 : j = firstTensorIndex h
  · subst j
    simp [xyAtFirstWord, singletonCellWord, survivingTripleWord,
      firstTensorIndex_ne_secondTensorIndex h, cellStateMul]
  · by_cases hj1 : j = secondTensorIndex h
    · subst j
      simp [xyAtFirstWord, singletonCellWord, survivingTripleWord,
        firstTensorIndex_ne_secondTensorIndex h, hj0, cellStateMul]
    · simp [xyAtFirstWord, singletonCellWord, survivingTripleWord,
        hj0, hj1, cellStateMul]

theorem tensor_surviving_triple_ne_zero {n : ℕ} (h : 2 ≤ n) :
    tensorXAtFirst h * tensorYAtFirst h * tensorXAtSecond h ≠ 0 := by
  rw [tensor_first_product h, tensor_surviving_product h]
  intro hzero
  have hcoord := congrFun
    (congrArg (cellWordCoordinateLinear n) hzero) (survivingTripleWord h)
  simp at hcoord

/-- For every tensor degree at least two, the genuine tensor augmentation
ideal is not cube-zero. -/
theorem cellTensorResponseIdeal_cube_ne_bot_of_two_le {n : ℕ}
    (h : 2 ≤ n) :
    (CellTensorResponseIdeal n) ^ 3 ≠ ⊥ := by
  intro hbot
  have hcube : tensorXAtFirst h * tensorYAtFirst h * tensorXAtSecond h ∈
      (CellTensorResponseIdeal n) ^ 3 := by
    rw [show 3 = 2 + 1 by norm_num, pow_succ, pow_two]
    exact Ideal.mul_mem_mul
      (Ideal.mul_mem_mul (tensorXAtFirst_mem h) (tensorYAtFirst_mem h))
      (tensorXAtSecond_mem h)
  have hmem : tensorXAtFirst h * tensorYAtFirst h * tensorXAtSecond h ∈
      (⊥ : Ideal (CellResponseTensorPower n)) := by
    rw [← hbot]
    exact hcube
  exact tensor_surviving_triple_ne_zero h (Ideal.mem_bot.mp hmem)

/-- The transposition used by the asymmetry canary. -/
def tensorSwap : Equiv.Perm (Fin 2) := Equiv.swap 0 1

/-- One-sided `x` perturbation used to test failed symmetry. -/
noncomputable def asymmetricX : CellResponseTensorPower 2 :=
  cellWordBasisElement ![1, 0]

/-- Swapped one-sided `x` perturbation used by the asymmetry canary. -/
noncomputable def asymmetricXSwapped : CellResponseTensorPower 2 :=
  cellWordBasisElement ![0, 1]

theorem asymmetricX_swap :
    cellPermutation 2 tensorSwap asymmetricX = asymmetricXSwapped := by
  rw [asymmetricX, asymmetricXSwapped, cellPermutation_wordBasisElement]
  congr 1
  funext i
  fin_cases i <;> decide

theorem asymmetricX_ne_swapped : asymmetricX ≠ asymmetricXSwapped := by
  intro h
  have hc := congrFun (congrArg (cellWordCoordinateLinear 2) h) ![1, 0]
  have hne : (![1, 0] : CellWord 2) ≠ ![0, 1] := by
    intro hw
    have hzero := congrFun hw 0
    norm_num at hzero
  simp [asymmetricX, asymmetricXSwapped, Pi.single_apply, hne] at hc

/-- A one-sided perturbation is not fixed by the swap and therefore is not
represented by the exact invariant occupation equivalence without information
loss. -/
theorem asymmetricX_not_fixed :
    cellPermutation 2 tensorSwap asymmetricX ≠ asymmetricX := by
  rw [asymmetricX_swap]
  exact asymmetricX_ne_swapped.symm

/-- Orbit equivalence induced by the actual tensor permutation action. -/
def TensorOrbitEquivalent {n : ℕ}
    (x y : CellResponseTensorPower n) : Prop :=
  ∃ σ : Equiv.Perm (Fin n), cellPermutation n σ x = y

theorem cellWordBasisElement_injective {n : ℕ} :
    Function.Injective
      (cellWordBasisElement : CellWord n → CellResponseTensorPower n) := by
  intro u v h
  by_contra huv
  have hc := congrArg (cellWordCoordinateLinear n) h
  have heval := congrFun hc u
  simp [Pi.single_apply, huv] at heval

/-- Pure word tensors are in one permutation orbit exactly when their word
occupations agree. -/
theorem wordBasis_orbitEquivalent_iff {n : ℕ} (u v : CellWord n) :
    TensorOrbitEquivalent (cellWordBasisElement u) (cellWordBasisElement v) ↔
      wordOccupation u = wordOccupation v := by
  constructor
  · rintro ⟨σ, hσ⟩
    rw [cellPermutation_wordBasisElement] at hσ
    have hw : u ∘ σ.symm = v := cellWordBasisElement_injective hσ
    rw [← hw]
    exact (wordOccupation_permutation u σ.symm).symm
  · intro hocc
    obtain ⟨σ, hσ⟩ := (wordOccupation_eq_iff u v).mp hocc
    refine ⟨σ.symm, ?_⟩
    rw [cellPermutation_wordBasisElement]
    simpa using congrArg cellWordBasisElement hσ

theorem asymmetricX_orbit_swapped :
    TensorOrbitEquivalent asymmetricX asymmetricXSwapped := by
  exact ⟨tensorSwap, asymmetricX_swap⟩

theorem asymmetric_product_left :
    asymmetricX * tensorY0 = cellWordBasisElement ![3, 0] := by
  apply cellWordBasisElement_mul_of_stateMul
  intro i
  fin_cases i <;> rfl

theorem asymmetric_product_right :
    asymmetricXSwapped * tensorY0 = cellWordBasisElement ![2, 1] := by
  apply cellWordBasisElement_mul_of_stateMul
  intro i
  fin_cases i <;> rfl

theorem asymmetric_target_occupations_ne :
    wordOccupation (![3, 0] : CellWord 2) ≠
      wordOccupation (![2, 1] : CellWord 2) := by
  intro hocc
  obtain ⟨σ, hσ⟩ := (wordOccupation_eq_iff
    (![3, 0] : CellWord 2) (![2, 1] : CellWord 2)).mp hocc
  have hi := congrFun hσ (σ.symm 0)
  simp only [Function.comp_apply, Equiv.apply_symm_apply] at hi
  generalize σ.symm 0 = i at hi
  fin_cases i <;> simp at hi

/-- Coinvariant-style orbit identification is not a multiplicative
congruence: equivalent representatives can leave different orbits after
multiplication by the same asymmetric tensor. -/
theorem tensorOrbitEquivalent_not_mul_congr :
    TensorOrbitEquivalent asymmetricX asymmetricXSwapped ∧
      ¬ TensorOrbitEquivalent
        (asymmetricX * tensorY0) (asymmetricXSwapped * tensorY0) := by
  refine ⟨asymmetricX_orbit_swapped, ?_⟩
  rw [asymmetric_product_left, asymmetric_product_right,
    wordBasis_orbitEquivalent_iff]
  exact asymmetric_target_occupations_ne

/-- Reindex dense cell words by a factor permutation. -/
def wordPermutationEquiv {n : ℕ} (σ : Equiv.Perm (Fin n)) :
    CellWord n ≃ CellWord n where
  toFun w := w ∘ σ
  invFun w := w ∘ σ.symm
  left_inv w := by funext i; simp [Function.comp_def]
  right_inv w := by funext i; simp [Function.comp_def]

/-- Linear span of the ordinary coinvariant relations `x - σx`. -/
def CoinvariantRelations (n : ℕ) :
    Submodule ℂ (CellResponseTensorPower n) :=
  Submodule.span ℂ {z | ∃ (x : CellResponseTensorPower n)
    (σ : Equiv.Perm (Fin n)), z = x - cellPermutation n σ x}

/-- Sum of dense coefficients over one occupation orbit. -/
def orbitTotalLinear {n : ℕ} (a : Occupation n) :
    CellResponseTensorPower n →ₗ[ℂ] ℂ where
  toFun x := (wordsOfOccupation a).sum fun w =>
    cellWordCoordinateLinear n x w
  map_add' x y := by
    simp [map_add, Finset.sum_add_distrib]
  map_smul' c x := by
    simp [map_smul, ← Finset.mul_sum]

theorem orbitTotalLinear_permutation {n : ℕ} (a : Occupation n)
    (σ : Equiv.Perm (Fin n)) (x : CellResponseTensorPower n) :
    orbitTotalLinear a (cellPermutation n σ x) = orbitTotalLinear a x := by
  unfold orbitTotalLinear
  simp only [LinearMap.coe_mk, AddHom.coe_mk,
    congrFun (cellWordCoordinate_permutation σ x)]
  apply Finset.sum_equiv (wordPermutationEquiv σ)
  · intro w
    simp [wordsOfOccupation, wordPermutationEquiv,
      wordOccupation_permutation]
  · intro w _
    rfl

/-- Every linear coinvariant relation has zero total on every occupation
orbit. -/
theorem coinvariantRelations_le_orbitTotal_ker {n : ℕ}
    (a : Occupation n) :
    CoinvariantRelations n ≤ LinearMap.ker (orbitTotalLinear a) := by
  apply Submodule.span_le.mpr
  intro z hz
  rcases hz with ⟨x, σ, rfl⟩
  change orbitTotalLinear a (x - cellPermutation n σ x) = 0
  rw [map_sub, orbitTotalLinear_permutation]
  simp

@[simp] theorem orbitTotalLinear_wordBasis {n : ℕ}
    (a : Occupation n) (u : CellWord n) :
    orbitTotalLinear a (cellWordBasisElement u) =
      if symOccupationEquiv n (wordOccupation u) = a then 1 else 0 := by
  unfold orbitTotalLinear
  simp [wordsOfOccupation, cellWordCoordinate_wordBasisElement,
    Pi.single_apply]

theorem asymmetric_relation_mem :
    asymmetricX - asymmetricXSwapped ∈ CoinvariantRelations 2 := by
  apply Submodule.subset_span
  exact ⟨asymmetricX, tensorSwap, by rw [asymmetricX_swap]⟩

/-- Occupation detected by the nonmultiplicative coinvariant canary. -/
noncomputable def asymmetricTargetOccupation : Occupation 2 :=
  symOccupationEquiv 2 (wordOccupation ![3, 0])

theorem asymmetric_relation_mul_not_mem :
    (asymmetricX - asymmetricXSwapped) * tensorY0 ∉
      CoinvariantRelations 2 := by
  intro hmem
  have hker := coinvariantRelations_le_orbitTotal_ker
    asymmetricTargetOccupation hmem
  change orbitTotalLinear asymmetricTargetOccupation
    ((asymmetricX - asymmetricXSwapped) * tensorY0) = 0 at hker
  rw [sub_mul, asymmetric_product_left, asymmetric_product_right] at hker
  simp only [map_sub, orbitTotalLinear_wordBasis,
    asymmetricTargetOccupation] at hker
  have hne :
      symOccupationEquiv 2 (wordOccupation (![2, 1] : CellWord 2)) ≠
        symOccupationEquiv 2 (wordOccupation (![3, 0] : CellWord 2)) := by
    intro h
    apply asymmetric_target_occupations_ne
    exact (symOccupationEquiv 2).injective h.symm
  simp [hne] at hker

/-- The ordinary linear coinvariant-relation submodule is not closed under
the ambient tensor multiplication.  Therefore the raw coinvariant quotient
does not inherit this ambient product, and it is not the fixed subalgebra. -/
theorem coinvariantRelations_not_mul_closed :
    ∃ r ∈ CoinvariantRelations 2, ∃ v : CellResponseTensorPower 2,
      r * v ∉ CoinvariantRelations 2 :=
  ⟨asymmetricX - asymmetricXSwapped, asymmetric_relation_mem,
    tensorY0, asymmetric_relation_mul_not_mem⟩

/-- Occupation of the corresponding symmetric two-word orbit. -/
noncomputable def symmetricXOccupation : Occupation 2 :=
  symOccupationEquiv 2 (wordOccupation ![1, 0])

/-- The invariant object is an orbit sum, not an identification of its two
distinct constituents. -/
noncomputable def symmetricXOrbit : CellTensorInvariants 2 :=
  occupationOrbitBasis symmetricXOccupation

theorem symmetricXOrbit_left_coefficient :
    cellWordCoordinateLinear 2 symmetricXOrbit.1 ![1, 0] = 1 := by
  change cellWordCoordinateLinear 2
    (occupationOrbitBasis symmetricXOccupation).1 ![1, 0] = 1
  rw [cellWordCoordinate_orbitBasis]
  simp [symmetricXOccupation]

theorem symmetricXOrbit_right_coefficient :
    cellWordCoordinateLinear 2 symmetricXOrbit.1 ![0, 1] = 1 := by
  change cellWordCoordinateLinear 2
    (occupationOrbitBasis symmetricXOccupation).1 ![0, 1] = 1
  rw [cellWordCoordinate_orbitBasis]
  have hocc : wordOccupation ![0, 1] = wordOccupation ![1, 0] := by
    rw [show (![0, 1] : CellWord 2) = ![1, 0] ∘ tensorSwap by
      funext i
      fin_cases i <;> decide]
    exact wordOccupation_permutation ![1, 0] tensorSwap
  simp [symmetricXOccupation, hocc]

end RNT.V2
