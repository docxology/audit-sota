import Mathlib.Data.Fin.Basic

/-!
# Spatial carrier of the exchangeable star

The center is represented by `none`; every leaf is represented by `some i`.
This small module is shared by the base matrix and the lifted response solver.
-/

namespace RNT.V2

/-- One center (`none`) and `n` leaves (`some i`). -/
abbrev StarNode (n : ℕ) := Option (Fin n)

/-- Unit load at the center of the star. -/
def starLoad (R : Type*) [Zero R] [One R] (n : ℕ) : StarNode n → R
  | none => 1
  | some _ => 0

end RNT.V2
