import RNT.V2.Algebra.Model
import Mathlib.LinearAlgebra.TensorPower.Basic
import Mathlib.LinearAlgebra.Dimension.Constructions

/-!
# Genuine tensor powers

`ResponseTensorPower n` is Mathlib's `PiTensorProduct`-based `TensorPower`, not
a coordinate-array surrogate.  Its dimension theorem is therefore a statement
about the native compositional carrier.
-/

noncomputable section

open scoped TensorProduct

namespace RNT.V2

local instance tensorPowerFreeResponse : Module.Free ℂ ResponseAlgebra :=
  Module.Free.of_equiv coordinateEquiv.symm

/-- The actual Mathlib `n`-fold tensor product of the response algebra. -/
abbrev ResponseTensorPower (n : ℕ) := TensorPower ℂ n ResponseAlgebra

/-- Named freeness witness for every tensor power. -/
theorem responseTensorPowerFree : ∀ n, Module.Free ℂ (ResponseTensorPower n)
  | 0 => Module.Free.of_equiv
      (PiTensorProduct.isEmptyEquiv (Fin 0) (R := ℂ)
        (s := fun _ => ResponseAlgebra)).symm
  | n + 1 => by
      letI : Module.Free ℂ (ResponseTensorPower n) := responseTensorPowerFree n
      letI : Module.Free ℂ (ResponseTensorPower 1) := Module.Free.of_equiv
        (PiTensorProduct.subsingletonEquiv
          (R := ℂ) (M := ResponseAlgebra) (0 : Fin 1)).symm
      exact Module.Free.of_equiv
        (TensorPower.mulEquiv
          (R := ℂ) (M := ResponseAlgebra) (n := n) (m := 1))

local instance tensorPowerFree (n : ℕ) :
    Module.Free ℂ (ResponseTensorPower n) := responseTensorPowerFree n

/-- The native tensor carrier has complex dimension `7^n`. -/
theorem responseTensorPower_finrank (n : ℕ) :
    Module.finrank ℂ (ResponseTensorPower n) = 7 ^ n := by
  induction n with
  | zero =>
      rw [LinearEquiv.finrank_eq
        (PiTensorProduct.isEmptyEquiv (Fin 0) (R := ℂ)
          (s := fun _ => ResponseAlgebra))]
      simp
  | succ n ih =>
      rw [← LinearEquiv.finrank_eq
        (TensorPower.mulEquiv
          (R := ℂ) (M := ResponseAlgebra) (n := n) (m := 1))]
      rw [Module.finrank_tensorProduct, ih]
      rw [LinearEquiv.finrank_eq
        (PiTensorProduct.subsingletonEquiv
          (R := ℂ) (M := ResponseAlgebra) (0 : Fin 1))]
      rw [finrank_responseAlgebra]
      simp [pow_succ]

end RNT.V2
