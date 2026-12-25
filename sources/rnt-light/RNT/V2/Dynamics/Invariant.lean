import RNT.V2.Algebra.FiniteAugmented
import Mathlib.CategoryTheory.Whiskering
import Mathlib.Dynamics.Flow

/-!
# Forward and reversible invariant contracts

A forward flow transports an observable by a natural transformation.  The
stronger reversible contract uses a natural isomorphism and is only available
for group-valued time.
-/

noncomputable section

open CategoryTheory

namespace RNT.V2

universe u1 u2 u3 v3

/-- The time-`t` endofunctor induced by a flow on a discrete state category. -/
def evolution {τ : Type u1} [TopologicalSpace τ] [AddMonoid τ] [ContinuousAdd τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X) (t : τ) :
    Discrete X ⥤ Discrete X :=
  Discrete.functor (fun x => ⟨F t x⟩)

/-- Evolution at zero is naturally isomorphic to the identity. -/
def evolutionZeroIso {τ : Type u1} [TopologicalSpace τ] [AddMonoid τ] [ContinuousAdd τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X) :
    evolution F 0 ≅ (𝟭 (Discrete X) : Discrete X ⥤ Discrete X) :=
  Discrete.natIso (fun x => eqToIso (by
    apply Discrete.ext
    exact F.map_zero_apply x.as))

/-- Evolution respects addition of forward times. -/
def evolutionAddIso {τ : Type u1} [TopologicalSpace τ] [AddMonoid τ] [ContinuousAdd τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X) (s t : τ) :
    evolution F (s + t) ≅ evolution F t ⋙ evolution F s :=
  Discrete.natIso (fun x => eqToIso (by
    apply Discrete.ext
    exact F.map_add s t x.as))

/-- A forward invariant, with coherent noninvertible transport. -/
structure LaxInvariant {τ : Type u1} [TopologicalSpace τ] [AddMonoid τ] [ContinuousAdd τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X)
    (C : Type u3) [Category.{v3} C] where
  /-- Observable functor on the discrete state category. -/
  I : Discrete X ⥤ C
  /-- Forward transport from a time-evolved observable to the observable. -/
  transport : ∀ t, evolution F t ⋙ I ⟶ I
  /-- Compatibility of transport with zero time. -/
  transport_zero : transport 0 =
    (isoWhiskerRight (evolutionZeroIso F) I).hom ≫ (Functor.leftUnitor I).hom
  /-- Compatibility of transport with addition of forward times. -/
  transport_add : ∀ s t, transport (s + t) =
    (isoWhiskerRight (evolutionAddIso F s t) I).hom ≫
      (Functor.associator (evolution F t) (evolution F s) I).hom ≫
      whiskerLeft (evolution F t) (transport s) ≫ transport t

/-- A reversible invariant, with coherent invertible transport over group-valued time. -/
structure IsoInvariant {τ : Type u1} [TopologicalSpace τ] [AddCommGroup τ]
    [IsTopologicalAddGroup τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X)
    (C : Type u3) [Category.{v3} C] where
  /-- Observable functor on the discrete state category. -/
  I : Discrete X ⥤ C
  /-- Invertible transport for each group-valued time. -/
  transport : ∀ t, evolution F t ⋙ I ≅ I
  /-- Compatibility of invertible transport with zero time. -/
  transport_zero : transport 0 =
    isoWhiskerRight (evolutionZeroIso F) I ≪≫ Functor.leftUnitor I
  /-- Compatibility of invertible transport with addition of times. -/
  transport_add : ∀ s t, transport (s + t) =
    isoWhiskerRight (evolutionAddIso F s t) I ≪≫
      Functor.associator (evolution F t) (evolution F s) I ≪≫
      isoWhiskerLeft (evolution F t) (transport s) ≪≫ transport t

/-- Every isomorphism-valued invariant has an underlying lax invariant. -/
def IsoInvariant.toLax {τ : Type u1} [TopologicalSpace τ] [AddCommGroup τ]
    [IsTopologicalAddGroup τ]
    {X : Type u2} [TopologicalSpace X] {F : Flow τ X}
    {C : Type u3} [Category.{v3} C] (J : IsoInvariant F C) : LaxInvariant F C where
  I := J.I
  transport t := (J.transport t).hom
  transport_zero := congrArg Iso.hom J.transport_zero
  transport_add s t := congrArg Iso.hom (J.transport_add s t)

/-- A forward-time system. No invertibility of a time slice is assumed. -/
structure ForwardSystem (τ : Type u1) [TopologicalSpace τ] [AddMonoid τ] [ContinuousAdd τ]
    (X : Type u2) [TopologicalSpace X] (C : Type u3) [Category.{v3} C] where
  /-- Forward flow on the state space. -/
  flow : Flow τ X
  /-- Coherent lax invariant carried by the flow. -/
  invariant : LaxInvariant flow C

/-- A group-time system, whose time slices are homeomorphisms. -/
structure ReversibleSystem (τ : Type u1) [TopologicalSpace τ] [AddCommGroup τ]
    [IsTopologicalAddGroup τ] (X : Type u2) [TopologicalSpace X]
    (C : Type u3) [Category.{v3} C] where
  /-- Reversible group-time flow on the state space. -/
  flow : Flow τ X
  /-- Coherent isomorphism-valued invariant carried by the flow. -/
  invariant : IsoInvariant flow C

/-- A time slice of a reversible system as a homeomorphism. -/
def ReversibleSystem.timeHomeomorph {τ : Type u1} [TopologicalSpace τ] [AddCommGroup τ]
    [IsTopologicalAddGroup τ] {X : Type u2} [TopologicalSpace X]
    {C : Type u3} [Category.{v3} C] (S : ReversibleSystem τ X C) (t : τ) : X ≃ₜ X :=
  S.flow.toHomeomorph t

/-- Forget reversibility while preserving the forward system. -/
def ReversibleSystem.toForward {τ : Type u1} [TopologicalSpace τ] [AddCommGroup τ]
    [IsTopologicalAddGroup τ] {X : Type u2} [TopologicalSpace X]
    {C : Type u3} [Category.{v3} C] (S : ReversibleSystem τ X C) : ForwardSystem τ X C where
  flow := S.flow
  invariant := S.invariant.toLax

/-- A constant observable functor. -/
def constantFunctor {X : Type u2} {C : Type u3} [Category.{v3} C] (A : C) :
    Discrete X ⥤ C :=
  Discrete.functor (fun _ => A)

lemma constantFunctor_map {X : Type u2} {C : Type u3} [Category.{v3} C] (A : C)
    {i j : Discrete X} (f : i ⟶ j) : (constantFunctor A).map f = 𝟙 A := by
  have hij : i = j := Discrete.ext (Discrete.eq_of_hom f)
  subst j
  exact Discrete.functor_map (fun _ : X => A) f

/-- Every constant observable has canonical coherent forward transport. -/
def constantLaxInvariant {τ : Type u1} [TopologicalSpace τ] [AddMonoid τ] [ContinuousAdd τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X)
    {C : Type u3} [Category.{v3} C] (A : C) : LaxInvariant F C where
  I := constantFunctor A
  transport := fun _ => Discrete.natTrans (fun _ => 𝟙 A)
  transport_zero := by
    ext x
    simp [constantFunctor, evolutionZeroIso]
    change 𝟙 A = (constantFunctor A).map _
    rw [constantFunctor_map]
  transport_add := by
    intro s t
    ext x
    simp [constantFunctor, evolutionAddIso]
    change 𝟙 A = (constantFunctor A).map _
    rw [constantFunctor_map]

/-- Every constant observable also has canonical coherent invertible transport. -/
def constantIsoInvariant {τ : Type u1} [TopologicalSpace τ] [AddCommGroup τ]
    [IsTopologicalAddGroup τ]
    {X : Type u2} [TopologicalSpace X] (F : Flow τ X)
    {C : Type u3} [Category.{v3} C] (A : C) : IsoInvariant F C where
  I := constantFunctor A
  transport := fun _ => Discrete.natIso (fun _ => Iso.refl A)
  transport_zero := by
    ext x
    simp [constantFunctor, evolutionZeroIso]
    change 𝟙 A = (constantFunctor A).map _
    rw [constantFunctor_map]
  transport_add := by
    intro s t
    ext x
    simp [constantFunctor, evolutionAddIso]
    change 𝟙 A = (constantFunctor A).map _
    rw [constantFunctor_map]

end RNT.V2
