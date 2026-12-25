import RNT.V2.Algebra.BinarySector
import RNT.V2.Algebra.FullOccupation

/-!
# Carrier-bound dimension canaries

The all-active binary sector corresponding to the original
`n + 1` ansatz, the full `B4` invariant algebra, and the full `A7` invariant
algebra are three different mathematical objects.  Their exact dimensions at
eleven factors are proved from the corresponding carriers.
-/

noncomputable section

namespace RNT.V2

/-- File-local ring structure used by the carrier-dimension canaries. -/
local instance dimensionCanariesResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

theorem binarySectorSpan_finrank_eleven :
    Module.finrank ℂ (BinarySectorSpan 11) = 12 := by
  simpa using binarySectorSpan_finrank 11

theorem cellTensorInvariants_finrank_eleven :
    Module.finrank ℂ (CellTensorInvariants 11) = 364 := by
  rw [cellTensorInvariants_finrank]
  norm_num [Nat.choose]

theorem fullResponseTensorInvariants_finrank_eleven :
    Module.finrank ℂ (FullResponseTensorInvariants 11) = 12376 := by
  rw [fullResponseTensorInvariants_finrank]
  norm_num [Nat.choose]

theorem cellResponseTensorPower_finrank_eleven :
    Module.finrank ℂ (CellResponseTensorPower 11) = 4194304 := by
  rw [cellResponseTensorPower_finrank]
  norm_num

/-- Strict carrier-bound separation of the binary, `B4`-invariant, full
`A7`-invariant, and dense `B4` tensor dimensions. -/
theorem responseCarrier_dimension_chain_eleven :
    Module.finrank ℂ (BinarySectorSpan 11) <
      Module.finrank ℂ (CellTensorInvariants 11) ∧
    Module.finrank ℂ (CellTensorInvariants 11) <
      Module.finrank ℂ (FullResponseTensorInvariants 11) ∧
    Module.finrank ℂ (FullResponseTensorInvariants 11) <
      Module.finrank ℂ (CellResponseTensorPower 11) := by
  rw [binarySectorSpan_finrank_eleven,
    cellTensorInvariants_finrank_eleven,
    fullResponseTensorInvariants_finrank_eleven,
    cellResponseTensorPower_finrank_eleven]
  norm_num

/-- At eleven factors the exact dense-to-invariant coordinate ratio exceeds
ten thousand.  This is a dimension theorem, not a wall-time theorem. -/
theorem dense_to_occupation_ratio_gt_ten_thousand :
    4 ^ 11 > 10000 * Nat.choose 14 3 := by
  norm_num [Nat.choose]

end RNT.V2
