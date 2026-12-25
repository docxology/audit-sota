import RNT.V2.Physics.StarLocalResponse

/-!
# Scalar identities used by exact star elimination

These lemmas isolate the ordinary commutative-ring arithmetic behind one
hyper-dual leaf.  Keeping the identities generic prevents the much larger
tensor representation from obscuring the elementary Schur calculation.
-/

noncomputable section

namespace RNT.V2.StarResponse

/-- The explicit inverse of `2+x+y` in a local hyper-dual cell. -/
theorem denominatorInverseIdentity
    {R : Type*} [CommRing R] [Algebra ℂ R]
    (x y xy : R)
    (hx : x * x = 0) (hy : y * y = 0)
    (hxy : x * y = xy)
    (hxyx : xy * x = 0) (hxyy : xy * y = 0) :
    ((1 : R) + x + (1 + y)) *
      (algebraMap ℂ R (1 / 2) - algebraMap ℂ R (1 / 4) * x -
        algebraMap ℂ R (1 / 4) * y + algebraMap ℂ R (1 / 4) * xy) = 1 := by
  have hhalf : algebraMap ℂ R (1 / 2) =
      2 * algebraMap ℂ R (1 / 4) := by
    rw [← map_ofNat (algebraMap ℂ R) 2, ← map_mul]
    norm_num
  have hquarter : 4 * algebraMap ℂ R (1 / 4) = 1 := by
    rw [← map_ofNat (algebraMap ℂ R) 4, ← map_mul]
    norm_num
  rw [hhalf]
  calc
    ((1 : R) + x + (1 + y)) *
        (2 * algebraMap ℂ R (1 / 4) -
          algebraMap ℂ R (1 / 4) * x -
          algebraMap ℂ R (1 / 4) * y +
          algebraMap ℂ R (1 / 4) * xy) =
      4 * algebraMap ℂ R (1 / 4) -
          algebraMap ℂ R (1 / 4) * (x * x) -
          algebraMap ℂ R (1 / 4) * (y * y) +
          algebraMap ℂ R (1 / 4) * (xy * x) +
          algebraMap ℂ R (1 / 4) * (xy * y) +
          2 * algebraMap ℂ R (1 / 4) * (xy - x * y) := by ring
    _ = 4 * algebraMap ℂ R (1 / 4) := by
      rw [hx, hy, hxy, hxyx, hxyy]
      ring
    _ = 1 := hquarter

/-- Multiplying the explicit denominator inverse by `1+x` gives the exact
leaf-to-center response ratio. -/
theorem leafRatioIdentity
    {R : Type*} [CommRing R] [Algebra ℂ R]
    (x y xy : R)
    (hx : x * x = 0) (hxy : x * y = xy)
    (hxx : x * xy = 0) :
    ((1 : R) + x) *
      (algebraMap ℂ R (1 / 2) - algebraMap ℂ R (1 / 4) * x -
        algebraMap ℂ R (1 / 4) * y + algebraMap ℂ R (1 / 4) * xy) =
      algebraMap ℂ R (1 / 2) + algebraMap ℂ R (1 / 4) * x -
        algebraMap ℂ R (1 / 4) * y := by
  have hhalf : algebraMap ℂ R (1 / 2) =
      2 * algebraMap ℂ R (1 / 4) := by
    rw [← map_ofNat (algebraMap ℂ R) 2, ← map_mul]
    norm_num
  rw [hhalf]
  calc
    ((1 : R) + x) *
        (2 * algebraMap ℂ R (1 / 4) -
          algebraMap ℂ R (1 / 4) * x -
          algebraMap ℂ R (1 / 4) * y +
          algebraMap ℂ R (1 / 4) * xy) =
      2 * algebraMap ℂ R (1 / 4) +
          algebraMap ℂ R (1 / 4) * x -
          algebraMap ℂ R (1 / 4) * y -
          algebraMap ℂ R (1 / 4) * (x * x) +
          algebraMap ℂ R (1 / 4) * (x * xy) +
          algebraMap ℂ R (1 / 4) * (xy - x * y) := by ring
    _ = 2 * algebraMap ℂ R (1 / 4) +
        algebraMap ℂ R (1 / 4) * x -
        algebraMap ℂ R (1 / 4) * y := by
      rw [hx, hxy, hxx]
      ring

/-- The stiffness lost through one eliminated leaf is the certified branch
contribution used in `starSchur`. -/
theorem branchEliminationIdentity
    {R : Type*} [CommRing R] [Algebra ℂ R]
    (x y xy : R)
    (hx : x * x = 0) (hxy : x * y = xy) :
    ((1 : R) + x) *
      (1 - (algebraMap ℂ R (1 / 2) + algebraMap ℂ R (1 / 4) * x -
        algebraMap ℂ R (1 / 4) * y)) =
      algebraMap ℂ R (1 / 2) + algebraMap ℂ R (1 / 4) * (x + y + xy) := by
  have hhalf : algebraMap ℂ R (1 / 2) =
      2 * algebraMap ℂ R (1 / 4) := by
    rw [← map_ofNat (algebraMap ℂ R) 2, ← map_mul]
    norm_num
  have hquarter : 4 * algebraMap ℂ R (1 / 4) = 1 := by
    rw [← map_ofNat (algebraMap ℂ R) 4, ← map_mul]
    norm_num
  rw [hhalf]
  calc
    ((1 : R) + x) *
        (1 - (2 * algebraMap ℂ R (1 / 4) +
          algebraMap ℂ R (1 / 4) * x -
          algebraMap ℂ R (1 / 4) * y)) =
      2 * algebraMap ℂ R (1 / 4) +
          algebraMap ℂ R (1 / 4) * (x + y + xy) +
          (1 - 4 * algebraMap ℂ R (1 / 4)) * (1 + x) -
          algebraMap ℂ R (1 / 4) * (x * x) +
          algebraMap ℂ R (1 / 4) * (x * y - xy) := by ring
    _ = 2 * algebraMap ℂ R (1 / 4) +
        algebraMap ℂ R (1 / 4) * (x + y + xy) := by
      rw [hquarter, hx, hxy]
      ring

end RNT.V2.StarResponse
