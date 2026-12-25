import RNT.V2.Physics.StarRadialBridge

/-!
# Structure-constant form of the star occupation recurrence

This module expresses the dense radial bridge through the independently
defined occupation convolution.  Its left operand is obtained by encoding the
literal tensor `Σᵢ(xᵢ+yᵢ+xᵢyᵢ)`; its right operand is a direct function of the
four occupation counts.
-/

noncomputable section

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the response algebra. -/
local instance starOccupationConvolutionResponseCommRing :
    CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- File-local ring witness for the tensor carrier. -/
local instance starOccupationConvolutionTensorCommRing (n : ℕ) :
    CommRing (CellResponseTensorPower n) :=
  cellTensorCommRing n

/-- File-local ring witness for the invariant subalgebra. -/
local instance starOccupationConvolutionInvariantCommRing (n : ℕ) :
    CommRing (CellTensorInvariants n) :=
  inferInstance

/-- Occupation coordinates of the literal dense star perturbation.  This
definition does not mention the radial recurrence. -/
noncomputable def starZOccupation (n : ℕ) : Occupation n → ℂ :=
  occupationCoordinateEquiv n (starZInvariant n)

/-- Direct radial occupation family, computed from `m=n-a₀` and `r=a₃`. -/
def starRadialOccupation (n : ℕ) (F : ℕ → ℕ → ℂ) :
    Occupation n → ℂ :=
  fun a => F (occupationActive a) (occupationMixed a)

@[simp] theorem occupationCoordinate_radialInvariant_eq
    {n : ℕ} (F : ℕ → ℕ → ℂ) :
    occupationCoordinateEquiv n (radialInvariant n F) =
      starRadialOccupation n F := by
  funext a
  exact occupationCoordinate_radialInvariant F a

/-- Independent occupation convolution by the dense perturbation has exactly
the certified three-predecessor radial action. -/
theorem occupationConvolution_starZ_radial {n : ℕ}
    (F : ℕ → ℕ → ℂ) (a : Occupation n) :
    occupationConvolution (starZOccupation n)
        (starRadialOccupation n F) a =
      ((occupationActive a - occupationMixed a : ℕ) : ℂ) *
          F (occupationActive a - 1) (occupationMixed a) +
        (occupationMixed a : ℂ) *
          F (occupationActive a - 1) (occupationMixed a - 1) +
        ((2 * occupationMixed a : ℕ) : ℂ) *
          F (occupationActive a) (occupationMixed a - 1) := by
  have hmul := congrFun
    (occupationCoordinate_mul (starZInvariant n) (radialInvariant n F)) a
  rw [occupationCoordinate_radialInvariant_eq] at hmul
  change occupationConvolution
      (occupationCoordinateEquiv n (starZInvariant n))
      (starRadialOccupation n F) a = _
  rw [← hmul]
  exact occupationCoordinate_starZ_mul_radial F a

/-- Same theorem stated solely through the four explicit occupation entries. -/
theorem occupationConvolution_starZ_radial_explicit {n : ℕ}
    (F : ℕ → ℕ → ℂ) (a : Occupation n) :
    occupationConvolution (starZOccupation n)
        (starRadialOccupation n F) a =
      (((n - a.1 0) - a.1 3 : ℕ) : ℂ) *
          F ((n - a.1 0) - 1) (a.1 3) +
        (a.1 3 : ℂ) *
          F ((n - a.1 0) - 1) (a.1 3 - 1) +
        ((2 * a.1 3 : ℕ) : ℂ) *
          F (n - a.1 0) (a.1 3 - 1) := by
  simpa only [occupationActive, occupationMixed] using
    occupationConvolution_starZ_radial F a

/-- Empty-star canary: convolution by the literal dense perturbation is zero. -/
theorem occupationConvolution_starZ_zero
    (F : ℕ → ℕ → ℂ) (a : Occupation 0) :
    occupationConvolution (starZOccupation 0)
        (starRadialOccupation 0 F) a = 0 := by
  rw [occupationConvolution_starZ_radial_explicit]
  have h3 : a.1 3 = 0 := by
    have hsum := a.2
    rw [Fin.sum_univ_four] at hsum
    omega
  simp [h3]

end RNT.V2.StarResponse
