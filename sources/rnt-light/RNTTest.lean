import RNT
import RNTTest.PublicSurface
import RNTTest.V2.Axioms

namespace RNTKernelTest

open RNT.Algebra
open RNT.Algebra.BasisAlgebra

example : Fintype.card NilpotentDGBasis = 7 :=
  basis_cardinality

example :
    mul (basis .eps1) (basis .eps1) = zero :=
  eps1_sq_is_zero

example :
    mul (mul (basis .eps1) (basis .eps2)) (basis .theta) = zero :=
  eps1eps2theta_is_zero

end RNTKernelTest

namespace RNTV2Test

open RNT

example : Module.finrank ℂ ResponseAlgebra = 7 :=
  finrank_responseAlgebra

#check RNT.ResponseAlgebra
#check RNT.finrank_responseAlgebra

example : Module.finrank ℂ Cotangent = 3 :=
  cotangent_finrank

#check responseIdeal_isMaximal

example : Module.finrank ℂ ChosenH3 = 1 :=
  chosenH3_finrank

example : Module.finrank ℂ (weightCochainComplex.homology 3) = 2 :=
  weightHomology_three_finrank

noncomputable example : PresentationQuotient ≃ₐ[ℂ] ResponseAlgebra :=
  presentationAlgEquiv

example (n : ℕ) : Module.finrank ℂ (ResponseTensorPower n) = 7 ^ n :=
  responseTensorPower_finrank n

example : (1 + fullCanary) * (1 - fullCanary) ≠ 1 :=
  fullCanary_linear_inverse_fails

example :
    (1 + fullCanary) * (1 - fullCanary + fullCanary ^ 2) = 1 :=
  fullCanary_quadratic_inverse

#check matrix_perturbed_inverse_formula
#check matrix_perturbed_inverse_formula_two_sided
#check polynomial_aeval_taylor_order_two
#check evalJet2_mixed_symmetry
#check AlgebraLift
#check affineResponseSystem
#check relaxation_iterate_formula
#check energy_step
#check relaxation_tendsto
#check Oracle.base_equation
#check Oracle.mixed_B0_B1_equation
#check Oracle.exactResponseFlow_iterate
#check Oracle.exactResponseEnergy_step
#check Oracle.exactResponseFlow_tendsto
#check exactResponseCarrierSystem
#check oneFactorCascade_eq_zero

end RNTV2Test
