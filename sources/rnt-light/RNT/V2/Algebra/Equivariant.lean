import RNT.V2.Algebra.Occupation
import Mathlib.RepresentationTheory.Basic

/-!
# Exact permutation-equivariant reduction

This module separates the representation-theoretic contract from the physical
operator that will instantiate it.  An equivariant linear map restricts to
fixed vectors, and arbitrary exact coordinate equivalences transport that
restriction to a reduced operator with a proved commuting square.
-/

noncomputable section

namespace RNT.V2

/-- Fixed vectors of a permutation representation. -/
def PermutationInvariants
    {k : Type*} [CommSemiring k] {n : ℕ}
    {V : Type*} [AddCommMonoid V] [Module k V]
    (ρ : Representation k (Equiv.Perm (Fin n)) V) : Submodule k V where
  carrier := {v | ∀ σ, ρ σ v = v}
  zero_mem' σ := by simp
  add_mem' hv hw σ := by simp [hv σ, hw σ]
  smul_mem' c v hv σ := by simp [hv σ]

/-- A linear map intertwines two representations of the same permutation
group.  Source and target modules need not coincide. -/
def PermutationEquivariant
    {k : Type*} [CommSemiring k] {n : ℕ}
    {V W : Type*} [AddCommMonoid V] [Module k V]
    [AddCommMonoid W] [Module k W]
    (ρV : Representation k (Equiv.Perm (Fin n)) V)
    (ρW : Representation k (Equiv.Perm (Fin n)) W)
    (T : V →ₗ[k] W) : Prop :=
  ∀ (σ : Equiv.Perm (Fin n)) (v : V),
    T (ρV σ v) = ρW σ (T v)

/-- An equivariant map sends fixed vectors to fixed vectors. -/
def invariantRestriction
    {k : Type*} [CommSemiring k] {n : ℕ}
    {V W : Type*} [AddCommMonoid V] [Module k V]
    [AddCommMonoid W] [Module k W]
    (ρV : Representation k (Equiv.Perm (Fin n)) V)
    (ρW : Representation k (Equiv.Perm (Fin n)) W)
    (T : V →ₗ[k] W) (hT : PermutationEquivariant ρV ρW T) :
    PermutationInvariants ρV →ₗ[k] PermutationInvariants ρW where
  toFun v := ⟨T v.1, by
    intro σ
    calc
      ρW σ (T v.1) = T (ρV σ v.1) := (hT σ v.1).symm
      _ = T v.1 := congrArg T (v.2 σ)⟩
  map_add' v w := by
    apply Subtype.ext
    exact T.map_add v.1 w.1
  map_smul' c v := by
    apply Subtype.ext
    exact T.map_smul c v.1

@[simp] theorem invariantRestriction_val
    {k : Type*} [CommSemiring k] {n : ℕ}
    {V W : Type*} [AddCommMonoid V] [Module k V]
    [AddCommMonoid W] [Module k W]
    (ρV : Representation k (Equiv.Perm (Fin n)) V)
    (ρW : Representation k (Equiv.Perm (Fin n)) W)
    (T : V →ₗ[k] W) (hT : PermutationEquivariant ρV ρW T)
    (v : PermutationInvariants ρV) :
    (invariantRestriction ρV ρW T hT v).1 = T v.1 :=
  rfl

/-- Conjugate the invariant restriction through exact source and target
coordinate equivalences. -/
def reducedOperator
    {k : Type*} [CommSemiring k] {n : ℕ}
    {V W EV EW : Type*}
    [AddCommMonoid V] [Module k V]
    [AddCommMonoid W] [Module k W]
    [AddCommMonoid EV] [Module k EV]
    [AddCommMonoid EW] [Module k EW]
    (ρV : Representation k (Equiv.Perm (Fin n)) V)
    (ρW : Representation k (Equiv.Perm (Fin n)) W)
    (encodeV : PermutationInvariants ρV ≃ₗ[k] EV)
    (encodeW : PermutationInvariants ρW ≃ₗ[k] EW)
    (T : V →ₗ[k] W) (hT : PermutationEquivariant ρV ρW T) :
    EV →ₗ[k] EW :=
  encodeW.toLinearMap.comp
    ((invariantRestriction ρV ρW T hT).comp
      encodeV.symm.toLinearMap)

/-- Exact commuting square between the dense invariant action and its reduced
coordinate action. -/
theorem encode_invariantRestriction
    {k : Type*} [CommSemiring k] {n : ℕ}
    {V W EV EW : Type*}
    [AddCommMonoid V] [Module k V]
    [AddCommMonoid W] [Module k W]
    [AddCommMonoid EV] [Module k EV]
    [AddCommMonoid EW] [Module k EW]
    (ρV : Representation k (Equiv.Perm (Fin n)) V)
    (ρW : Representation k (Equiv.Perm (Fin n)) W)
    (encodeV : PermutationInvariants ρV ≃ₗ[k] EV)
    (encodeW : PermutationInvariants ρW ≃ₗ[k] EW)
    (T : V →ₗ[k] W) (hT : PermutationEquivariant ρV ρW T)
    (v : PermutationInvariants ρV) :
    encodeW (invariantRestriction ρV ρW T hT v) =
      reducedOperator ρV ρW encodeV encodeW T hT (encodeV v) := by
  simp [reducedOperator]

/-- File-local ring structure used to specialize the generic contract. -/
local instance equivariantResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Mathlib-native representation underlying the certified tensor action. -/
def cellPermutationRepresentation (n : ℕ) :
    Representation ℂ (Equiv.Perm (Fin n)) (CellResponseTensorPower n) :=
  (AlgEquiv.toLinearMapHom ℂ (CellResponseTensorPower n)).comp
    (cellPermutationMonoidHom n)

@[simp] theorem cellPermutationRepresentation_apply
    {n : ℕ} (σ : Equiv.Perm (Fin n))
    (x : CellResponseTensorPower n) :
    cellPermutationRepresentation n σ x = cellPermutation n σ x :=
  rfl

/-- Mathlib representation invariants and the certified fixed subalgebra have
the same underlying vectors. -/
def cellRepresentationInvariantsEquiv (n : ℕ) :
    PermutationInvariants (cellPermutationRepresentation n) ≃ₗ[ℂ]
      CellTensorInvariants n where
  toFun x := ⟨x.1, by
    intro σ
    simpa using x.2 σ⟩
  invFun x := ⟨x.1, by
    intro σ
    simpa using x.2 σ⟩
  left_inv x := by ext; rfl
  right_inv x := by ext; rfl
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Exact occupation encoding of the Mathlib-native invariant submodule. -/
def cellOccupationEncode (n : ℕ) :
    PermutationInvariants (cellPermutationRepresentation n) ≃ₗ[ℂ]
      (Occupation n → ℂ) :=
  (cellRepresentationInvariantsEquiv n).trans
    (occupationCoordinateEquiv n)

/-- Specialization of the generic contract to the certified cell action. -/
abbrev CellPermutationEquivariant {n : ℕ}
    (T : CellResponseTensorPower n →ₗ[ℂ]
      CellResponseTensorPower n) : Prop :=
  PermutationEquivariant (cellPermutationRepresentation n)
    (cellPermutationRepresentation n) T

/-- The exact occupation operator induced by a cell-permutation-equivariant
endomorphism. -/
def cellOccupationReducedOperator {n : ℕ}
    (T : CellResponseTensorPower n →ₗ[ℂ]
      CellResponseTensorPower n)
    (hT : CellPermutationEquivariant T) :
    (Occupation n → ℂ) →ₗ[ℂ] (Occupation n → ℂ) :=
  reducedOperator (cellPermutationRepresentation n)
    (cellPermutationRepresentation n)
    (cellOccupationEncode n) (cellOccupationEncode n) T hT

/-- Certified dense-to-occupation commuting theorem. -/
theorem cellOccupation_intertwining {n : ℕ}
    (T : CellResponseTensorPower n →ₗ[ℂ]
      CellResponseTensorPower n)
    (hT : CellPermutationEquivariant T)
    (v : PermutationInvariants (cellPermutationRepresentation n)) :
    cellOccupationEncode n
        (invariantRestriction (cellPermutationRepresentation n)
          (cellPermutationRepresentation n) T hT v) =
      cellOccupationReducedOperator T hT (cellOccupationEncode n v) :=
  encode_invariantRestriction _ _ _ _ T hT v

/-- At tensor degree zero every vector is fixed; the reduction contract has no
hidden positive-degree premise. -/
theorem cellPermutation_zero_fixed
    (x : CellResponseTensorPower 0) :
    x ∈ PermutationInvariants (cellPermutationRepresentation 0) := by
  intro σ
  have hσ : σ = 1 := Subsingleton.elim _ _
  subst σ
  simp [cellPermutationRepresentation]

end RNT.V2
