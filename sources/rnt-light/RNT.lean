import RNT.V2

/-!
# RNT

Canonical, green public root for RNT-LIGHT.

The proved implementation remains in the historically stable internal `RNT.V2`
namespace. This facade re-exports that kernel-checked surface as `RNT.*`, so
downstream users can write `import RNT` without depending on an internal version
label.
-/

namespace RNT

export V2 (
  A
  AlgebraLift
  AugCommAlgCat
  B4
  B4Subalgebra
  BinarySectorSpan
  CellResponseTensorPower
  CellState
  CellTensorInvariants
  CellTensorResponseIdeal
  ChosenH3
  CoinvariantRelations
  Cotangent
  RowEquitable
  FinAugCommAlgCat
  ForwardSystem
  Gen
  Infinitesimal
  IsoInvariant
  Jet2
  LaxInvariant
  OrdinaryH
  Occupation
  PermutationEquivariant
  PermutationInvariants
  PresentationQuotient
  Response
  ResponseAlgebra
  ResponseTensorPower
  ReversibleSystem
  StarNode
  WeilLayer
  WeightComponent
  WeightedSeed
  affineResponseSystem
  affineStep
  augmentation
  augmentation_surjective
  b4CommRing
  b4CoordinateEquiv
  b4Finite
  b4Finrank
  binarySector
  binarySectorInvariant
  binarySectorSpan_finrank
  binarySectorSpan_finrank_eleven
  binarySector_complement_pairing
  binaryTop
  cellPermutation
  cellPermutationMonoidHom
  cellOccupation_intertwining
  cellOccupationReducedOperator
  cellResponseTensorPower_finrank
  cellResponseTensorPower_finrank_eleven
  cellTensorAugmentation
  cellTensorCommRing
  cellTensorInvariants_finrank
  cellTensorInvariants_finrank_eleven
  cellTensorPowerFinite
  cellTensorPowerFree
  cellTensorResponseIdeal_cube_ne_bot
  cellTensorResponseIdeal_cube_ne_bot_of_two_le
  coinvariantRelations_not_mul_closed
  certifiedAffineResponseSystem
  chosenH3Equiv
  chosenH3_finrank
  coeff
  coordinateBasis
  coordinateEquiv
  cotangentEquiv
  cotangent_finrank
  energy
  energy_step
  evalJet2
  evalJet2_mixed_symmetry
  exactResponseCarrierSystem
  finrank_responseAlgebra
  fullCanary
  fullCanary_cube
  fullCanary_linear_inverse_fails
  fullCanary_quadratic_inverse
  fullCanary_sq
  fullResponsePermutation
  fullResponsePermutationMonoidHom
  FullResponseTensorInvariants
  GenericOccupation
  fullResponseTensorInvariants_finrank
  genericOccupationFintype
  genericOccupation_card_choose_left
  genericOccupation_card_choose_right
  genericOccupationCoordinates_finrank
  finrank_eq_genericOccupation_of_linearEquiv
  fullResponseTensorInvariants_finrank_eleven
  matrix_perturbed_inverse_formula
  matrix_perturbed_inverse_formula_two_sided
  nilPart
  nilPart_pow_three
  occupationCoordinateEquiv
  occupationConvolution
  occupationFintype
  occupationMulCoeff
  occupationOrbitBasis
  occupationOrbitBasis_eq_orbitSum
  occupationOrbitBasis_mul
  occupationOrbitSum
  occupationOrbitSum_mul
  oneFactorCascade
  oneFactorCascade_eq_zero
  ordinaryH_three_finrank
  perturbed_inverse_formula
  polynomial_aeval_taylor_order_two
  presentationAlgEquiv
  relaxationFlow
  relaxation_iterate_formula
  relaxation_tendsto
  residueEquiv
  responseDegree
  responseDegree_theta
  responseCarrier_dimension_chain_eleven
  responseIdeal
  responseIdeal_isMaximal
  responseIdeal_pow_three_eq_bot
  responseIdeal_sq_ne_bot
  response_layer_cardinalities
  responseTensorPower_finrank
  responseTensorCommRing
  responseTensorPowerFinite
  responseTensorPowerFree
  dense_to_occupation_ratio_gt_ten_thousand
  dense_to_occupation_ratio_gt_ten_thousand_of_ge_eleven
  dense_to_occupation_coordinate_ratio_unbounded
  dense_to_radial_coordinate_ratio_unbounded
  occupation_to_radial_coordinate_ratio_unbounded
  solution_mem_invariants
  rowFiber
  rowFiberSum
  liftAlong
  liftAlongLinear
  lumpedMatrix
  mulVec_liftAlong
  mulVec_liftAlong_iff
  lumped_solve_and_observable
  commutator_solution_defect
  commutator_solution_defect_norm_le
  inverse_solution_defect_norm_le
  nonRowEquitableMatrix_not_rowEquitable
  asymmetricLoadTwo_not_fixed
  starBaseLinearEquiv
  starBaseMatrix
  starBaseMatrix_posDef
  starBaseMatrix_zero
  starCenterScalar
  starClosedCoefficient
  starClosedCoefficient_inverse_equation
  starClosedCoefficient_three_table
  starClosedCoefficient_two_values
  starLoad
  starSolve
  starSolve_load_compliance
  starSolve_spec
  starSolve_unique
  rntWeight
  rntWeight_theta
  rnt_weight_cardinalities
  theta_ne_zero
  theta_sq_eq_zero
  weightCochainComplex
  weightHomology_one_finrank
  weightHomology_two_finrank
  weightHomology_zero_finrank
  weightHomology_three_finrank
  weightHomologyIsoWeightComponent
)

namespace ApproximateCanary

export V2.ApproximateCanary (
  E
  H
  Hlin
  HlinInv
  P
  avg
  b
  e0
  x
  commutator_e0_coords
  commutator_ne_zero
  defect_identity
  load_fixed
  solution_defect_coords
  solution_defect_ne_zero
)

end ApproximateCanary

namespace StarResponse

export V2.StarResponse (
  LiftedStarState
  SameFlipPermOrbit
  StarRadialCoordinates
  StarRadialFiber
  StarRadialState
  closedRadialTensor
  closedRadialTensor_eq_starCompliance
  denseResponseSum
  denseResponseSum_one_cube_eq_zero
  denseResponseSum_pow_zero
  denseResponseSum_two_cube_coordinate
  denseResponseSum_two_cube_ne_zero
  denseResponseSum_zero_cube_eq_zero
  denseStarCompliance
  denseStarCompliance_eq_starCompliance
  invariantStarCompliance
  invariantStarCompliance_eq_starOccupationEvaluator
  invariantStarCompliance_occupation_formula
  invariantStarCompliance_occupation_zero
  invariantStarCompliance_eq_radialLift
  invariantStarCompliance_eq_of_radialState_eq
  distinct_occupations_same_compliance
  distinct_occupations_same_radial
  liftedStarMatrix_not_fixed_by_local_flip
  tensorFlip_liftedStarSolution_one_leaf_not_fixed
  mixed_state_changes_center_compliance
  radialFiber_card_three_two_zero
  liftedStarApply
  liftedStarApply_equivariant
  liftedStarLoad_fixed
  liftedStarMatrix
  liftedStarMatrix_decomposition
  liftedStarMatrix_solution
  liftedStarMatrix_solution_unique
  liftedStarSolution
  liftedStarSolution_center
  liftedStarSolution_fixed
  liftedStarSolution_spec
  liftedStarSolution_unique
  occupationConvolution_starZ_radial_explicit
  occupationConvolution_starZ_radial_finite
  occupationRadialState
  occupationRadialState_surjective
  radialOccupationFiberEquiv
  radialOccupationFiber_card
  occupationEquivRadialFiberSigma
  sum_radialOccupationFiber_card
  sum_radialOccupationFiber_card_eleven
  radial_eq_iff_sameFlipPermOrbit
  radialLift
  radialLift_injective
  starRadialCoordinates_finrank
  starRadialState_card
  starResponse_carrier_dimensions
  starResponse_carrier_dimensions_eleven
  tensorFlip
  tensorFlip_denseResponseSum
  tensorFlip_radialTensor
  tensorFlip_starZInvariant
  orientationThreeCycle
  starCompliance
  starCompliance_zero
  starEdgePerturbation
  starLeafPerturbation
  starOccupationEvaluator
  starSchur
  starSchur_isUnit
  threeCycle_localX_orientation
)

end StarResponse

namespace Oracle

export V2.Oracle (
  A0
  B0
  B1
  B2
  G0
  Mat4
  Vec4
  ExactResponseState
  base_equation
  exactResponseEnergy
  exactResponseEnergy_step
  exactResponseEquilibrium
  exactResponseEquilibriumQ
  exactResponseFlow
  exactResponseFlow_fixed
  exactResponseFlow_iterate
  exactResponseFlow_tendsto
  exactResponseStep_fixed
  exactResponseStep_ne_self
  first_B0_equation
  first_B1_equation
  first_B2_equation
  load
  mixed_B0_B1_equation
  mixed_B0_B2_equation
  mixed_B1_B2_equation
  solution_unique
  x0
  x0_unique
  xB0
  xB0B1
  xB0B1_unique
  xB0B2
  xB0B2_unique
  xB0_unique
  xB1
  xB1B2
  xB1B2_unique
  xB1_unique
  xB2
  xB2_unique
)

end Oracle

end RNT
