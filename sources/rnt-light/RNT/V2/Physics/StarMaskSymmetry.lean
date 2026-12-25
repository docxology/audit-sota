import RNT.V2.Physics.StarRadialOrbits

/-!
# Tensor action of the local response swaps

The word-level local `x/y` flips lift through exact dense coordinates to
linear equivalences of `B4^{⊗ n}`.  This file proves that the Schur-reduced
center perturbation `Z = ∑ᵢ(xᵢ+yᵢ+xᵢyᵢ)` and every radial response tensor are
fixed by those maps.

This is deliberately not a theorem that the full star matrix is invariant:
the physical edge and leaf perturbation matrices are different.  The extra
flip symmetry is acquired by the center Schur complement.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- Local ring witness for the mask-symmetry proofs. -/
local instance maskSymmetryResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Local tensor-product ring witness for the mask-symmetry proofs. -/
local instance maskSymmetryTensorCommRing (n : ℕ) :
    CommRing (CellResponseTensorPower n) :=
  cellTensorCommRing n

/-- Exact covariance of the local multiplication table under `x ↔ y`. -/
theorem cellStateMul_cellXYSwap (i j : CellState) :
    Option.map cellXYSwap (cellStateMul i j) =
      cellStateMul (cellXYSwap i) (cellXYSwap j) := by
  fin_cases i <;> fin_cases j <;> rfl

/-- Dense-coordinate transport of a local-flip mask. -/
def wordFlipLinearEquiv {n : ℕ} (mask : Fin n → Bool) :
    (CellWord n → ℂ) ≃ₗ[ℂ] (CellWord n → ℂ) where
  toFun f := fun w => f (flipWord mask w)
  invFun f := fun w => f (flipWord mask w)
  left_inv f := by
    funext w
    change f (flipWord mask (flipWord mask w)) = f w
    rw [flipWord_selfInverse]
  right_inv f := by
    funext w
    change f (flipWord mask (flipWord mask w)) = f w
    rw [flipWord_selfInverse]
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Tensor-level transport of local flips through exact dense coordinates. -/
noncomputable def tensorFlip (n : ℕ) (mask : Fin n → Bool) :
    CellResponseTensorPower n ≃ₗ[ℂ] CellResponseTensorPower n :=
  ((cellWordCoordinateEquiv n).trans (wordFlipLinearEquiv mask)).trans
    (cellWordCoordinateEquiv n).symm

@[simp] theorem cellWordCoordinate_tensorFlip {n : ℕ}
    (mask : Fin n → Bool) (x : CellResponseTensorPower n) (w : CellWord n) :
    (cellWordCoordinateEquiv n) (tensorFlip n mask x) w =
      (cellWordCoordinateEquiv n) x (flipWord mask w) := by
  unfold tensorFlip
  simp [wordFlipLinearEquiv]

theorem flipWord_localResponseWord {n : ℕ} (mask : Fin n → Bool)
    (i : Fin n) (s : CellState) :
    flipWord mask (localResponseWord i s) =
      localResponseWord i (if mask i then cellXYSwap s else s) := by
  funext j
  by_cases hji : j = i
  · subst j
    by_cases h : mask i <;> simp [flipWord, localResponseWord, h]
  · by_cases h : mask j <;>
      simp [flipWord, localResponseWord, hji, h]

@[simp] theorem tensorFlip_wordBasisElement {n : ℕ}
    (mask : Fin n → Bool) (w : CellWord n) :
    tensorFlip n mask (cellWordBasisElement w) =
      cellWordBasisElement (flipWord mask w) := by
  apply (cellWordCoordinateEquiv n).injective
  have hw :
      (cellWordCoordinateEquiv n) (cellWordBasisElement w) =
        fun t => if t = w then (1 : ℂ) else 0 := by
    funext t
    change cellWordCoordinateLinear n (cellWordBasisElement w) t =
      (if t = w then (1 : ℂ) else 0)
    simp [Pi.single_apply]
  have hw' :
      (cellWordCoordinateEquiv n) (cellWordBasisElement (flipWord mask w)) =
        fun t => if t = flipWord mask w then (1 : ℂ) else 0 := by
    funext t
    change cellWordCoordinateLinear n (cellWordBasisElement (flipWord mask w)) t =
      (if t = flipWord mask w then (1 : ℂ) else 0)
    simp [Pi.single_apply]
  funext v
  calc
    (cellWordCoordinateEquiv n) (tensorFlip n mask (cellWordBasisElement w)) v
        = (cellWordCoordinateEquiv n) (cellWordBasisElement w)
            (flipWord mask v) := by
              rw [cellWordCoordinate_tensorFlip]
    _ = (if flipWord mask v = w then (1 : ℂ) else 0) := by rw [hw]
    _ = (if v = flipWord mask w then (1 : ℂ) else 0) := by
      by_cases h : v = flipWord mask w
      · subst v
        simp
      · have h' : flipWord mask v ≠ w := by
          intro hv
          apply h
          calc
            v = flipWord mask (flipWord mask v) :=
              (flipWord_selfInverse mask v).symm
            _ = flipWord mask w := by rw [hv]
        simp [h, h']
    _ = (cellWordCoordinateEquiv n)
        (cellWordBasisElement (flipWord mask w)) v := by rw [hw']

@[simp] theorem tensorFlip_one (n : ℕ) (mask : Fin n → Bool) :
    tensorFlip n mask 1 = 1 := by
  rw [← zeroWordBasis_eq_one n, tensorFlip_wordBasisElement]
  congr 1
  funext i
  simp [flipWord]

@[simp] theorem tensorFlip_localX {n : ℕ} (mask : Fin n → Bool)
    (i : Fin n) :
    tensorFlip n mask (localX i) = if mask i then localY i else localX i := by
  by_cases h : mask i
  · simp [localX, localY, tensorFlip_wordBasisElement,
      flipWord_localResponseWord, h]
  · simp [localX, localY, tensorFlip_wordBasisElement,
      flipWord_localResponseWord, h]

@[simp] theorem tensorFlip_localY {n : ℕ} (mask : Fin n → Bool)
    (i : Fin n) :
    tensorFlip n mask (localY i) = if mask i then localX i else localY i := by
  by_cases h : mask i
  · simp [localX, localY, tensorFlip_wordBasisElement,
      flipWord_localResponseWord, h]
  · simp [localX, localY, tensorFlip_wordBasisElement,
      flipWord_localResponseWord, h]

@[simp] theorem tensorFlip_localXY {n : ℕ} (mask : Fin n → Bool)
    (i : Fin n) :
    tensorFlip n mask (localXY i) = localXY i := by
  by_cases h : mask i
  · simp [localXY, tensorFlip_wordBasisElement,
      flipWord_localResponseWord, h]
  · simp [localXY, tensorFlip_wordBasisElement,
      flipWord_localResponseWord, h]

@[simp] theorem tensorFlip_localDelta {n : ℕ} (mask : Fin n → Bool)
    (i : Fin n) :
    tensorFlip n mask (localDelta i) = localDelta i := by
  rw [localDelta, map_add, map_add, tensorFlip_localX,
    tensorFlip_localY, tensorFlip_localXY]
  by_cases h : mask i <;>
    simp [localDelta, h, add_comm, add_left_comm, add_assoc]

/-- The Schur-reduced center perturbation is fixed by every local-flip mask. -/
@[simp] theorem tensorFlip_denseResponseSum (n : ℕ)
    (mask : Fin n → Bool) :
    tensorFlip n mask (denseResponseSum n) = denseResponseSum n := by
  change ((tensorFlip n mask : CellResponseTensorPower n →ₗ[ℂ]
    CellResponseTensorPower n) (denseResponseSum n)) = denseResponseSum n
  unfold denseResponseSum
  rw [map_sum]
  simp

@[simp] theorem tensorFlip_starZInvariant {n : ℕ}
    (mask : Fin n → Bool) :
    tensorFlip n mask (starZInvariant n : CellResponseTensorPower n) =
      (starZInvariant n : CellResponseTensorPower n) := by
  simp [starZInvariant]

/-- Every tensor whose coefficients factor through `(active, mixed)` is fixed
by the local-flip action. -/
@[simp] theorem tensorFlip_radialTensor (n : ℕ)
    (mask : Fin n → Bool) (F : ℕ → ℕ → ℂ) :
    tensorFlip n mask (radialTensor n F) = radialTensor n F := by
  apply (cellWordCoordinateEquiv n).injective
  have hF :
      (cellWordCoordinateEquiv n) (radialTensor n F) =
        fun w => F (wordActive w) (wordMixed w) := by
    funext w
    change cellWordCoordinateLinear n (radialTensor n F) w =
      F (wordActive w) (wordMixed w)
    exact radialTensor_coordinate n F w
  funext w
  calc
    (cellWordCoordinateEquiv n) (tensorFlip n mask (radialTensor n F)) w
        = (cellWordCoordinateEquiv n) (radialTensor n F)
            (flipWord mask w) := by rw [cellWordCoordinate_tensorFlip]
    _ = F (wordActive (flipWord mask w)) (wordMixed (flipWord mask w)) := by
      rw [hF]
    _ = F (wordActive w) (wordMixed w) := by
      rw [wordActive_flipWord, wordMixed_flipWord]
    _ = (cellWordCoordinateEquiv n) (radialTensor n F) w := by rw [hF]

/-- A local permutation of the four cell states fixing `1` and `xy` is either
the identity or the `x/y` swap. -/
theorem statePerm_fix_zero_three_eq_refl_or_swap
    (σ : Equiv.Perm CellState) (h0 : σ 0 = 0) (h3 : σ 3 = 3) :
    σ = Equiv.refl CellState ∨ σ = cellXYSwap := by
  have h10 : (σ 1 : ℕ) ≠ 0 := by
    intro h
    have hσ : σ 1 = 0 := Fin.ext h
    have : (1 : CellState) = 0 := σ.injective (hσ.trans h0.symm)
    simp at this
  have h13 : (σ 1 : ℕ) ≠ 3 := by
    intro h
    have hσ : σ 1 = 3 := Fin.ext h
    have : (1 : CellState) = 3 := σ.injective (hσ.trans h3.symm)
    simp at this
  have h1cases : (σ 1 : ℕ) = 1 ∨ (σ 1 : ℕ) = 2 := by omega
  rcases h1cases with h1 | h12
  · left
    have h1' : σ 1 = 1 := Fin.ext h1
    have h20 : (σ 2 : ℕ) ≠ 0 := by
      intro h
      have hσ : σ 2 = 0 := Fin.ext h
      have : (2 : CellState) = 0 := σ.injective (hσ.trans h0.symm)
      simp at this
    have h21 : (σ 2 : ℕ) ≠ 1 := by
      intro h
      have hσ : σ 2 = 1 := Fin.ext h
      have : (2 : CellState) = 1 := σ.injective (hσ.trans h1'.symm)
      simp at this
    have h23 : (σ 2 : ℕ) ≠ 3 := by
      intro h
      have hσ : σ 2 = 3 := Fin.ext h
      have : (2 : CellState) = 3 := σ.injective (hσ.trans h3.symm)
      simp at this
    have h2' : σ 2 = 2 := by
      have h2 : (σ 2 : ℕ) = 2 := by omega
      exact Fin.ext h2
    apply Equiv.ext
    intro s
    fin_cases s
    · exact h0
    · exact h1'
    · exact h2'
    · exact h3
  · right
    have h12' : σ 1 = 2 := Fin.ext h12
    have h20 : (σ 2 : ℕ) ≠ 0 := by
      intro h
      have hσ : σ 2 = 0 := Fin.ext h
      have : (2 : CellState) = 0 := σ.injective (hσ.trans h0.symm)
      simp at this
    have h22 : (σ 2 : ℕ) ≠ 2 := by
      intro h
      have hσ : σ 2 = 2 := Fin.ext h
      have : (2 : CellState) = 1 := σ.injective (hσ.trans h12'.symm)
      simp at this
    have h23 : (σ 2 : ℕ) ≠ 3 := by
      intro h
      have hσ : σ 2 = 3 := Fin.ext h
      have : (2 : CellState) = 3 := σ.injective (hσ.trans h3.symm)
      simp at this
    have h21' : σ 2 = 1 := by
      have h2 : (σ 2 : ℕ) = 1 := by omega
      exact Fin.ext h2
    apply Equiv.ext
    intro s
    fin_cases s
    · simpa using h0
    · simpa using h12'
    · simpa using h21'
    · simpa using h3

/-- Boolean masks exhaust all independent local state permutations fixing the
unit and mixed cell states. -/
theorem localPermFamily_eq_mask {n : ℕ}
    (τ : Fin n → Equiv.Perm CellState)
    (h0 : ∀ i, τ i 0 = 0)
    (h3 : ∀ i, τ i 3 = 3) :
    ∃ mask : Fin n → Bool,
      ∀ i, τ i = if mask i then cellXYSwap else Equiv.refl CellState := by
  refine ⟨fun i => decide (τ i = cellXYSwap), ?_⟩
  intro i
  by_cases h : τ i = cellXYSwap
  · simp [h]
  · rcases statePerm_fix_zero_three_eq_refl_or_swap
      (τ i) (h0 i) (h3 i) with hrefl | hswap
    · simp [h, hrefl]
    · exact False.elim (h hswap)

end RNT.V2.StarResponse
