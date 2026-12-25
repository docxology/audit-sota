import Mathlib.Data.Finsupp.Multiset
import Mathlib.Data.Sym.Card
import Mathlib.LinearAlgebra.Dimension.Constructions

/-!
# Generic occupation-coordinate dimension schema

For an arbitrary finite alphabet `α`, an occupation records nonnegative counts
whose total is `n`.  This is the classical stars-and-bars carrier underlying
the specialized four-state and seven-state RNT occupation spaces.

The final theorem deliberately assumes a supplied linear equivalence.  It does
not claim that every tensor-invariant problem automatically has occupation
coordinates; that operator- and representation-specific bridge must be proved
separately.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2

/-- Occupation counts of total degree `n` over an arbitrary finite alphabet. -/
abbrev GenericOccupation
    (α : Type*) [Fintype α] (n : ℕ) :=
  {a : α → ℕ // ∑ i, a i = n}

/-- Classical equivalence between symmetric words and their multiplicities. -/
noncomputable def genericSymOccupationEquiv
    (α : Type*) [DecidableEq α] [Fintype α] (n : ℕ) :
    Sym α n ≃ GenericOccupation α n :=
  Sym.equivNatSumOfFintype α n

/-- Canonical finite enumeration transported from symmetric words. -/
noncomputable def genericOccupationFintype
    (α : Type*) [DecidableEq α] [Fintype α] (n : ℕ) :
    Fintype (GenericOccupation α n) :=
  Fintype.ofEquiv (Sym α n) (genericSymOccupationEquiv α n)

/-- File-local finite witness; it does not alter global instance resolution. -/
local instance genericOccupationFiniteLocal
    (α : Type*) [DecidableEq α] [Fintype α] (n : ℕ) :
    Fintype (GenericOccupation α n) :=
  genericOccupationFintype α n

/-- Cardinality in the form valid even for an empty alphabet. -/
theorem genericOccupation_card_choose_left
    (α : Type*) [DecidableEq α] [Fintype α] (n : ℕ) :
    Fintype.card (GenericOccupation α n) =
      Nat.choose (Fintype.card α + n - 1) n := by
  rw [Fintype.card_congr (genericSymOccupationEquiv α n).symm,
    Sym.card_sym_eq_choose]

/-- Stars-and-bars cardinality for a nonempty alphabet of size `d`:
`choose (n + d - 1) (d - 1)`. -/
theorem genericOccupation_card_choose_right
    (α : Type*) [DecidableEq α] [Fintype α] [Nonempty α] (n : ℕ) :
    Fintype.card (GenericOccupation α n) =
      Nat.choose (n + Fintype.card α - 1) (Fintype.card α - 1) := by
  rw [genericOccupation_card_choose_left]
  have hα : 0 < Fintype.card α := Fintype.card_pos_iff.mpr ‹Nonempty α›
  have hd : Fintype.card α = (Fintype.card α - 1) + 1 :=
    (Nat.succ_pred_eq_of_pos hα).symm
  calc
    Nat.choose (Fintype.card α + n - 1) n =
        Nat.choose (n + (Fintype.card α - 1)) n := by
      rw [Nat.add_comm (Fintype.card α) n, hd]
      simp [Nat.add_assoc]
    _ = Nat.choose (n + (Fintype.card α - 1))
          ((n + (Fintype.card α - 1)) - n) := by
      exact (Nat.choose_symm
        (Nat.le_add_right n (Fintype.card α - 1))).symm
    _ = Nat.choose (n + (Fintype.card α - 1))
          (Fintype.card α - 1) := by
      rw [Nat.add_sub_cancel_left]
    _ = Nat.choose (n + Fintype.card α - 1)
          (Fintype.card α - 1) := by
      rw [hd]
      simp [Nat.add_assoc]

/-- Dimension of the full function space on generic occupation coordinates. -/
theorem genericOccupationCoordinates_finrank
    (k α : Type*) [DivisionRing k]
    [DecidableEq α] [Fintype α] [Nonempty α] (n : ℕ) :
    Module.finrank k (GenericOccupation α n → k) =
      Nat.choose (n + Fintype.card α - 1) (Fintype.card α - 1) := by
  rw [Module.finrank_fintype_fun_eq_card]
  exact genericOccupation_card_choose_right α n

/-- Any carrier already proved linearly equivalent to generic occupation
coordinates inherits their classical dimension formula. -/
theorem finrank_eq_genericOccupation_of_linearEquiv
    (k V α : Type*) [DivisionRing k] [AddCommGroup V] [Module k V]
    [DecidableEq α] [Fintype α] [Nonempty α] (n : ℕ)
    (e : V ≃ₗ[k] (GenericOccupation α n → k)) :
    Module.finrank k V =
      Nat.choose (n + Fintype.card α - 1) (Fintype.card α - 1) := by
  rw [LinearEquiv.finrank_eq e, genericOccupationCoordinates_finrank]

end RNT.V2
