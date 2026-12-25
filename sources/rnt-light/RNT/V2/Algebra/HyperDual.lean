import RNT.V2.Algebra.Model
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.LinearAlgebra.StdBasis

/-!
# The four-dimensional hyper-dual response subalgebra

`B4` is the span of `1`, `ε₁`, `ε₂`, and `ε₁ε₂` inside the certified
seven-dimensional response algebra.  It is a genuine subalgebra, not a second
unrelated coordinate model.
-/

noncomputable section

namespace RNT.V2

open RNT.Algebra
open RNT.Algebra.BasisAlgebra

/-- File-local ring structure used to construct the hyper-dual subalgebra. -/
local instance hyperDualResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- The hyper-dual subalgebra obtained by deleting every coordinate containing
`θ`. -/
def B4Subalgebra : Subalgebra ℂ ResponseAlgebra where
  carrier := {z | z .theta = 0 ∧ z .eps1theta = 0 ∧ z .eps2theta = 0}
  zero_mem' := by
    change BasisAlgebra.zero .theta = 0 ∧
      BasisAlgebra.zero .eps1theta = 0 ∧ BasisAlgebra.zero .eps2theta = 0
    simp [BasisAlgebra.zero]
  one_mem' := by
    change BasisAlgebra.one .theta = 0 ∧
      BasisAlgebra.one .eps1theta = 0 ∧ BasisAlgebra.one .eps2theta = 0
    simp [BasisAlgebra.one]
  add_mem' := by
    rintro x y ⟨hx0, hx1, hx2⟩ ⟨hy0, hy1, hy2⟩
    change BasisAlgebra.add x y .theta = 0 ∧
      BasisAlgebra.add x y .eps1theta = 0 ∧
        BasisAlgebra.add x y .eps2theta = 0
    simp [BasisAlgebra.add, hx0, hx1, hx2, hy0, hy1, hy2]
  mul_mem' := by
    rintro x y ⟨hx0, hx1, hx2⟩ ⟨hy0, hy1, hy2⟩
    change BasisAlgebra.mul x y .theta = 0 ∧
      BasisAlgebra.mul x y .eps1theta = 0 ∧
        BasisAlgebra.mul x y .eps2theta = 0
    simp [BasisAlgebra.mul, hx0, hx1, hx2, hy0, hy1, hy2]
  algebraMap_mem' := by
    intro c
    change (c * (if NilpotentDGBasis.theta = .one then 1 else 0) = 0) ∧
      (c * (if NilpotentDGBasis.eps1theta = .one then 1 else 0) = 0) ∧
      (c * (if NilpotentDGBasis.eps2theta = .one then 1 else 0) = 0)
    simp

/-- The selected four-dimensional response algebra. -/
abbrev B4 := B4Subalgebra

/-- Named ring witness for downstream developments.  It is deliberately not a
global instance, so importing this module cannot perturb legacy instance
resolution. -/
noncomputable def b4CommRing : CommRing B4 := inferInstance

/-- Local basis-state convention: `0=1`, `1=ε₁`, `2=ε₂`, `3=ε₁ε₂`. -/
abbrev CellState := Fin 4

/-- Embed the four cell states into the seven-coordinate basis. -/
def cellBasisIndex : CellState → NilpotentDGBasis
  | ⟨0, _⟩ => .one
  | ⟨1, _⟩ => .eps1
  | ⟨2, _⟩ => .eps2
  | ⟨3, _⟩ => .eps1eps2

/-- Exact coordinate equivalence for `B4`. -/
def b4CoordinateEquiv : B4 ≃ₗ[ℂ] (CellState → ℂ) where
  toFun z i := z.1 (cellBasisIndex i)
  invFun f := ⟨fun b => match b with
      | .one => f 0
      | .eps1 => f 1
      | .eps2 => f 2
      | .theta => 0
      | .eps1eps2 => f 3
      | .eps1theta => 0
      | .eps2theta => 0,
    by exact ⟨rfl, rfl, rfl⟩⟩
  left_inv z := by
    apply Subtype.ext
    funext b
    rcases z.property with ⟨ht, h1t, h2t⟩
    cases b <;> simp [cellBasisIndex, ht, h1t, h2t]
  right_inv f := by
    funext i
    fin_cases i <;> rfl
  map_add' x y := by
    funext i
    change BasisAlgebra.add x.1 y.1 (cellBasisIndex i) = _
    simp [BasisAlgebra.add]
  map_smul' c x := by
    funext i
    change BasisAlgebra.smul c x.1 (cellBasisIndex i) = _
    simp [BasisAlgebra.smul]

/-- The coordinate basis of `B4`. -/
noncomputable def b4Basis : Basis CellState ℂ B4 :=
  Basis.ofEquivFun b4CoordinateEquiv

/-- Named finiteness witness for the hyper-dual subalgebra. -/
theorem b4Finite : Module.Finite ℂ B4 := Module.Finite.of_basis b4Basis

/-- `B4` has complex dimension four. -/
theorem b4Finrank : Module.finrank ℂ B4 = 4 := by
  rw [Module.finrank_eq_card_basis b4Basis]
  simp

/-- The basis element represented by one local cell state. -/
noncomputable def cellBasisElement (s : CellState) : B4 :=
  ⟨basis (cellBasisIndex s), by
    fin_cases s <;> exact ⟨rfl, rfl, rfl⟩⟩

@[simp] theorem b4Coordinate_cellBasisElement (s : CellState) :
    b4CoordinateEquiv (cellBasisElement s) = Pi.single s 1 := by
  funext i
  fin_cases s <;> fin_cases i <;>
    simp [cellBasisElement, b4CoordinateEquiv, cellBasisIndex,
      Pi.single_apply, basis]

@[simp] theorem cellBasisElement_val (s : CellState) :
    (cellBasisElement s).1 = basis (cellBasisIndex s) := by
  rfl

/-- Partial multiplication table on the four local basis states. -/
def cellStateMul (i j : CellState) : Option CellState :=
  match i, j with
  | ⟨0, _⟩, k => some k
  | k, ⟨0, _⟩ => some k
  | ⟨1, _⟩, ⟨2, _⟩ => some 3
  | ⟨2, _⟩, ⟨1, _⟩ => some 3
  | _, _ => none

set_option maxHeartbeats 2000000 in
-- Exhaustive normalization checks all 16 products in all seven ambient coordinates.
/-- The state table exactly represents multiplication in `B4`. -/
theorem cellBasisElement_mul (i j : CellState) :
    cellBasisElement i * cellBasisElement j =
      match cellStateMul i j with
      | some k => cellBasisElement k
      | none => 0 := by
  apply Subtype.ext
  funext q
  change BasisAlgebra.mul (cellBasisElement i).1 (cellBasisElement j).1 q =
    (match cellStateMul i j with
      | some k => cellBasisElement k
      | none => 0 : B4).1 q
  fin_cases i <;> fin_cases j <;> fin_cases q <;>
    simp [cellBasisElement, cellStateMul, B4Subalgebra,
      BasisAlgebra.mul, BasisAlgebra.zero, BasisAlgebra.one,
      cellBasisIndex, basis] <;> rfl

end RNT.V2
