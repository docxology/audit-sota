import RNT.V2.Algebra.Occupation

/-!
# Independent multiplication in occupation coordinates

The multiplication below is defined directly from the certified occupation
structure constants.  It is therefore independent of decoding a coordinate
function back into the dense tensor carrier.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2

/-- File-local ring witness for the response algebra. -/
local instance occupationConvolutionResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- File-local ring witness for the tensor carrier. -/
local instance occupationConvolutionTensorCommRing (n : ℕ) :
    CommRing (CellResponseTensorPower n) :=
  cellTensorCommRing n

/-- File-local ring witness for the invariant subalgebra. -/
local instance occupationConvolutionInvariantCommRing (n : ℕ) :
    CommRing (CellTensorInvariants n) :=
  inferInstance

/-- File-local finite enumeration of four-species occupations. -/
local instance occupationConvolutionFinite (n : ℕ) : Fintype (Occupation n) :=
  occupationFintype n

/-- Multiplication of common-coefficient occupation functions, defined solely
from the explicit occupation structure constants. -/
def occupationConvolution {n : ℕ}
    (f g : Occupation n → ℂ) : Occupation n → ℂ :=
  fun c => ∑ a, ∑ b,
    f a * g b * (occupationMulCoeff a b c : ℂ)

/-- Every invariant tensor is reconstructed from its certified occupation
coordinates and orbit basis. -/
theorem occupationOrbitBasis_expansion {n : ℕ}
    (x : CellTensorInvariants n) :
    x = ∑ a : Occupation n,
      occupationCoordinateEquiv n x a • occupationOrbitBasis a := by
  apply (occupationCoordinateEquiv n).injective
  funext c
  simp only [map_sum, Finset.sum_apply, map_smul, Pi.smul_apply,
    occupationCoordinate_orbitBasis, Pi.single_apply, smul_eq_mul]
  simp

private theorem invariant_smul_mul_smul {n : ℕ} (a b : ℂ)
    (u v : CellTensorInvariants n) :
    (a • u) * (b • v) = (a * b) • (u * v) := by
  calc
    (a • u) * (b • v) = a • (u * (b • v)) :=
      Algebra.smul_mul_assoc a u (b • v)
    _ = a • (b • (u * v)) := by rw [Algebra.mul_smul_comm]
    _ = (a * b) • (u * v) := by rw [mul_smul]

/-- Occupation encoding carries invariant-tensor multiplication to the
independently defined occupation convolution. -/
theorem occupationCoordinate_mul {n : ℕ}
    (x y : CellTensorInvariants n) :
    occupationCoordinateEquiv n (x * y) =
      occupationConvolution (occupationCoordinateEquiv n x)
        (occupationCoordinateEquiv n y) := by
  rw [occupationOrbitBasis_expansion x, occupationOrbitBasis_expansion y]
  funext c
  simp only [Finset.sum_mul, Finset.mul_sum, invariant_smul_mul_smul, map_sum,
    Finset.sum_apply, map_smul, Pi.smul_apply, occupationOrbitBasis_mul,
    occupationConvolution]
  simp only [smul_eq_mul]
  simp [Pi.single_apply]
  rw [Finset.sum_comm]

end RNT.V2
