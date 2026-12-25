import RNT.V2.Algebra.Model
import Mathlib.Algebra.Category.FGModuleCat.Basic
import Mathlib.Algebra.Category.ModuleCat.Monoidal.Symmetric
import Mathlib.Algebra.Category.CommAlgCat.Basic
import Mathlib.CategoryTheory.Comma.Over.Basic

/-!
# Finite augmented algebras and the native Mathlib carrier

The V2 categorical surface uses Mathlib's `FGModuleCat ℂ`.  The response
algebra's commutative-ring and finiteness witnesses remain named and local.
-/

noncomputable section

open CategoryTheory

namespace RNT.V2

/-- Augmented commutative complex algebras. -/
abbrev AugCommAlgCat := Over (CommAlgCat.of ℂ ℂ)

/-- The predicate selecting finite-dimensional augmented algebras. -/
def isFiniteAugmented : ObjectProperty AugCommAlgCat :=
  fun A => Module.Finite ℂ A.left

/-- Finite-dimensional augmented commutative complex algebras. -/
abbrev FinAugCommAlgCat := isFiniteAugmented.FullSubcategory

/-- Forget a commutative algebra to its underlying module. -/
def commAlgToModule : CommAlgCat ℂ ⥤ ModuleCat ℂ :=
  forget₂ (CommAlgCat ℂ) (AlgCat ℂ) ⋙ forget₂ (AlgCat ℂ) (ModuleCat ℂ)

/-- Forget the augmentation while retaining the commutative algebra. -/
def augmentedToCommAlg : FinAugCommAlgCat ⥤ CommAlgCat ℂ :=
  isFiniteAugmented.ι ⋙ Over.forget (CommAlgCat.of ℂ ℂ)

/-- The native finite-generated-module carrier. -/
def forgetToFGModule : FinAugCommAlgCat ⥤ FGModuleCat ℂ where
  obj A := ⟨commAlgToModule.obj (augmentedToCommAlg.obj A), A.property⟩
  map f := commAlgToModule.map (augmentedToCommAlg.map f)
  map_id _ := rfl
  map_comp _ _ := rfl

/-- Public name for lifting a finite augmented algebra to its vector carrier. -/
def AlgebraLift : FinAugCommAlgCat ⥤ FGModuleCat ℂ :=
  forgetToFGModule

/-- The response algebra as a Mathlib commutative algebra object. -/
def responseCommAlg : CommAlgCat ℂ := by
  letI : CommRing ResponseAlgebra := responseAlgebraCommRing
  exact CommAlgCat.of ℂ ResponseAlgebra

/-- The response algebra equipped with its augmentation. -/
def responseAugmented : AugCommAlgCat := by
  letI : CommRing ResponseAlgebra := responseAlgebraCommRing
  exact Over.mk (CommAlgCat.ofHom augmentation)

/-- The response algebra as a finite augmented commutative algebra. -/
def responseObject : FinAugCommAlgCat := by
  refine ⟨responseAugmented, ?_⟩
  exact responseAlgebraFinite

/-- The native symmetric-monoidal vector carrier of the response algebra. -/
def responseVector : FGModuleCat ℂ :=
  AlgebraLift.obj responseObject

end RNT.V2
