import RNT.V2.Physics.StarRadialBridge

/-!
# Dense star-response canaries

The uniform exponent `2*n+1` is an annihilation bound, not an asserted exact
nilpotence index.  This module supplies the narrower fact needed to reject an
incorrect global cube-zero truncation: at two leaves, a concrete cubic dense
coordinate is exactly six and hence nonzero.
-/

noncomputable section

namespace RNT.V2.StarResponse

open RNT.V2

/-- File-local ring witness for the response algebra. -/
local instance starCanaryResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Kronecker radial family representing the multiplicative unit. -/
def radialKronecker (m r : ℕ) : ℂ :=
  if m = 0 ∧ r = 0 then 1 else 0

/-- Complex three-predecessor action of the literal dense response sum. -/
def complexRadialZAction (F : ℕ → ℕ → ℂ) (m r : ℕ) : ℂ :=
  ((m - r : ℕ) : ℂ) * F (m - 1) r +
    (r : ℂ) * F (m - 1) (r - 1) +
    ((2 * r : ℕ) : ℂ) * F m (r - 1)

/-- The radial Kronecker family decodes to the tensor unit. -/
theorem radialTensor_kronecker_eq_one (n : ℕ) :
    radialTensor n radialKronecker = 1 := by
  apply (cellWordCoordinateEquiv n).injective
  change cellWordCoordinateLinear n (radialTensor n radialKronecker) =
    cellWordCoordinateLinear n 1
  funext w
  rw [radialTensor_coordinate, cellWordCoordinate_one]
  rfl

/-- Literal dense multiplication carries a radial tensor to the independently
defined three-predecessor radial action. -/
theorem denseResponseSum_mul_radialTensor
    (n : ℕ) (F : ℕ → ℕ → ℂ) :
    denseResponseSum n * radialTensor n F =
      radialTensor n (complexRadialZAction F) := by
  apply (cellWordCoordinateEquiv n).injective
  change cellWordCoordinateLinear n
      (denseResponseSum n * radialTensor n F) =
    cellWordCoordinateLinear n (radialTensor n (complexRadialZAction F))
  funext w
  rw [denseResponseSum_mul_radial_coordinate, radialTensor_coordinate]
  rfl

/-- Dense two-leaf word witnessing the failure of a universal cube-zero
truncation. -/
def denseNonCubeWord : CellWord 2 := ![3, 1]

theorem denseNonCubeWord_active : wordActive denseNonCubeWord = 2 := by
  decide

theorem denseNonCubeWord_mixed : wordMixed denseNonCubeWord = 1 := by
  decide

private theorem denseResponseSum_two_cube_radial :
    denseResponseSum 2 ^ 3 =
      radialTensor 2
        (complexRadialZAction
          (complexRadialZAction
            (complexRadialZAction radialKronecker))) := by
  calc
    denseResponseSum 2 ^ 3 =
        denseResponseSum 2 *
          (denseResponseSum 2 * (denseResponseSum 2 * 1)) := by ring
    _ = denseResponseSum 2 *
          (denseResponseSum 2 *
            (denseResponseSum 2 * radialTensor 2 radialKronecker)) := by
          rw [radialTensor_kronecker_eq_one]
    _ = radialTensor 2
          (complexRadialZAction
            (complexRadialZAction
              (complexRadialZAction radialKronecker))) := by
          rw [denseResponseSum_mul_radialTensor,
            denseResponseSum_mul_radialTensor,
            denseResponseSum_mul_radialTensor]

/-- With no leaf factors, the literal dense response sum has zero cube. -/
theorem denseResponseSum_zero_cube_eq_zero :
    denseResponseSum 0 ^ 3 = 0 := by
  have hzero : denseResponseSum 0 = 0 := by
    simp [denseResponseSum]
  rw [hzero]
  rw [pow_succ]
  exact mul_zero ((0 : CellResponseTensorPower 0) ^ 2)

/-- With one leaf factor, the literal dense response sum has zero cube. -/
theorem denseResponseSum_one_cube_eq_zero :
    denseResponseSum 1 ^ 3 = 0 := by
  simpa [denseResponseSum] using localDelta_cube (0 : Fin 1)

/-- The selected cubic dense coordinate is exactly six. -/
theorem denseResponseSum_two_cube_coordinate :
    cellWordCoordinateLinear 2 (denseResponseSum 2 ^ 3) denseNonCubeWord = 6 := by
  rw [denseResponseSum_two_cube_radial, radialTensor_coordinate,
    denseNonCubeWord_active, denseNonCubeWord_mixed]
  norm_num [complexRadialZAction, radialKronecker]

/-- At two leaves the global dense response sum is not cube-zero.  This is a
specific canary, not a claim that the upper bound `2*n+1` is always minimal. -/
theorem denseResponseSum_two_cube_ne_zero :
    denseResponseSum 2 ^ 3 ≠ 0 := by
  intro hzero
  have hcoordinate := denseResponseSum_two_cube_coordinate
  rw [hzero] at hcoordinate
  simp only [map_zero, Pi.zero_apply] at hcoordinate
  norm_num at hcoordinate

end RNT.V2.StarResponse
