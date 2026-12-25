import RNT.V2.Algebra.ExactReduction
import RNT.V2.Physics.StarOccupationConvolution
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Nat.Choose.Sum

/-!
# Finite radial quotient for the exchangeable-star response

The permutation-invariant occupation carrier has `choose (n + 3) 3`
coordinates.  For the named star compliance, the coefficients factor further
through the finite statistic `(active, mixed)`, whose admissible states satisfy
`0 ≤ mixed ≤ active ≤ n` and have cardinality `choose (n + 2) 2`.

This file makes that second carrier and the factorization explicit.  It does
not claim that the full invariant algebra has the smaller dimension, nor that
the smaller carrier is minimal.
-/

noncomputable section

open scoped BigOperators

namespace RNT.V2.StarResponse

open RNT.V2

/-- The finite triangular state space `0 ≤ mixed ≤ active ≤ n`. -/
abbrev StarRadialState (n : ℕ) := Σ active : Fin (n + 1), Fin (active.1 + 1)

/-- Scalar coordinates on the finite radial state space. -/
abbrev StarRadialCoordinates (n : ℕ) := StarRadialState n → ℂ

/-- Send a four-component occupation to its active/mixed radial state. -/
def occupationRadialState {n : ℕ} (a : Occupation n) : StarRadialState n :=
  ⟨⟨occupationActive a, Nat.lt_succ_of_le (Nat.sub_le _ _)⟩,
    ⟨occupationMixed a, Nat.lt_succ_of_le (occupationMixed_le_active a)⟩⟩

@[simp] theorem occupationRadialState_active {n : ℕ} (a : Occupation n) :
    (occupationRadialState a).1.1 = occupationActive a :=
  rfl

@[simp] theorem occupationRadialState_mixed {n : ℕ} (a : Occupation n) :
    (occupationRadialState a).2.1 = occupationMixed a :=
  rfl

/-- A canonical occupation representing a radial state. -/
def radialOccupationRepresentative {n : ℕ}
    (s : StarRadialState n) : Occupation n :=
  ⟨fun i =>
      if i = 0 then n - s.1.1
      else if i = 1 then s.1.1 - s.2.1
      else if i = 2 then 0
      else s.2.1,
    by
      rw [Fin.sum_univ_four]
      have hactive : s.1.1 ≤ n := Nat.le_of_lt_succ s.1.2
      have hmixed : s.2.1 ≤ s.1.1 := Nat.le_of_lt_succ s.2.2
      simp
      omega⟩

@[simp] theorem radialOccupationRepresentative_zero {n : ℕ}
    (s : StarRadialState n) :
    (radialOccupationRepresentative s).1 0 = n - s.1.1 := by
  simp [radialOccupationRepresentative]

@[simp] theorem radialOccupationRepresentative_three {n : ℕ}
    (s : StarRadialState n) :
    (radialOccupationRepresentative s).1 3 = s.2.1 := by
  simp [radialOccupationRepresentative]

/-- Every admissible radial state is realized by an occupation. -/
@[simp] theorem occupationRadialState_representative {n : ℕ}
    (s : StarRadialState n) :
    occupationRadialState (radialOccupationRepresentative s) = s := by
  have hactive :
      (occupationRadialState (radialOccupationRepresentative s)).1 = s.1 := by
    apply Fin.ext
    change n - (n - s.1.1) = s.1.1
    omega
  apply Sigma.ext hactive
  apply (Fin.heq_ext_iff
    (congrArg (fun active : Fin (n + 1) => active.1 + 1) hactive)).2
  rfl

theorem occupationRadialState_surjective (n : ℕ) :
    Function.Surjective
      (occupationRadialState : Occupation n → StarRadialState n) := by
  intro s
  exact ⟨radialOccupationRepresentative s,
    occupationRadialState_representative s⟩

/-- The triangular state count is the second stars-and-bars number. -/
theorem starRadialState_card (n : ℕ) :
    Fintype.card (StarRadialState n) = Nat.choose (n + 2) 2 := by
  calc
    Fintype.card (StarRadialState n)
        = ∑ i : Fin (n + 1), Fintype.card (Fin (i.1 + 1)) := by
          rw [Fintype.card_sigma]
    _ = ∑ i : Fin (n + 1), (i.1 + 1) := by
          simp [Fintype.card_fin]
    _ = ∑ i ∈ Finset.range (n + 1), (i + 1) := by
          simpa using
            (Finset.sum_range (n := n + 1) (f := fun i => i + 1)).symm
    _ = Nat.choose (n + 2) 2 := by
          simpa [Nat.choose_one_right] using (Nat.sum_range_add_choose n 1)

/-- The function-space carrier has the same finite dimension as its index. -/
theorem starRadialCoordinates_finrank (n : ℕ) :
    Module.finrank ℂ (StarRadialCoordinates n) = Nat.choose (n + 2) 2 := by
  rw [Module.finrank_fintype_fun_eq_card, starRadialState_card]

theorem starRadialState_card_eleven :
    Fintype.card (StarRadialState 11) = 78 := by
  rw [starRadialState_card]
  decide

theorem starRadialCoordinates_finrank_eleven :
    Module.finrank ℂ (StarRadialCoordinates 11) = 78 := by
  rw [starRadialCoordinates_finrank]
  decide

/-- Linear pullback from the finite radial carrier to occupation coordinates. -/
def radialLift (n : ℕ) :
    StarRadialCoordinates n →ₗ[ℂ] (Occupation n → ℂ) :=
  liftAlongLinear occupationRadialState

/-- Surjectivity of the statistic makes radial pullback injective. -/
theorem radialLift_injective (n : ℕ) : Function.Injective (radialLift n) := by
  exact liftAlong_injective occupationRadialState
    radialOccupationRepresentative occupationRadialState_representative

/-- The closed star response directly on the finite radial carrier. -/
def starRadialEvaluator (n : ℕ) : StarRadialCoordinates n :=
  fun s => starClosedComplex n s.1.1 s.2.1

/-- The existing occupation evaluator is exactly the pullback of the finite
radial evaluator. -/
theorem starOccupationEvaluator_eq_radialLift (n : ℕ) :
    starOccupationEvaluator n = radialLift n (starRadialEvaluator n) := by
  rfl

/-- The physical compliance coefficients factor through every occupation,
not merely through one representative of each fibre. -/
theorem invariantStarCompliance_eq_radialLift (n : ℕ) :
    occupationCoordinateEquiv n (invariantStarCompliance n) =
      radialLift n (starRadialEvaluator n) := by
  rw [invariantStarCompliance_eq_starOccupationEvaluator,
    starOccupationEvaluator_eq_radialLift]

/-- Same radial state implies the same physical compliance coefficient. -/
theorem invariantStarCompliance_eq_of_radialState_eq {n : ℕ}
    {a b : Occupation n} (h : occupationRadialState a = occupationRadialState b) :
    occupationCoordinateEquiv n (invariantStarCompliance n) a =
      occupationCoordinateEquiv n (invariantStarCompliance n) b := by
  rw [invariantStarCompliance_eq_radialLift]
  change starRadialEvaluator n (occupationRadialState a) =
    starRadialEvaluator n (occupationRadialState b)
  rw [h]

/-- Extend a finite radial vector by zero outside its triangular domain. -/
def radialExtend (n : ℕ) (F : StarRadialCoordinates n) : ℕ → ℕ → ℂ :=
  fun active mixed =>
    if hactive : active ≤ n then
      if hmixed : mixed ≤ active then
        F ⟨⟨active, Nat.lt_succ_of_le hactive⟩,
          ⟨mixed, Nat.lt_succ_of_le hmixed⟩⟩
      else 0
    else 0

@[simp] theorem radialExtend_apply
    (n : ℕ) (F : StarRadialCoordinates n)
    (active : Fin (n + 1)) (mixed : Fin (active.1 + 1)) :
    radialExtend n F active.1 mixed.1 = F ⟨active, mixed⟩ := by
  have hactive : active.1 ≤ n := Nat.le_of_lt_succ active.2
  have hmixed : mixed.1 ≤ active.1 := Nat.le_of_lt_succ mixed.2
  simp [radialExtend, hactive, hmixed]

@[simp] theorem radialExtend_apply_occupation
    {n : ℕ} (F : StarRadialCoordinates n) (a : Occupation n) :
    radialExtend n F (occupationActive a) (occupationMixed a) =
      F (occupationRadialState a) := by
  have hactive : occupationActive a ≤ n := Nat.sub_le _ _
  have hmixed : occupationMixed a ≤ occupationActive a :=
    occupationMixed_le_active a
  simp [radialExtend, occupationRadialState, hactive, hmixed]

@[simp] theorem starRadialOccupation_radialExtend
    (n : ℕ) (F : StarRadialCoordinates n) :
    starRadialOccupation n (radialExtend n F) =
      fun a => F (occupationRadialState a) := by
  funext a
  simp [starRadialOccupation]

/-- The three-weight predecessor action on the finite radial carrier. -/
def starRadialStep (n : ℕ)
    (F : StarRadialCoordinates n) : StarRadialCoordinates n :=
  fun s =>
    let active := s.1.1
    let mixed := s.2.1
    ((active - mixed : ℕ) : ℂ) *
        radialExtend n F (active - 1) mixed +
      (mixed : ℂ) * radialExtend n F (active - 1) (mixed - 1) +
      ((2 * mixed : ℕ) : ℂ) * radialExtend n F active (mixed - 1)

/-- Occupation convolution by the Schur-reduced center perturbation
`Z = ∑ᵢ (xᵢ + yᵢ + xᵢyᵢ)` closes exactly on the finite radial carrier.  This
does not assert local-flip equivariance of the full lifted physical matrix. -/
theorem occupationConvolution_starZ_radial_finite {n : ℕ}
    (F : StarRadialCoordinates n) (a : Occupation n) :
    occupationConvolution (starZOccupation n)
        (radialLift n F) a =
      starRadialStep n F (occupationRadialState a) := by
  rw [show radialLift n F = starRadialOccupation n (radialExtend n F) by
    exact (starRadialOccupation_radialExtend n F).symm]
  rw [occupationConvolution_starZ_radial
    (n := n) (F := radialExtend n F) (a := a)]
  rfl

/-- The all-`n` dimension ledger for the dense tensor carrier, permutation
invariants, and the star-specific radial output carrier.  The factorization
itself is supplied separately by `invariantStarCompliance_eq_radialLift`; this
conjunction alone does not assert maps between the three spaces. -/
theorem starResponse_carrier_dimensions (n : ℕ) :
    Module.finrank ℂ (CellResponseTensorPower n) = 4 ^ n ∧
      Module.finrank ℂ (CellTensorInvariants n) = Nat.choose (n + 3) 3 ∧
      Module.finrank ℂ (StarRadialCoordinates n) = Nat.choose (n + 2) 2 := by
  exact ⟨cellResponseTensorPower_finrank n,
    cellTensorInvariants_finrank n, starRadialCoordinates_finrank n⟩

theorem starResponse_carrier_dimensions_eleven :
    Module.finrank ℂ (CellResponseTensorPower 11) = 4194304 ∧
      Module.finrank ℂ (CellTensorInvariants 11) = 364 ∧
      Module.finrank ℂ (StarRadialCoordinates 11) = 78 := by
  constructor
  · rw [cellResponseTensorPower_finrank]
    decide
  constructor
  · rw [cellTensorInvariants_finrank]
    decide
  · exact starRadialCoordinates_finrank_eleven

end RNT.V2.StarResponse
