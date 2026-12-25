import RNT.V2.Algebra.TensorPower
import Mathlib.RingTheory.PiTensorProduct
import Mathlib.Data.Finsupp.Multiset
import Mathlib.Data.Sym.Card
import Mathlib.Data.Fin.Tuple.Sort
import Mathlib.LinearAlgebra.Multilinear.Pi
import Mathlib.LinearAlgebra.StdBasis
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas

/-!
# Full A7 permutation invariants

The four-state cell algebra and the full seven-state response algebra have
different occupation spaces.  This module constructs the actual permutation
fixed subalgebra of `A7^{⊗ n}` and proves its dimension independently, so the
two carriers cannot be conflated.
-/

noncomputable section

open scoped TensorProduct BigOperators

namespace RNT.V2

open RNT.Algebra
open RNT.Algebra.BasisAlgebra

/-- File-local ring structure used by the full `A7` occupation proofs. -/
local instance fullOccupationResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Named ring witness for a full response tensor power. -/
noncomputable def responseTensorCommRing (n : ℕ) :
    CommRing (ResponseTensorPower n) := inferInstance

local instance fullOccupationTensorFree (n : ℕ) :
    Module.Free ℂ (ResponseTensorPower n) :=
  responseTensorPowerFree n

/-- Named finiteness witness for a full response tensor power. -/
theorem responseTensorPowerFinite (n : ℕ) :
    Module.Finite ℂ (ResponseTensorPower n) :=
  Module.finite_of_finrank_pos (by
    rw [responseTensorPower_finrank]
    positivity)

/-- Reindex all `A7` tensor factors by a permutation. -/
def fullResponsePermutationLinearEquiv (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    ResponseTensorPower n ≃ₗ[ℂ] ResponseTensorPower n :=
  PiTensorProduct.reindex ℂ (fun _ : Fin n => ResponseAlgebra) σ

theorem fullResponsePermutation_map_one (n : ℕ)
    (σ : Equiv.Perm (Fin n)) :
    fullResponsePermutationLinearEquiv n σ 1 = 1 := by
  simp [fullResponsePermutationLinearEquiv,
    PiTensorProduct.one_def, Pi.one_def]

theorem fullResponsePermutation_map_mul (n : ℕ)
    (σ : Equiv.Perm (Fin n)) (x y : ResponseTensorPower n) :
    fullResponsePermutationLinearEquiv n σ (x * y) =
      fullResponsePermutationLinearEquiv n σ x *
        fullResponsePermutationLinearEquiv n σ y := by
  induction x using PiTensorProduct.induction_on with
  | smul_tprod r x =>
      induction y using PiTensorProduct.induction_on with
      | smul_tprod q y =>
          simp [fullResponsePermutationLinearEquiv, Pi.mul_def,
            PiTensorProduct.smul_tprod_mul_smul_tprod]
      | add y z hy hz => simp [mul_add, hy, hz]
  | add x z hx hz => simp [add_mul, hx, hz]

/-- Factor permutations act on the full response tensor by algebra
equivalences. -/
def fullResponsePermutation (n : ℕ) (σ : Equiv.Perm (Fin n)) :
    ResponseTensorPower n ≃ₐ[ℂ] ResponseTensorPower n :=
  AlgEquiv.ofLinearEquiv (fullResponsePermutationLinearEquiv n σ)
    (fullResponsePermutation_map_one n σ)
    (fullResponsePermutation_map_mul n σ)

@[simp] theorem fullResponsePermutation_refl (n : ℕ) :
    fullResponsePermutation n (Equiv.refl (Fin n)) = AlgEquiv.refl := by
  apply AlgEquiv.ext
  intro x
  change (PiTensorProduct.reindex ℂ
    (fun _ : Fin n => ResponseAlgebra) (Equiv.refl (Fin n))) x = x
  rw [PiTensorProduct.reindex_refl]
  rfl

theorem fullResponsePermutation_trans (n : ℕ)
    (σ τ : Equiv.Perm (Fin n)) :
    fullResponsePermutation n (σ.trans τ) =
      (fullResponsePermutation n σ).trans
        (fullResponsePermutation n τ) := by
  apply AlgEquiv.ext
  intro x
  change (PiTensorProduct.reindex ℂ
      (fun _ : Fin n => ResponseAlgebra) (σ.trans τ)) x =
    ((PiTensorProduct.reindex ℂ
      (fun _ : Fin n => ResponseAlgebra) σ).trans
        (PiTensorProduct.reindex ℂ
          (fun _ : Fin n => ResponseAlgebra) τ)) x
  rw [PiTensorProduct.reindex_trans]

theorem fullResponsePermutation_mul (n : ℕ)
    (σ τ : Equiv.Perm (Fin n)) :
    fullResponsePermutation n (σ * τ) =
      fullResponsePermutation n σ * fullResponsePermutation n τ := by
  rw [Equiv.Perm.mul_def, fullResponsePermutation_trans]
  rfl

/-- The genuine permutation-group action on the full response tensor
algebra. -/
def fullResponsePermutationMonoidHom (n : ℕ) :
    Equiv.Perm (Fin n) →*
      (ResponseTensorPower n ≃ₐ[ℂ] ResponseTensorPower n) where
  toFun := fullResponsePermutation n
  map_one' := fullResponsePermutation_refl n
  map_mul' := fullResponsePermutation_mul n

/-- Actual fixed-point subalgebra of the full `A7` tensor power. -/
def FullResponseTensorInvariants (n : ℕ) :
    Subalgebra ℂ (ResponseTensorPower n) where
  carrier := {x | ∀ σ : Equiv.Perm (Fin n),
    fullResponsePermutation n σ x = x}
  zero_mem' := by simp
  one_mem' := by simp [fullResponsePermutation_map_one]
  add_mem' := by aesop
  mul_mem' := by aesop
  algebraMap_mem' := by simp

/-- A dense full-response word chooses one of seven basis states per factor. -/
abbrev FullResponseWord (n : ℕ) := Fin n → NilpotentDGBasis

@[simp] theorem coordinateEquiv_basis (s : NilpotentDGBasis) :
    coordinateEquiv (basis s) = Pi.single s 1 := by
  funext i
  cases s <;> cases i <;>
    simp [coordinateEquiv, Pi.single_apply, basis]

/-- Pointwise multiplication of dense seven-state coordinate families. -/
def fullWordCoordinateFamily (n : ℕ) :
    MultilinearMap ℂ
      (fun _ : Fin n ↦ NilpotentDGBasis → ℂ)
      (FullResponseWord n → ℂ) :=
  MultilinearMap.piFamily fun _ ↦
    MultilinearMap.mkPiAlgebra ℂ (Fin n) ℂ

/-- Multilinear dense-word coordinates induced from the `A7` basis. -/
def fullWordCoordinateMultilinear (n : ℕ) :
    MultilinearMap ℂ
      (fun _ : Fin n ↦ ResponseAlgebra)
      (FullResponseWord n → ℂ) :=
  (fullWordCoordinateFamily n).compLinearMap fun _ ↦
    coordinateEquiv.toLinearMap

/-- Dense word coordinates on the genuine full response tensor. -/
def fullWordCoordinateLinear (n : ℕ) :
    ResponseTensorPower n →ₗ[ℂ] (FullResponseWord n → ℂ) :=
  PiTensorProduct.lift (fullWordCoordinateMultilinear n)

@[simp] theorem fullWordCoordinateLinear_tprod (n : ℕ)
    (x : Fin n → ResponseAlgebra) (w : FullResponseWord n) :
    fullWordCoordinateLinear n (PiTensorProduct.tprod ℂ x) w =
      ∏ i, coordinateEquiv (x i) (w i) := by
  simp [fullWordCoordinateLinear, fullWordCoordinateMultilinear,
    fullWordCoordinateFamily, MultilinearMap.mkPiAlgebra_apply]

/-- Pure tensor represented by one seven-state word. -/
noncomputable def fullWordBasisElement {n : ℕ}
    (w : FullResponseWord n) : ResponseTensorPower n :=
  PiTensorProduct.tprod ℂ fun i ↦ basis (w i)

@[simp] theorem fullWordCoordinate_wordBasisElement {n : ℕ}
    (w : FullResponseWord n) :
    fullWordCoordinateLinear n (fullWordBasisElement w) =
      Pi.single w 1 := by
  unfold fullWordBasisElement fullWordCoordinateLinear
    fullWordCoordinateMultilinear
  rw [PiTensorProduct.lift.tprod]
  change fullWordCoordinateFamily n
      (fun i ↦ coordinateEquiv (basis (w i))) = Pi.single w 1
  simp only [coordinateEquiv_basis]
  unfold fullWordCoordinateFamily
  rw [MultilinearMap.piFamily_single]
  simp

theorem fullWordCoordinateLinear_surjective (n : ℕ) :
    Function.Surjective (fullWordCoordinateLinear n) := by
  intro f
  refine ⟨∑ w, f w • fullWordBasisElement w, ?_⟩
  rw [map_sum]
  simp_rw [map_smul, fullWordCoordinate_wordBasisElement]
  simpa [Pi.basisFun_repr, Pi.basisFun_apply] using
    (Pi.basisFun ℂ (FullResponseWord n)).sum_repr f

/-- Exact dense coordinates of the full response tensor power. -/
noncomputable def fullWordCoordinateEquiv (n : ℕ) :
    ResponseTensorPower n ≃ₗ[ℂ] (FullResponseWord n → ℂ) := by
  letI : Module.Finite ℂ (ResponseTensorPower n) :=
    responseTensorPowerFinite n
  apply LinearEquiv.ofBijective (fullWordCoordinateLinear n)
  have hfin :
      Module.finrank ℂ (ResponseTensorPower n) =
        Module.finrank ℂ (FullResponseWord n → ℂ) := by
    rw [responseTensorPower_finrank, Module.finrank_fintype_fun_eq_card]
    rw [Fintype.card_fun, Fintype.card_fin,
      RNT.Algebra.BasisAlgebra.basis_cardinality]
  exact ⟨(LinearMap.injective_iff_surjective_of_finrank_eq_finrank hfin).2
      (fullWordCoordinateLinear_surjective n),
    fullWordCoordinateLinear_surjective n⟩

/-- Full tensor coordinates transform by precomposition under factor
permutations. -/
theorem fullWordCoordinate_permutation {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (x : ResponseTensorPower n) :
    fullWordCoordinateLinear n (fullResponsePermutation n σ x) =
      fun w ↦ fullWordCoordinateLinear n x (w ∘ σ) := by
  induction x using PiTensorProduct.induction_on with
  | smul_tprod r x =>
      funext w
      simp only [map_smul, Pi.smul_apply, fullWordCoordinateLinear_tprod,
        fullResponsePermutation, AlgEquiv.ofLinearEquiv_apply,
        fullResponsePermutationLinearEquiv,
        PiTensorProduct.reindex_tprod, Function.comp_apply]
      congr 1
      simpa only [Equiv.apply_symm_apply] using
        (Equiv.prod_comp σ.symm fun i ↦
          coordinateEquiv (x i) (w (σ i)))
  | add x y hx hy =>
      funext w
      simp only [map_add, Pi.add_apply, hx, hy]

/-- Full seven-state occupation counts. -/
abbrev FullOccupation (n : ℕ) :=
  {a : NilpotentDGBasis → ℕ // ∑ i, a i = n}

/-- Unordered multiset represented by a dense full-response word. -/
def fullWordOccupation {n : ℕ} (w : FullResponseWord n) :
    Sym NilpotentDGBasis n :=
  Sym.ofVector ((Equiv.vectorEquivFin NilpotentDGBasis n).symm w)

theorem fullWordOccupation_permutation {n : ℕ}
    (w : FullResponseWord n) (σ : Equiv.Perm (Fin n)) :
    fullWordOccupation (w ∘ σ) = fullWordOccupation w := by
  apply Sym.sound
  change List.Perm (List.Vector.toList (List.Vector.ofFn (w ∘ σ)))
    (List.Vector.toList (List.Vector.ofFn w))
  simpa only [List.Vector.toList_ofFn] using σ.ofFn_comp_perm w

/-- A deterministic local order used only to classify finite word orbits. -/
noncomputable def nilpotentBasisLinearOrder :
    LinearOrder NilpotentDGBasis :=
  LinearOrder.lift' (Fintype.equivFin NilpotentDGBasis)
    (Fintype.equivFin NilpotentDGBasis).injective

/-- File-local order transported from the finite seven-state basis. -/
local instance fullOccupationBasisLinearOrder :
    LinearOrder NilpotentDGBasis := nilpotentBasisLinearOrder

theorem fullWordOccupation_eq_iff {n : ℕ}
    (u v : FullResponseWord n) :
    fullWordOccupation u = fullWordOccupation v ↔
      ∃ σ : Equiv.Perm (Fin n), u ∘ σ = v := by
  constructor
  · intro h
    change Sym.ofVector (List.Vector.ofFn u) =
      Sym.ofVector (List.Vector.ofFn v) at h
    have hm := congrArg Subtype.val h
    change (↑(List.Vector.toList (List.Vector.ofFn u)) :
      Multiset NilpotentDGBasis) =
      ↑(List.Vector.toList (List.Vector.ofFn v)) at hm
    have hp : List.Perm (List.ofFn u) (List.ofFn v) := by
      simpa only [List.Vector.toList_ofFn] using Multiset.coe_eq_coe.mp hm
    have hs : List.Perm (List.ofFn (u ∘ Tuple.sort u))
        (List.ofFn (v ∘ Tuple.sort v)) :=
      (Tuple.sort u).ofFn_comp_perm u |>.trans
        (hp.trans ((Tuple.sort v).ofFn_comp_perm v).symm)
    have heq : u ∘ Tuple.sort u = v ∘ Tuple.sort v :=
      List.ofFn_injective <| List.eq_of_perm_of_sorted hs
        (Tuple.monotone_sort u).ofFn_sorted
        (Tuple.monotone_sort v).ofFn_sorted
    refine ⟨(Tuple.sort v).symm.trans (Tuple.sort u), ?_⟩
    funext i
    have hi := congrFun heq ((Tuple.sort v).symm i)
    simpa [Function.comp_def] using hi
  · rintro ⟨σ, hs⟩
    rw [← hs]
    exact (fullWordOccupation_permutation u σ).symm

theorem fullWordOccupation_surjective (n : ℕ) :
    Function.Surjective
      (fullWordOccupation : FullResponseWord n →
        Sym NilpotentDGBasis n) := by
  intro a
  obtain ⟨v, hv⟩ := Quotient.exists_rep (Sym.symEquivSym' a)
  refine ⟨Equiv.vectorEquivFin NilpotentDGBasis n v, ?_⟩
  have h := congrArg Sym.symEquivSym'.symm hv
  simpa [fullWordOccupation, Equiv.vectorEquivFin,
    Sym.symEquivSym', Sym.ofVector] using h

/-- A chosen dense word representing a full seven-state occupation. -/
noncomputable def fullWordRepresentative {n : ℕ}
    (a : Sym NilpotentDGBasis n) : FullResponseWord n :=
  Classical.choose (fullWordOccupation_surjective n a)

@[simp] theorem fullWordOccupation_representative {n : ℕ}
    (a : Sym NilpotentDGBasis n) :
    fullWordOccupation (fullWordRepresentative a) = a :=
  Classical.choose_spec (fullWordOccupation_surjective n a)

/-- Full dense coordinate functions fixed by all factor permutations. -/
def FullCoordinateInvariants (n : ℕ) :
    Submodule ℂ (FullResponseWord n → ℂ) where
  carrier := {f | ∀ (σ : Equiv.Perm (Fin n)) w,
    f (w ∘ σ) = f w}
  zero_mem' := by simp
  add_mem' := by aesop
  smul_mem' := by aesop

/-- Orbit-constant dense coordinates as functions on full occupations. -/
noncomputable def fullCoordinateInvariantEquiv (n : ℕ) :
    FullCoordinateInvariants n ≃ₗ[ℂ]
      (Sym NilpotentDGBasis n → ℂ) where
  toFun f a := f.1 (fullWordRepresentative a)
  invFun g := ⟨fun w => g (fullWordOccupation w), by
    intro σ w
    change g (fullWordOccupation (w ∘ σ)) =
      g (fullWordOccupation w)
    rw [fullWordOccupation_permutation]⟩
  left_inv f := by
    apply Subtype.ext
    funext w
    obtain ⟨σ, hs⟩ := (fullWordOccupation_eq_iff
      (fullWordRepresentative (fullWordOccupation w)) w).mp
        (fullWordOccupation_representative _)
    exact (f.2 σ _).symm.trans (congrArg f.1 hs)
  right_inv g := by
    funext a
    simp
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Fixed full-response tensors as orbit-constant dense coordinates. -/
noncomputable def fullInvariantCoordinateEquiv (n : ℕ) :
    FullResponseTensorInvariants n ≃ₗ[ℂ]
      FullCoordinateInvariants n where
  toFun x := ⟨fullWordCoordinateEquiv n x.1, by
    intro σ w
    have hp := congrFun (fullWordCoordinate_permutation σ x.1) w
    rw [x.2 σ] at hp
    exact hp.symm⟩
  invFun f := ⟨(fullWordCoordinateEquiv n).symm f.1, by
    intro σ
    apply (fullWordCoordinateEquiv n).injective
    funext w
    change fullWordCoordinateLinear n
      (fullResponsePermutation n σ
        ((fullWordCoordinateEquiv n).symm f.1)) w = _
    rw [congrFun (fullWordCoordinate_permutation σ
      ((fullWordCoordinateEquiv n).symm f.1)) w]
    exact ((congrFun ((fullWordCoordinateEquiv n).apply_symm_apply f.1)
      (w ∘ σ)).trans (f.2 σ w)).trans
      (congrFun ((fullWordCoordinateEquiv n).apply_symm_apply f.1) w).symm⟩
  left_inv x := by
    apply Subtype.ext
    exact (fullWordCoordinateEquiv n).symm_apply_apply x.1
  right_inv f := by
    apply Subtype.ext
    exact (fullWordCoordinateEquiv n).apply_symm_apply f.1
  map_add' x y := by
    apply Subtype.ext
    exact (fullWordCoordinateEquiv n).map_add x.1 y.1
  map_smul' c x := by
    apply Subtype.ext
    exact (fullWordCoordinateEquiv n).map_smul c x.1

/-- Seven-state unordered words are exactly seven occupation counts. -/
def fullSymOccupationEquiv (n : ℕ) :
    Sym NilpotentDGBasis n ≃ FullOccupation n :=
  Sym.equivNatSumOfFintype NilpotentDGBasis n

theorem fullSymBasis_card (n : ℕ) :
    Fintype.card (Sym NilpotentDGBasis n) =
      Nat.choose (n + 6) 6 := by
  rw [Sym.card_sym_eq_choose]
  rw [RNT.Algebra.BasisAlgebra.basis_cardinality]
  norm_num
  calc
    (6 + n).choose n = (n + 6).choose n := by rw [Nat.add_comm 6 n]
    _ = (n + 6).choose ((n + 6) - n) :=
      (Nat.choose_symm (by omega : n ≤ n + 6)).symm
    _ = (n + 6).choose 6 := by
      congr 1
      omega

/-- The actual full `A7` permutation-invariant tensor algebra has dimension
`choose (n + 6) 6`. -/
theorem fullResponseTensorInvariants_finrank (n : ℕ) :
    Module.finrank ℂ (FullResponseTensorInvariants n) =
      Nat.choose (n + 6) 6 := by
  rw [LinearEquiv.finrank_eq (fullInvariantCoordinateEquiv n)]
  rw [LinearEquiv.finrank_eq (fullCoordinateInvariantEquiv n)]
  rw [Module.finrank_fintype_fun_eq_card]
  exact fullSymBasis_card n

end RNT.V2
