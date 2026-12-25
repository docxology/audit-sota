import RNT.V2.Physics.StarMaskSymmetry
import RNT.V2.Physics.StarRadialFibers
import RNT.V2.Physics.StarMatrixBridge
import RNT.V2.Algebra.ExactReduction

/-!
# Negative controls for the radial reduction

These small exact examples distinguish the proved center-compliance quotient
from common false generalizations: different occupations really can share one
radial value, the mixed count cannot be discarded, the full lifted matrix is
not fixed by local `x/y` flips, neither is the full lifted equilibrium,
arbitrary matrices need not be lumpable, and an asymmetric load need not be
invariant.
-/

noncomputable section

namespace RNT.V2.StarResponse

open RNT.V2

/-- Local response-algebra ring witness for the radial canaries. -/
local instance radialCanaryResponseCommRing : CommRing ResponseAlgebra :=
  responseAlgebraCommRing

/-- Local tensor-product ring witness for the radial canaries. -/
local instance radialCanaryTensorCommRing (n : ℕ) :
    CommRing (CellResponseTensorPower n) := cellTensorCommRing n

/-- Local finite occupation witness for the radial canaries. -/
local instance radialCanaryOccupationFinite (n : ℕ) : Fintype (Occupation n) :=
  occupationFintype n

/-- The three-factor radial state `(active,mixed) = (2,0)`. -/
def radialThreeTwoZero : StarRadialState 3 :=
  ⟨⟨2, by decide⟩, ⟨0, by decide⟩⟩

/-- The three-factor radial state `(active,mixed) = (2,1)`. -/
def radialThreeTwoOne : StarRadialState 3 :=
  ⟨⟨2, by decide⟩, ⟨1, by decide⟩⟩

/-- The `(active,mixed)=(2,0)` fibre at three factors has three different
`x/y` occupation splits. -/
theorem radialFiber_card_three_two_zero :
    Fintype.card (StarRadialFiber radialThreeTwoZero) = 3 := by
  rw [radialOccupationFiber_card]
  decide

/-- A representative of the `(2,0)` fibre with both single-active factors in
the `x` state. -/
def radialThreeTwoZeroXX : Occupation 3 :=
  radialOccupationWithSplit radialThreeTwoZero ⟨2, by decide⟩

/-- A different representative of the `(2,0)` fibre with one `x` and one `y`
single-active factor. -/
def radialThreeTwoZeroXY : Occupation 3 :=
  radialOccupationWithSplit radialThreeTwoZero ⟨1, by decide⟩

/-- Two genuinely different occupations can belong to the same radial fibre. -/
theorem distinct_occupations_same_radial :
    radialThreeTwoZeroXX ≠ radialThreeTwoZeroXY ∧
      occupationRadialState radialThreeTwoZeroXX =
        occupationRadialState radialThreeTwoZeroXY := by
  constructor
  · intro h
    have h1 := congrArg (fun a : Occupation 3 => a.1 1) h
    norm_num [radialThreeTwoZeroXX, radialThreeTwoZeroXY,
      radialOccupationWithSplit] at h1
  · simp [radialThreeTwoZeroXX, radialThreeTwoZeroXY]

/-- The physical center-compliance coefficient is constant on that nontrivial
fibre. -/
theorem distinct_occupations_same_compliance :
    occupationCoordinateEquiv 3 (invariantStarCompliance 3)
        radialThreeTwoZeroXX =
      occupationCoordinateEquiv 3 (invariantStarCompliance 3)
        radialThreeTwoZeroXY := by
  apply invariantStarCompliance_eq_of_radialState_eq
  exact distinct_occupations_same_radial.2

/-- Active count alone is insufficient: changing the mixed count changes the
exact center compliance. -/
theorem mixed_state_changes_center_compliance :
    starRadialEvaluator 3 radialThreeTwoZero ≠
      starRadialEvaluator 3 radialThreeTwoOne := by
  change (starClosedCoefficient 3 2 0 : ℂ) ≠
    (starClosedCoefficient 3 2 1 : ℂ)
  rw [starClosedCoefficient_three_table.2.2.2.1,
    starClosedCoefficient_three_table.2.2.2.2.1]
  norm_num

/-- The unique nonempty local-flip mask at one factor. -/
def allFlipOne : Fin 1 → Bool := ![true]

theorem localX_ne_localY_one : (localX (0 : Fin 1)) ≠ localY 0 := by
  have hne : localResponseWord (0 : Fin 1) 1 ≠ localResponseWord 0 2 := by
    intro h
    have h0 := congrFun h 0
    have h12 : (1 : CellState) ≠ 2 := by decide
    apply h12
    simpa only [localResponseWord, Function.update_self] using h0
  intro h
  have hc := congrArg
    (fun z => cellWordCoordinateLinear 1 z (localResponseWord 0 1)) h
  simp [localX, localY, Pi.single_apply, hne] at hc

theorem tensorFlip_localX_not_fixed :
    tensorFlip 1 allFlipOne (localX (0 : Fin 1)) ≠ localX 0 := by
  rw [tensorFlip_localX]
  simp [allFlipOne]
  exact localX_ne_localY_one.symm

/-- Apply a tensor-coordinate flip entrywise to a lifted star matrix. -/
def matrixTensorFlip {n : ℕ} (mask : Fin n → Bool)
    (M : Matrix (StarNode n) (StarNode n) (CellResponseTensorPower n)) :
    Matrix (StarNode n) (StarNode n) (CellResponseTensorPower n) :=
  fun i j => tensorFlip n mask (M i j)

theorem liftedStarMatrix_one_center_entry :
    liftedStarMatrix 1 none none =
      (1 : CellResponseTensorPower 1) + 1 + localX (0 : Fin 1) := by
  simp [liftedStarMatrix, localEdgeWeight, starEdgePerturbation,
    starEdgeVector, starLeafPerturbation, starLeafVector, Matrix.one_apply]
  ring

-- Exact one-leaf counterexample: the full lifted physical matrix is not
-- locally flip-invariant, even though its Schur-reduced center compliance is.
set_option synthInstance.maxHeartbeats 200000 in
-- Tensor-power instance synthesis for the matrix canary needs a local budget.
theorem liftedStarMatrix_not_fixed_by_local_flip :
    matrixTensorFlip allFlipOne (liftedStarMatrix 1) ≠ liftedStarMatrix 1 := by
  intro h
  have hc := congrArg
    (fun M : Matrix (StarNode 1) (StarNode 1) (CellResponseTensorPower 1) =>
      M none none) h
  simp only [matrixTensorFlip, liftedStarMatrix_one_center_entry,
    map_add, tensorFlip_one] at hc
  rw [tensorFlip_localX] at hc
  simp [allFlipOne] at hc
  exact localX_ne_localY_one hc.symm

private lemma localResponseWord_one_active :
    wordActive (localResponseWord (0 : Fin 1) 1) = 1 := by
  simp [wordActive, localResponseWord, activeState]

private lemma localResponseWord_one_mixed :
    wordMixed (localResponseWord (0 : Fin 1) 1) = 0 := by
  simp [wordMixed, localResponseWord, mixedState]

private lemma localResponseWord_two_active :
    wordActive (localResponseWord (0 : Fin 1) 2) = 1 := by
  simp [wordActive, localResponseWord, activeState]

private lemma localResponseWord_two_mixed :
    wordMixed (localResponseWord (0 : Fin 1) 2) = 0 := by
  simp [wordMixed, localResponseWord, mixedState]

private theorem radialTensor_one_x_coeff :
    cellWordCoordinateLinear 1 (radialTensor 1 (starClosedComplex 1))
      (localResponseWord 0 1) = (-1 / 9 : ℂ) := by
  rw [radialTensor_coordinate, localResponseWord_one_active,
    localResponseWord_one_mixed]
  norm_num [starClosedComplex, starClosedCoefficient, starRawSum, starRawTerm]

private theorem radialTensor_one_y_coeff :
    cellWordCoordinateLinear 1 (radialTensor 1 (starClosedComplex 1))
      (localResponseWord 0 2) = (-1 / 9 : ℂ) := by
  rw [radialTensor_coordinate, localResponseWord_two_active,
    localResponseWord_two_mixed]
  norm_num [starClosedComplex, starClosedCoefficient, starRawSum, starRawTerm]

set_option synthInstance.maxHeartbeats 200000 in
-- Tensor-coordinate multiplication needs a local instance-synthesis budget.
private theorem localX_radialTensor_one_x_coeff :
    cellWordCoordinateLinear 1
      (localX (0 : Fin 1) * radialTensor 1 (starClosedComplex 1))
      (localResponseWord 0 1) = (2 / 3 : ℂ) := by
  rw [localX_mul_radial_coordinate]
  simp [localResponseWord]
  rw [localResponseWord_one_active, localResponseWord_one_mixed]
  norm_num [starClosedComplex, starClosedCoefficient, starRawSum, starRawTerm]

set_option synthInstance.maxHeartbeats 200000 in
-- Tensor-coordinate multiplication needs a local instance-synthesis budget.
private theorem localY_radialTensor_one_x_coeff :
    cellWordCoordinateLinear 1
      (localY (0 : Fin 1) * radialTensor 1 (starClosedComplex 1))
      (localResponseWord 0 1) = 0 := by
  rw [localY_mul_radial_coordinate]
  simp [localResponseWord]

set_option synthInstance.maxHeartbeats 200000 in
-- Tensor-coordinate multiplication needs a local instance-synthesis budget.
private theorem localX_radialTensor_one_y_coeff :
    cellWordCoordinateLinear 1
      (localX (0 : Fin 1) * radialTensor 1 (starClosedComplex 1))
      (localResponseWord 0 2) = 0 := by
  rw [localX_mul_radial_coordinate]
  simp [localResponseWord]

set_option synthInstance.maxHeartbeats 200000 in
-- Tensor-coordinate multiplication needs a local instance-synthesis budget.
private theorem localY_radialTensor_one_y_coeff :
    cellWordCoordinateLinear 1
      (localY (0 : Fin 1) * radialTensor 1 (starClosedComplex 1))
      (localResponseWord 0 2) = (2 / 3 : ℂ) := by
  rw [localY_mul_radial_coordinate]
  simp [localResponseWord]
  rw [localResponseWord_two_active, localResponseWord_two_mixed]
  norm_num [starClosedComplex, starClosedCoefficient, starRawSum, starRawTerm]

private theorem liftedStarSolution_one_leaf_x_coeff :
    cellWordCoordinateLinear 1 (liftedStarSolution 1 (some (0 : Fin 1)))
      (localResponseWord 0 1) = (1 / 9 : ℂ) := by
  change cellWordCoordinateLinear 1
      (localLeafRatio (0 : Fin 1) * starCompliance 1) (localResponseWord 0 1) =
        (1 / 9 : ℂ)
  rw [← closedRadialTensor_eq_starCompliance 1]
  unfold localLeafRatio responseScalar closedRadialTensor
  rw [show
      (algebraMap ℂ (CellResponseTensorPower 1) (1 / 2 : ℂ) +
          algebraMap ℂ (CellResponseTensorPower 1) (1 / 4 : ℂ) * localX (0 : Fin 1) -
          algebraMap ℂ (CellResponseTensorPower 1) (1 / 4 : ℂ) * localY (0 : Fin 1)) *
        radialTensor 1 (starClosedComplex 1) =
      (1 / 2 : ℂ) • radialTensor 1 (starClosedComplex 1) +
        (1 / 4 : ℂ) • (localX (0 : Fin 1) * radialTensor 1 (starClosedComplex 1)) -
        (1 / 4 : ℂ) • (localY (0 : Fin 1) * radialTensor 1 (starClosedComplex 1)) by
      rw [Algebra.smul_def, Algebra.smul_def, Algebra.smul_def]
      ring]
  simp only [map_add, map_sub, map_smul, Pi.smul_apply, Pi.add_apply, Pi.sub_apply]
  rw [radialTensor_one_x_coeff, localX_radialTensor_one_x_coeff,
    localY_radialTensor_one_x_coeff]
  norm_num

private theorem liftedStarSolution_one_leaf_y_coeff :
    cellWordCoordinateLinear 1 (liftedStarSolution 1 (some (0 : Fin 1)))
      (localResponseWord 0 2) = (-2 / 9 : ℂ) := by
  change cellWordCoordinateLinear 1
      (localLeafRatio (0 : Fin 1) * starCompliance 1) (localResponseWord 0 2) =
        (-2 / 9 : ℂ)
  rw [← closedRadialTensor_eq_starCompliance 1]
  unfold localLeafRatio responseScalar closedRadialTensor
  rw [show
      (algebraMap ℂ (CellResponseTensorPower 1) (1 / 2 : ℂ) +
          algebraMap ℂ (CellResponseTensorPower 1) (1 / 4 : ℂ) * localX (0 : Fin 1) -
          algebraMap ℂ (CellResponseTensorPower 1) (1 / 4 : ℂ) * localY (0 : Fin 1)) *
        radialTensor 1 (starClosedComplex 1) =
      (1 / 2 : ℂ) • radialTensor 1 (starClosedComplex 1) +
        (1 / 4 : ℂ) • (localX (0 : Fin 1) * radialTensor 1 (starClosedComplex 1)) -
        (1 / 4 : ℂ) • (localY (0 : Fin 1) * radialTensor 1 (starClosedComplex 1)) by
      rw [Algebra.smul_def, Algebra.smul_def, Algebra.smul_def]
      ring]
  simp only [map_add, map_sub, map_smul, Pi.smul_apply, Pi.add_apply, Pi.sub_apply]
  rw [radialTensor_one_y_coeff, localX_radialTensor_one_y_coeff,
    localY_radialTensor_one_y_coeff]
  norm_num

private theorem tensorFlip_liftedStarSolution_one_leaf_x_coeff :
    cellWordCoordinateLinear 1
      (tensorFlip 1 allFlipOne (liftedStarSolution 1 (some (0 : Fin 1))))
      (localResponseWord 0 1) = (-2 / 9 : ℂ) := by
  change (cellWordCoordinateEquiv 1)
      (tensorFlip 1 allFlipOne (liftedStarSolution 1 (some (0 : Fin 1))))
      (localResponseWord 0 1) = (-2 / 9 : ℂ)
  rw [cellWordCoordinate_tensorFlip]
  have hflip : flipWord allFlipOne (localResponseWord 0 1) =
      localResponseWord 0 2 := by
    ext i
    fin_cases i
    simp [flipWord, localResponseWord, allFlipOne]
  rw [hflip]
  exact liftedStarSolution_one_leaf_y_coeff

/-- The complete one-leaf equilibrium is not invariant under the local `x/y`
flip.  The radial quotient is therefore certified only for the center
compliance observable, not for the full lifted solution. -/
theorem tensorFlip_liftedStarSolution_one_leaf_not_fixed :
    tensorFlip 1 allFlipOne (liftedStarSolution 1 (some (0 : Fin 1))) ≠
      liftedStarSolution 1 (some (0 : Fin 1)) := by
  intro h
  have hc := congrArg
    (fun z => cellWordCoordinateLinear 1 z (localResponseWord 0 1)) h
  change cellWordCoordinateLinear 1
      (tensorFlip 1 allFlipOne (liftedStarSolution 1 (some (0 : Fin 1))))
      (localResponseWord 0 1) =
    cellWordCoordinateLinear 1 (liftedStarSolution 1 (some (0 : Fin 1)))
      (localResponseWord 0 1) at hc
  rw [tensorFlip_liftedStarSolution_one_leaf_x_coeff,
    liftedStarSolution_one_leaf_x_coeff] at hc
  norm_num at hc

end RNT.V2.StarResponse

namespace RNT.V2

/-- Collapse a two-state carrier to its sole one-state quotient. -/
def collapseFinTwo (i : Fin 2) : Fin 1 :=
  ⟨i.1 % 1, Nat.mod_lt _ (by decide)⟩

/-- A two-state matrix whose two row sums differ. -/
def nonRowEquitableMatrix : Matrix (Fin 2) (Fin 2) ℕ := !![1, 0; 0, 2]

/-- Row-equitability is a real hypothesis: unequal row-fibre sums violate it
in this two-state example. -/
theorem nonRowEquitableMatrix_not_rowEquitable :
    ¬ RowEquitable nonRowEquitableMatrix collapseFinTwo := by
  intro h
  have hh := h (i₁ := (0 : Fin 2)) (i₂ := (1 : Fin 2)) rfl (0 : Fin 1)
  norm_num [rowFiberSum, rowFiber, nonRowEquitableMatrix, collapseFinTwo,
    Nat.mod_one,
    Matrix.cons_val_zero, Matrix.cons_val_one] at hh

/-- A load on two states that is not fixed by their transposition. -/
def asymmetricLoadTwo : Fin 2 → ℚ := ![1, 0]

/-- Transpose the two coordinates of a two-state load. -/
def swapLoadTwo (b : Fin 2 → ℚ) : Fin 2 → ℚ :=
  fun i => b (Equiv.swap 0 1 i)

/-- A non-invariant load cannot be silently promoted to the invariant-solve
theorem. -/
theorem asymmetricLoadTwo_not_fixed :
    swapLoadTwo asymmetricLoadTwo ≠ asymmetricLoadTwo := by
  intro h
  have h0 := congrFun h 0
  norm_num [swapLoadTwo, asymmetricLoadTwo, Equiv.swap_apply_def] at h0

end RNT.V2
