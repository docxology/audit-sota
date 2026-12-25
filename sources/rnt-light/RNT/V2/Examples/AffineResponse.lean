import RNT.V2.Algebra.FiniteAugmented
import RNT.V2.Dynamics.AffineRelaxation

/-!
# Response carrier attached to affine relaxation

This is a deliberately modest categorical bridge: the dynamics is nontrivial,
while the first public invariant is the constant finite response carrier.
-/

noncomputable section

open CategoryTheory

namespace RNT.V2

universe u

/-- The algebra-valued and native-vector-valued constant observables agree. -/
def responseUnderlyingIso {X : Type u} :
    constantFunctor (X := X) responseObject ⋙ AlgebraLift ≅
      constantFunctor (X := X) responseVector :=
  Discrete.natIso (fun _ => Iso.refl _)

/-- The native vector carrier as a coherent forward invariant. -/
def affineResponseInvariant (xHat : ℝ) :
    LaxInvariant (relaxationFlow xHat) (FGModuleCat ℂ) :=
  constantLaxInvariant (relaxationFlow xHat) responseVector

/-- The augmented algebra carrier as a coherent forward invariant. -/
def affineResponseAlgebraInvariant (xHat : ℝ) :
    LaxInvariant (relaxationFlow xHat) FinAugCommAlgCat :=
  constantLaxInvariant (relaxationFlow xHat) responseObject

/-- A nontrivial forward flow carrying the native response object. -/
def affineResponseSystem (xHat : ℝ) : ForwardSystem ℕ ℝ (FGModuleCat ℂ) where
  flow := relaxationFlow xHat
  invariant := affineResponseInvariant xHat

/-- The same forward flow carrying the augmented algebra object. -/
def affineResponseAlgebraSystem (xHat : ℝ) : ForwardSystem ℕ ℝ FinAugCommAlgCat where
  flow := relaxationFlow xHat
  invariant := affineResponseAlgebraInvariant xHat

end RNT.V2
