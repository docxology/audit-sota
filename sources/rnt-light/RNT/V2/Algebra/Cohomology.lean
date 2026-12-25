import RNT.V2.Algebra.Filtration
import Mathlib.Algebra.Category.ModuleCat.Basic
import Mathlib.Algebra.Homology.ShortComplex.ModuleCat
import Mathlib.Algebra.Homology.ShortComplex.HomologicalComplex

/-!
# Weight cochains and the selected H3 quotient

The RNT weight is independent of augmentation order.  Its homogeneous pieces
form an actual zero-differential cochain complex with dimensions 1, 2, 2, 2.
The one-dimensional ChosenH3 is a further explicit quotient, never ordinary
cohomology.
-/

noncomputable section

open CategoryTheory

namespace RNT.V2

open RNT.Algebra
open RNT.Algebra.BasisAlgebra

/-- Honest homogeneous component: all coordinates outside weight `k` vanish. -/
def WeightComponent (k : ℕ) : Submodule ℂ ResponseAlgebra where
  carrier := {z | ∀ b, rntWeight b ≠ k → z b = 0}
  zero_mem' := by intro b _; rfl
  add_mem' := by
    intro x y hx hy b hb
    change x b + y b = 0
    rw [hx b hb, hy b hb, zero_add]
  smul_mem' := by
    intro c x hx b hb
    change c * x b = 0
    rw [hx b hb, mul_zero]

/-- Homogeneous pieces for augmentation/response order. -/
def WeilLayer (k : ℕ) : Submodule ℂ ResponseAlgebra where
  carrier := {z | ∀ b, responseDegree b ≠ k → z b = 0}
  zero_mem' := by intro b _; rfl
  add_mem' := by
    intro x y hx hy b hb
    change x b + y b = 0
    rw [hx b hb, hy b hb, zero_add]
  smul_mem' := by
    intro c x hx b hb
    change c * x b = 0
    rw [hx b hb, mul_zero]

/-- Project a response value onto its RNT weight-`k` coordinates. -/
def weightProject (k : ℕ) : ResponseAlgebra →ₗ[ℂ] ResponseAlgebra where
  toFun z b := if rntWeight b = k then z b else 0
  map_add' := by
    intro x y
    ext b
    change (if rntWeight b = k then x b + y b else 0) =
      (if rntWeight b = k then x b else 0) +
      (if rntWeight b = k then y b else 0)
    by_cases h : rntWeight b = k <;> simp [h]
  map_smul' := by
    intro c x
    ext b
    change (if rntWeight b = k then c * x b else 0) =
      c * (if rntWeight b = k then x b else 0)
    by_cases h : rntWeight b = k <;> simp [h]

theorem weightProject_mem (k : ℕ) (z : ResponseAlgebra) :
    weightProject k z ∈ WeightComponent k := by
  intro b hb
  simp [weightProject, hb]

theorem weightProject_idem (k : ℕ) (z : ResponseAlgebra) :
    weightProject k (weightProject k z) = weightProject k z := by
  ext b
  by_cases h : rntWeight b = k <;> simp [weightProject, h]

/-- Basis indices whose RNT weight is exactly `k`. -/
def WeightIndex (k : ℕ) := {b : NilpotentDGBasis // rntWeight b = k}

instance (k : ℕ) : Fintype (WeightIndex k) := by
  unfold WeightIndex
  infer_instance

/-- Coordinate equivalence for a homogeneous RNT weight component. -/
def weightComponentEquiv (k : ℕ) : WeightComponent k ≃ₗ[ℂ] (WeightIndex k → ℂ) where
  toFun z i := z.1 i.1
  invFun f := ⟨fun b => if h : rntWeight b = k then f ⟨b, h⟩ else 0, by
    intro b hb
    simp [hb]⟩
  left_inv z := by
    apply Subtype.ext
    funext b
    by_cases h : rntWeight b = k
    · simp [h]
    · simp [h, z.2 b h]
  right_inv f := by
    funext i
    simp [i.2]
  map_add' f g := by rfl
  map_smul' c f := by rfl

theorem finrank_weight_zero : Module.finrank ℂ (WeightComponent 0) = 1 := by
  have hcard : Fintype.card (WeightIndex 0) = 1 := by decide
  rw [LinearEquiv.finrank_eq (weightComponentEquiv 0)]
  simp [hcard]

theorem finrank_weight_one : Module.finrank ℂ (WeightComponent 1) = 2 := by
  have hcard : Fintype.card (WeightIndex 1) = 2 := by decide
  rw [LinearEquiv.finrank_eq (weightComponentEquiv 1)]
  simp [hcard]

theorem finrank_weight_two : Module.finrank ℂ (WeightComponent 2) = 2 := by
  have hcard : Fintype.card (WeightIndex 2) = 2 := by decide
  rw [LinearEquiv.finrank_eq (weightComponentEquiv 2)]
  simp [hcard]

theorem finrank_weight_three : Module.finrank ℂ (WeightComponent 3) = 2 := by
  have hcard : Fintype.card (WeightIndex 3) = 2 := by decide
  rw [LinearEquiv.finrank_eq (weightComponentEquiv 3)]
  simp [hcard]

theorem weightComponent_eq_bot_of_four_le {k : ℕ} (hk : 4 ≤ k) :
    WeightComponent k = ⊥ := by
  ext z
  constructor
  · intro hz
    simp only [Submodule.mem_bot]
    apply BasisAlgebra.ext
    intro b
    apply hz b
    cases b <;> simp [rntWeight, NilpotentDGBasis.degree] <;> omega
  · intro hz
    have hz0 : z = 0 := by simpa only [Submodule.mem_bot] using hz
    subst z
    exact Submodule.zero_mem _


/-- The RNT-weight cochain complex with identically zero differential. -/
def weightCochainComplex : CochainComplex (ModuleCat ℂ) ℕ where
  X k := ModuleCat.of ℂ (WeightComponent k)
  d _ _ := 0
  shape := by
    intro i j hij
    rfl
  d_comp_d' := by
    intro i j k hij hjk
    simp

@[simp] theorem weightCochainComplex_d (i j : ℕ) :
    weightCochainComplex.d i j = 0 := rfl

/--
The actual Mathlib homology object of the zero-differential weight complex is
canonically isomorphic to its degree-`k` cochain object.
-/
noncomputable def weightHomologyIsoWeightComponent (k : ℕ) :
    weightCochainComplex.homology k ≅ ModuleCat.of ℂ (WeightComponent k) :=
  (weightCochainComplex.isoHomologyπ _ k rfl
      (weightCochainComplex_d _ _)).symm ≪≫
    weightCochainComplex.iCyclesIso k _ rfl
      (weightCochainComplex_d _ _)

/-- The underlying linear equivalence of the categorical homology bridge. -/
noncomputable def weightHomologyLinearEquiv (k : ℕ) :
    weightCochainComplex.homology k ≃ₗ[ℂ] WeightComponent k :=
  (weightHomologyIsoWeightComponent k).toLinearEquiv

/-- Homology and the corresponding zero-differential cochain have equal dimension. -/
theorem weightHomology_finrank_eq (k : ℕ) :
    Module.finrank ℂ (weightCochainComplex.homology k) =
      Module.finrank ℂ (WeightComponent k) :=
  LinearEquiv.finrank_eq (weightHomologyLinearEquiv k)

theorem weightHomology_zero_finrank :
    Module.finrank ℂ (weightCochainComplex.homology 0) = 1 := by
  rw [weightHomology_finrank_eq, finrank_weight_zero]

theorem weightHomology_one_finrank :
    Module.finrank ℂ (weightCochainComplex.homology 1) = 2 := by
  rw [weightHomology_finrank_eq, finrank_weight_one]

theorem weightHomology_two_finrank :
    Module.finrank ℂ (weightCochainComplex.homology 2) = 2 := by
  rw [weightHomology_finrank_eq, finrank_weight_two]

theorem weightHomology_three_finrank :
    Module.finrank ℂ (weightCochainComplex.homology 3) = 2 := by
  rw [weightHomology_finrank_eq, finrank_weight_three]

/-- Kernel modulo image for a zero differential is `C^k / 0`. -/
abbrev OrdinaryHQuotient (k : ℕ) :=
  WeightComponent k ⧸ (⊥ : Submodule ℂ (WeightComponent k))

/-- Quotienting a weight component by zero recovers the component itself. -/
noncomputable def ordinaryHQuotientEquiv (k : ℕ) :
    OrdinaryHQuotient k ≃ₗ[ℂ] WeightComponent k :=
  Submodule.quotEquivOfEqBot (⊥ : Submodule ℂ (WeightComponent k)) rfl

/-- For the zero differential, ordinary cohomology is the honest weight component itself. -/
abbrev OrdinaryH (k : ℕ) := WeightComponent k

theorem ordinaryH_finrank_eq_quotient (k : ℕ) :
    Module.finrank ℂ (OrdinaryHQuotient k) = Module.finrank ℂ (OrdinaryH k) := by
  exact LinearEquiv.finrank_eq (ordinaryHQuotientEquiv k)

theorem ordinaryH_zero_finrank : Module.finrank ℂ (OrdinaryH 0) = 1 :=
  finrank_weight_zero

theorem ordinaryH_one_finrank : Module.finrank ℂ (OrdinaryH 1) = 2 :=
  finrank_weight_one

theorem ordinaryH_two_finrank : Module.finrank ℂ (OrdinaryH 2) = 2 :=
  finrank_weight_two

theorem ordinaryH_three_finrank : Module.finrank ℂ (OrdinaryH 3) = 2 :=
  finrank_weight_three

/-- The ordinary degree-three class represented by `eps1theta`. -/
def h3eps1theta : OrdinaryH 3 := ⟨basis .eps1theta, by
  intro b hb
  cases b <;> simp [rntWeight, NilpotentDGBasis.degree, basis] at hb ⊢⟩

/-- The ordinary degree-three class represented by `eps2theta`. -/
def h3eps2theta : OrdinaryH 3 := ⟨basis .eps2theta, by
  intro b hb
  cases b <;> simp [rntWeight, NilpotentDGBasis.degree, basis] at hb ⊢⟩

/-- Symmetric selected H3 functional. Its kernel is the line eps1theta-eps2theta. -/
def h3Sum : OrdinaryH 3 →ₗ[ℂ] ℂ where
  toFun z := z.1 .eps1theta + z.1 .eps2theta
  map_add' := by
    intro x y
    change (x.1 .eps1theta + y.1 .eps1theta) +
      (x.1 .eps2theta + y.1 .eps2theta) =
      (x.1 .eps1theta + x.1 .eps2theta) +
      (y.1 .eps1theta + y.1 .eps2theta)
    ring
  map_smul' := by
    intro c x
    change c * x.1 .eps1theta + c * x.1 .eps2theta =
      c * (x.1 .eps1theta + x.1 .eps2theta)
    ring

theorem h3Sum_eps1theta : h3Sum h3eps1theta = 1 := by
  simp [h3Sum, h3eps1theta, basis]

theorem h3Sum_eps2theta : h3Sum h3eps2theta = 1 := by
  simp [h3Sum, h3eps2theta, basis]

theorem h3Sum_surjective : Function.Surjective h3Sum := by
  intro c
  refine ⟨c • h3eps1theta, ?_⟩
  simp [h3Sum_eps1theta]

/-- The relation asserted by RNT: `eps1theta - eps2theta` spans the killed line. -/
def h3RelationLine : Submodule ℂ (OrdinaryH 3) :=
  Submodule.span ℂ {h3eps1theta - h3eps2theta}

theorem ker_h3Sum_eq_relationLine :
    LinearMap.ker h3Sum = h3RelationLine := by
  apply le_antisymm
  · intro z hz
    change z ∈ Submodule.span ℂ {h3eps1theta - h3eps2theta}
    rw [Submodule.mem_span_singleton]
    refine ⟨z.1 .eps1theta, ?_⟩
    have hsum : z.1 .eps1theta + z.1 .eps2theta = 0 := by
      exact hz
    have he2 : z.1 .eps2theta = -z.1 .eps1theta := by
      linear_combination hsum
    have hz0 : z.1 .one = 0 := z.2 .one (by decide)
    have hz1 : z.1 .eps1 = 0 := z.2 .eps1 (by decide)
    have hz2 : z.1 .eps2 = 0 := z.2 .eps2 (by decide)
    have hzt : z.1 .theta = 0 := z.2 .theta (by decide)
    have hz12 : z.1 .eps1eps2 = 0 := z.2 .eps1eps2 (by decide)
    apply Subtype.ext
    apply BasisAlgebra.ext
    intro b
    change BasisAlgebra.smul (z.1 .eps1theta)
      (BasisAlgebra.add (basis .eps1theta) (BasisAlgebra.neg (basis .eps2theta))) b = z.1 b
    cases b <;>
      simp [BasisAlgebra.smul, BasisAlgebra.add, BasisAlgebra.neg, basis,
        hz0, hz1, hz2, hzt, hz12, he2]
  · intro z hz
    change z ∈ Submodule.span ℂ {h3eps1theta - h3eps2theta} at hz
    rw [Submodule.mem_span_singleton] at hz
    rcases hz with ⟨c, rfl⟩
    change h3Sum (c • (h3eps1theta - h3eps2theta)) = 0
    simp [h3Sum_eps1theta, h3Sum_eps2theta]

/-- The explicitly selected quotient by the line `eps1theta - eps2theta`. -/
abbrev ChosenH3 : Type := OrdinaryH 3 ⧸ h3RelationLine

/-- The selected degree-three quotient is linearly equivalent to `ℂ`. -/
noncomputable def chosenH3Equiv : ChosenH3 ≃ₗ[ℂ] ℂ :=
  (Submodule.quotEquivOfEq h3RelationLine (LinearMap.ker h3Sum)
    ker_h3Sum_eq_relationLine.symm).trans
    (h3Sum.quotKerEquivOfSurjective h3Sum_surjective)

theorem chosenH3Equiv_mk (z : OrdinaryH 3) :
    chosenH3Equiv (h3RelationLine.mkQ z) = h3Sum z := by
  change (h3Sum.quotKerEquivOfSurjective h3Sum_surjective)
    (Submodule.Quotient.mk z) = h3Sum z
  rfl

/-- The selected quotient class of `eps1theta`. -/
def chosenClassEps1theta : ChosenH3 :=
  h3RelationLine.mkQ h3eps1theta

/-- The selected quotient class of `eps2theta`. -/
def chosenClassEps2theta : ChosenH3 :=
  h3RelationLine.mkQ h3eps2theta

theorem chosen_classes_equal : chosenClassEps1theta = chosenClassEps2theta := by
  change (Submodule.Quotient.mk h3eps1theta : ChosenH3) =
    Submodule.Quotient.mk h3eps2theta
  rw [Submodule.Quotient.eq]
  exact Submodule.subset_span (by simp)

theorem chosen_class_ne_zero : chosenClassEps2theta ≠ 0 := by
  intro h
  change (Submodule.Quotient.mk h3eps2theta : ChosenH3) = 0 at h
  have hm : h3eps2theta ∈ h3RelationLine := by
    exact (Submodule.Quotient.mk_eq_zero h3RelationLine).1 h
  have hk : h3eps2theta ∈ LinearMap.ker h3Sum := by
    rwa [ker_h3Sum_eq_relationLine]
  have hz : h3Sum h3eps2theta = 0 := hk
  simp [h3Sum_eps2theta] at hz

theorem chosenH3_finrank : Module.finrank ℂ ChosenH3 = 1 := by
  rw [LinearEquiv.finrank_eq chosenH3Equiv]
  exact Module.finrank_self ℂ
end RNT.V2
