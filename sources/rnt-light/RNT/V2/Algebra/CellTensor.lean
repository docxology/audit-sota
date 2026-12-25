import RNT.V2.Algebra.HyperDual
import Mathlib.LinearAlgebra.TensorPower.Basic
import Mathlib.RingTheory.PiTensorProduct
import Mathlib.LinearAlgebra.Multilinear.Pi

/-!
# Cell tensor powers and the permutation action

This module constructs the genuine tensor carrier `B4^{⊗ n}`, reindexes its
factors by permutations, defines the fixed-point subalgebra, and gives exact
coordinates indexed by four-state words.
-/

noncomputable section

open scoped TensorProduct BigOperators

namespace RNT.V2

/-- File-local ring structure used for the cell tensor construction. -/
local instance cellTensorResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- The actual Mathlib tensor power of the four-dimensional cell algebra. -/
abbrev CellResponseTensorPower (n : ℕ) := TensorPower ℂ n B4

/-- Named ring witness for a cell tensor power.  It remains opt-in rather than
a global instance. -/
noncomputable def cellTensorCommRing (n : ℕ) :
    CommRing (CellResponseTensorPower n) := inferInstance

local instance b4Free : Module.Free ℂ B4 :=
  Module.Free.of_equiv b4CoordinateEquiv.symm

/-- Named freeness witness for every cell tensor power. -/
theorem cellTensorPowerFree : ∀ n, Module.Free ℂ (CellResponseTensorPower n)
  | 0 => Module.Free.of_equiv
      (PiTensorProduct.isEmptyEquiv (Fin 0) (R := ℂ) (s := fun _ => B4)).symm
  | n + 1 => by
      letI : Module.Free ℂ (CellResponseTensorPower n) := cellTensorPowerFree n
      letI : Module.Free ℂ (CellResponseTensorPower 1) := Module.Free.of_equiv
        (PiTensorProduct.subsingletonEquiv
          (R := ℂ) (M := B4) (0 : Fin 1)).symm
      exact Module.Free.of_equiv
        (TensorPower.mulEquiv (R := ℂ) (M := B4) (n := n) (m := 1))

local instance cellTensorFree (n : ℕ) :
    Module.Free ℂ (CellResponseTensorPower n) := cellTensorPowerFree n

/-- The dense cell tensor carrier has dimension `4^n`. -/
theorem cellResponseTensorPower_finrank (n : ℕ) :
    Module.finrank ℂ (CellResponseTensorPower n) = 4 ^ n := by
  induction n with
  | zero =>
      rw [LinearEquiv.finrank_eq
        (PiTensorProduct.isEmptyEquiv (Fin 0) (R := ℂ) (s := fun _ => B4))]
      simp
  | succ n ih =>
      rw [← LinearEquiv.finrank_eq
        (TensorPower.mulEquiv (R := ℂ) (M := B4) (n := n) (m := 1))]
      rw [Module.finrank_tensorProduct, ih]
      rw [LinearEquiv.finrank_eq
        (PiTensorProduct.subsingletonEquiv (R := ℂ) (M := B4) (0 : Fin 1))]
      rw [b4Finrank]
      simp [pow_succ]

/-- Named finiteness witness for the cell tensor power. -/
theorem cellTensorPowerFinite (n : ℕ) :
    Module.Finite ℂ (CellResponseTensorPower n) :=
  Module.finite_of_finrank_pos (by
    rw [cellResponseTensorPower_finrank]
    positivity)

/-- Reindex tensor factors by a permutation. -/
def cellPermutationLinearEquiv (n : ℕ) (σ : Equiv.Perm (Fin n)) :
    CellResponseTensorPower n ≃ₗ[ℂ] CellResponseTensorPower n :=
  PiTensorProduct.reindex ℂ (fun _ : Fin n => B4) σ

theorem cellPermutation_map_one (n : ℕ) (σ : Equiv.Perm (Fin n)) :
    cellPermutationLinearEquiv n σ 1 = 1 := by
  simp [cellPermutationLinearEquiv, PiTensorProduct.one_def, Pi.one_def]

theorem cellPermutation_map_mul (n : ℕ) (σ : Equiv.Perm (Fin n))
    (x y : CellResponseTensorPower n) :
    cellPermutationLinearEquiv n σ (x * y) =
      cellPermutationLinearEquiv n σ x * cellPermutationLinearEquiv n σ y := by
  induction x using PiTensorProduct.induction_on with
  | smul_tprod r x =>
      induction y using PiTensorProduct.induction_on with
      | smul_tprod q y =>
          simp [cellPermutationLinearEquiv, Pi.mul_def,
            PiTensorProduct.smul_tprod_mul_smul_tprod]
      | add y z hy hz => simp [mul_add, hy, hz]
  | add x z hx hz => simp [add_mul, hx, hz]

/-- Factor permutations act by algebra equivalences. -/
def cellPermutation (n : ℕ) (σ : Equiv.Perm (Fin n)) :
    CellResponseTensorPower n ≃ₐ[ℂ] CellResponseTensorPower n :=
  AlgEquiv.ofLinearEquiv (cellPermutationLinearEquiv n σ)
    (cellPermutation_map_one n σ) (cellPermutation_map_mul n σ)

@[simp] theorem cellPermutation_refl (n : ℕ) :
    cellPermutation n (Equiv.refl (Fin n)) = AlgEquiv.refl := by
  apply AlgEquiv.ext
  intro x
  change (PiTensorProduct.reindex ℂ (fun _ : Fin n => B4) (Equiv.refl (Fin n))) x = x
  rw [PiTensorProduct.reindex_refl]
  rfl

theorem cellPermutation_trans (n : ℕ) (σ τ : Equiv.Perm (Fin n)) :
    cellPermutation n (σ.trans τ) =
      (cellPermutation n σ).trans (cellPermutation n τ) := by
  apply AlgEquiv.ext
  intro x
  change (PiTensorProduct.reindex ℂ (fun _ : Fin n => B4) (σ.trans τ)) x =
    ((PiTensorProduct.reindex ℂ (fun _ : Fin n => B4) σ).trans
      (PiTensorProduct.reindex ℂ (fun _ : Fin n => B4) τ)) x
  rw [PiTensorProduct.reindex_trans]

/-- Multiplication in the permutation group composes the corresponding tensor
algebra equivalences in the same order. -/
theorem cellPermutation_mul (n : ℕ) (σ τ : Equiv.Perm (Fin n)) :
    cellPermutation n (σ * τ) =
      cellPermutation n σ * cellPermutation n τ := by
  rw [Equiv.Perm.mul_def, cellPermutation_trans]
  rfl

/-- The genuine permutation-group action on the cell tensor algebra. -/
def cellPermutationMonoidHom (n : ℕ) :
    Equiv.Perm (Fin n) →*
      (CellResponseTensorPower n ≃ₐ[ℂ] CellResponseTensorPower n) where
  toFun := cellPermutation n
  map_one' := cellPermutation_refl n
  map_mul' := cellPermutation_mul n

/-- The actual fixed-point subalgebra under all factor permutations. -/
def CellTensorInvariants (n : ℕ) :
    Subalgebra ℂ (CellResponseTensorPower n) where
  carrier := {x | ∀ σ : Equiv.Perm (Fin n), cellPermutation n σ x = x}
  zero_mem' := by simp
  one_mem' := by simp [cellPermutation_map_one]
  add_mem' := by aesop
  mul_mem' := by aesop
  algebraMap_mem' := by simp

/-- A dense word chooses one of four local basis states at every factor. -/
abbrev CellWord (n : ℕ) := Fin n → CellState

/-- Pointwise multiplication of dense four-state coordinate families. -/
def cellWordCoordinateFamily (n : ℕ) :
    MultilinearMap ℂ (fun _ : Fin n ↦ CellState → ℂ) (CellWord n → ℂ) :=
  MultilinearMap.piFamily fun _ ↦
    MultilinearMap.mkPiAlgebra ℂ (Fin n) ℂ

/-- Multilinear dense-word coordinates induced from the `B4` basis. -/
def cellWordCoordinateMultilinear (n : ℕ) :
    MultilinearMap ℂ (fun _ : Fin n ↦ B4) (CellWord n → ℂ) :=
  (cellWordCoordinateFamily n).compLinearMap fun _ ↦ b4CoordinateEquiv.toLinearMap

/-- Send a tensor to all of its dense word coefficients. -/
def cellWordCoordinateLinear (n : ℕ) :
    CellResponseTensorPower n →ₗ[ℂ] (CellWord n → ℂ) :=
  PiTensorProduct.lift (cellWordCoordinateMultilinear n)

@[simp] theorem cellWordCoordinateLinear_tprod (n : ℕ)
    (x : Fin n → B4) (w : CellWord n) :
    cellWordCoordinateLinear n (PiTensorProduct.tprod ℂ x) w =
      ∏ i, b4CoordinateEquiv (x i) (w i) := by
  simp [cellWordCoordinateLinear, cellWordCoordinateMultilinear,
    cellWordCoordinateFamily, MultilinearMap.mkPiAlgebra_apply]

/-- The pure tensor represented by one dense word. -/
noncomputable def cellWordBasisElement {n : ℕ} (w : CellWord n) :
    CellResponseTensorPower n :=
  PiTensorProduct.tprod ℂ fun i ↦ cellBasisElement (w i)

/-- A factor permutation sends a pure word to the inversely reindexed word. -/
@[simp] theorem cellPermutation_wordBasisElement {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (w : CellWord n) :
    cellPermutation n σ (cellWordBasisElement w) =
      cellWordBasisElement (w ∘ σ.symm) := by
  unfold cellPermutation cellPermutationLinearEquiv cellWordBasisElement
  simp only [AlgEquiv.ofLinearEquiv_apply, PiTensorProduct.reindex_tprod]
  rfl

/-- Pointwise-successful local products multiply pure word tensors. -/
theorem cellWordBasisElement_mul_of_stateMul {n : ℕ}
    (u v w : CellWord n)
    (h : ∀ i, cellStateMul (u i) (v i) = some (w i)) :
    cellWordBasisElement u * cellWordBasisElement v = cellWordBasisElement w := by
  unfold cellWordBasisElement
  rw [PiTensorProduct.tprod_mul_tprod]
  congr 1
  funext i
  change cellBasisElement (u i) * cellBasisElement (v i) = cellBasisElement (w i)
  rw [cellBasisElement_mul, h i]

@[simp] theorem cellWordCoordinate_wordBasisElement {n : ℕ} (w : CellWord n) :
    cellWordCoordinateLinear n (cellWordBasisElement w) = Pi.single w 1 := by
  unfold cellWordBasisElement cellWordCoordinateLinear cellWordCoordinateMultilinear
  rw [PiTensorProduct.lift.tprod]
  change cellWordCoordinateFamily n
      (fun i ↦ b4CoordinateEquiv (cellBasisElement (w i))) = Pi.single w 1
  simp only [b4Coordinate_cellBasisElement]
  unfold cellWordCoordinateFamily
  rw [MultilinearMap.piFamily_single]
  simp

theorem cellWordCoordinateLinear_surjective (n : ℕ) :
    Function.Surjective (cellWordCoordinateLinear n) := by
  intro f
  refine ⟨∑ w, f w • cellWordBasisElement w, ?_⟩
  rw [map_sum]
  simp_rw [map_smul, cellWordCoordinate_wordBasisElement]
  simpa [Pi.basisFun_repr, Pi.basisFun_apply] using
    (Pi.basisFun ℂ (CellWord n)).sum_repr f

/-- Exact linear coordinates of the genuine tensor power. -/
noncomputable def cellWordCoordinateEquiv (n : ℕ) :
    CellResponseTensorPower n ≃ₗ[ℂ] (CellWord n → ℂ) := by
  letI : Module.Finite ℂ (CellResponseTensorPower n) := cellTensorPowerFinite n
  apply LinearEquiv.ofBijective (cellWordCoordinateLinear n)
  have hfin :
      Module.finrank ℂ (CellResponseTensorPower n) =
        Module.finrank ℂ (CellWord n → ℂ) := by
    rw [cellResponseTensorPower_finrank, Module.finrank_fintype_fun_eq_card]
    simp [CellWord, CellState]
  exact ⟨(LinearMap.injective_iff_surjective_of_finrank_eq_finrank hfin).2
      (cellWordCoordinateLinear_surjective n),
    cellWordCoordinateLinear_surjective n⟩

/-- Permuting factors precomposes word coordinates by the same permutation. -/
theorem cellWordCoordinate_permutation {n : ℕ}
    (σ : Equiv.Perm (Fin n)) (x : CellResponseTensorPower n) :
    cellWordCoordinateLinear n (cellPermutation n σ x) =
      fun w ↦ cellWordCoordinateLinear n x (w ∘ σ) := by
  induction x using PiTensorProduct.induction_on with
  | smul_tprod r x =>
      funext w
      simp only [map_smul, Pi.smul_apply, cellWordCoordinateLinear_tprod,
        cellPermutation, AlgEquiv.ofLinearEquiv_apply,
        cellPermutationLinearEquiv, PiTensorProduct.reindex_tprod,
        Function.comp_apply]
      congr 1
      simpa only [Equiv.apply_symm_apply] using
        (Equiv.prod_comp σ.symm fun i ↦ b4CoordinateEquiv (x i) (w (σ i)))
  | add x y hx hy =>
      funext w
      simp only [map_add, Pi.add_apply, hx, hy]

/-- Two-factor orbit sums expose the invariant, non-averaged normalization. -/
noncomputable def orbitCanaryX : CellResponseTensorPower 2 :=
  cellWordBasisElement ![1, 0] + cellWordBasisElement ![0, 1]

/-- Two-factor orbit sum with one `y`-active cell. -/
noncomputable def orbitCanaryY : CellResponseTensorPower 2 :=
  cellWordBasisElement ![2, 0] + cellWordBasisElement ![0, 2]

/-- Two-factor orbit sum with `xy` active in a single cell. -/
noncomputable def orbitCanarySameXY : CellResponseTensorPower 2 :=
  cellWordBasisElement ![3, 0] + cellWordBasisElement ![0, 3]

/-- Two-factor orbit sum with `x` and `y` active in distinct cells. -/
noncomputable def orbitCanarySplitXY : CellResponseTensorPower 2 :=
  cellWordBasisElement ![1, 2] + cellWordBasisElement ![2, 1]

/-- Orbit sums multiply with integral orbit multiplicities; replacing them by
orbit averages would introduce false factors of `1/2`. -/
theorem orbitSum_not_average_canary :
    orbitCanaryX * orbitCanaryY = orbitCanarySameXY + orbitCanarySplitXY := by
  simp only [orbitCanaryX, orbitCanaryY, orbitCanarySameXY,
    orbitCanarySplitXY, add_mul, mul_add]
  rw [cellWordBasisElement_mul_of_stateMul ![1, 0] ![2, 0] ![3, 0]
      (by intro i; fin_cases i <;> rfl),
    cellWordBasisElement_mul_of_stateMul ![1, 0] ![0, 2] ![1, 2]
      (by intro i; fin_cases i <;> rfl),
    cellWordBasisElement_mul_of_stateMul ![0, 1] ![2, 0] ![2, 1]
      (by intro i; fin_cases i <;> rfl),
    cellWordBasisElement_mul_of_stateMul ![0, 1] ![0, 2] ![0, 3]
      (by intro i; fin_cases i <;> rfl)]
  ac_rfl

end RNT.V2
