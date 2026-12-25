import RNT.V2.Algebra.Model
import Mathlib.LinearAlgebra.BilinearForm.Basic

/-!
# Typed second-order response data

The seven coordinates carry a value, three first directional responses, and
three pairwise mixed responses.  No diagonal Hessian or third derivative is
encoded by this carrier.
-/

namespace RNT.V2

open RNT.Algebra

/-- Seven named response coefficients with an arbitrary coefficient type. -/
abbrev Response (F : Type*) := NilpotentDGBasis → F

/-- First-order directions and independently supplied mixed seed terms. -/
structure WeightedSeed (E : Type*) where
  /-- First response direction carried by `eps1`. -/
  v1 : E
  /-- First response direction carried by `eps2`. -/
  v2 : E
  /-- First response direction carried by `theta`. -/
  vtheta : E
  /-- Supplied mixed seed for the `eps1*eps2` channel. -/
  w12 : E
  /-- Supplied mixed seed for the `eps1*theta` channel. -/
  w1theta : E
  /-- Supplied mixed seed for the `eps2*theta` channel. -/
  w2theta : E

/-- A value together with typed first and symmetric second differential data. -/
structure Jet2 (E F : Type*) [AddCommMonoid E] [Module ℂ E]
    [AddCommMonoid F] [Module ℂ F] where
  /-- Value at the expansion point. -/
  value : F
  /-- Supplied complex-linear first differential. -/
  d1 : E →ₗ[ℂ] F
  /-- Supplied complex-bilinear second differential. -/
  d2 : E →ₗ[ℂ] E →ₗ[ℂ] F
  /-- Symmetry certificate for the supplied second differential. -/
  d2_symm : ∀ u v, d2 u v = d2 v u

variable {E F : Type*} [AddCommMonoid E] [Module ℂ E]
  [AddCommMonoid F] [Module ℂ F]

/-- Extract one response coordinate as a linear map. -/
def responseCoeff (b : NilpotentDGBasis) : Response F →ₗ[ℂ] F where
  toFun r := r b
  map_add' _ _ := rfl
  map_smul' _ _ := rfl

/-- Apply a linear map independently to all seven response coordinates. -/
def responseMap {G : Type*} [AddCommMonoid G] [Module ℂ G]
    (L : F →ₗ[ℂ] G) : Response F →ₗ[ℂ] Response G where
  toFun r b := L (r b)
  map_add' := by
    intro x y
    funext b
    simp
  map_smul' := by
    intro c x
    funext b
    simp

@[simp] theorem responseCoeff_responseMap
    {G : Type*} [AddCommMonoid G] [Module ℂ G]
    (L : F →ₗ[ℂ] G) (r : Response F) (b : NilpotentDGBasis) :
    responseCoeff b (responseMap L r) = L (responseCoeff b r) := rfl

/-- Evaluate supplied two-jet data in all seven response coordinates. -/
def evalJet2 (j : Jet2 E F) (s : WeightedSeed E) : Response F
  | .one => j.value
  | .eps1 => j.d1 s.v1
  | .eps2 => j.d1 s.v2
  | .theta => j.d1 s.vtheta
  | .eps1eps2 => j.d1 s.w12 + j.d2 s.v1 s.v2
  | .eps1theta => j.d1 s.w1theta + j.d2 s.v1 s.vtheta
  | .eps2theta => j.d1 s.w2theta + j.d2 s.v2 s.vtheta

@[simp] theorem evalJet2_one (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .one = j.value := rfl

@[simp] theorem evalJet2_eps1 (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .eps1 = j.d1 s.v1 := rfl

@[simp] theorem evalJet2_eps2 (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .eps2 = j.d1 s.v2 := rfl

@[simp] theorem evalJet2_theta (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .theta = j.d1 s.vtheta := rfl

@[simp] theorem evalJet2_eps1eps2 (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .eps1eps2 = j.d1 s.w12 + j.d2 s.v1 s.v2 := rfl

@[simp] theorem evalJet2_eps1theta (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .eps1theta = j.d1 s.w1theta + j.d2 s.v1 s.vtheta := rfl

@[simp] theorem evalJet2_eps2theta (j : Jet2 E F) (s : WeightedSeed E) :
    evalJet2 j s .eps2theta = j.d1 s.w2theta + j.d2 s.v2 s.vtheta := rfl

/-- The three mixed response channels are symmetric in their first-order directions. -/
theorem evalJet2_mixed_symmetry (j : Jet2 E F) (s : WeightedSeed E) :
    j.d2 s.v1 s.v2 = j.d2 s.v2 s.v1 ∧
    j.d2 s.v1 s.vtheta = j.d2 s.vtheta s.v1 ∧
    j.d2 s.v2 s.vtheta = j.d2 s.vtheta s.v2 := by
  exact ⟨j.d2_symm _ _, j.d2_symm _ _, j.d2_symm _ _⟩

end RNT.V2
