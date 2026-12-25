import RNT.V2

/-!
# Kernel axiom regression gate

Every load-bearing public endpoint is pinned to the permitted Lean/Mathlib
axiom surface.  A new project axiom, proof hole, or stronger classical
dependency changes one of these messages and fails compilation.
-/

/-- info: 'RNT.V2.presentationAlgEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.presentationAlgEquiv

/-- info: 'RNT.V2.finrank_responseAlgebra' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.finrank_responseAlgebra

/-- info: 'RNT.V2.residueEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.residueEquiv

/-- info: 'RNT.V2.responseIdeal_pow_three_eq_bot' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseIdeal_pow_three_eq_bot

/-- info: 'RNT.V2.responseIdeal_sq_ne_bot' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseIdeal_sq_ne_bot

/-- info: 'RNT.V2.responseIdeal_isMaximal' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseIdeal_isMaximal

/-- info: 'RNT.V2.cotangent_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cotangent_finrank

/-- info: 'RNT.V2.weightHomology_three_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.weightHomology_three_finrank

/-- info: 'RNT.V2.response_layer_cardinalities' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.response_layer_cardinalities

/-- info: 'RNT.V2.rnt_weight_cardinalities' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.rnt_weight_cardinalities

/-- info: 'RNT.V2.weightHomologyIsoWeightComponent' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.weightHomologyIsoWeightComponent

/-- info: 'RNT.V2.ordinaryH_three_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ordinaryH_three_finrank

/-- info: 'RNT.V2.chosenH3_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.chosenH3_finrank

/-- info: 'RNT.V2.matrix_perturbed_inverse_formula_two_sided' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.matrix_perturbed_inverse_formula_two_sided

/-- info: 'RNT.V2.fullCanary_linear_inverse_fails' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullCanary_linear_inverse_fails

/-- info: 'RNT.V2.fullCanary_sq' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullCanary_sq

/-- info: 'RNT.V2.fullCanary_cube' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullCanary_cube

/-- info: 'RNT.V2.fullCanary_quadratic_inverse' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullCanary_quadratic_inverse

/-- info: 'RNT.V2.theta_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.theta_ne_zero

/-- info: 'RNT.V2.theta_sq_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.theta_sq_eq_zero

/-- info: 'RNT.V2.oneFactorCascade_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.oneFactorCascade_eq_zero

/-- info: 'RNT.V2.polynomial_aeval_taylor_order_two' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.polynomial_aeval_taylor_order_two

/-- info: 'RNT.V2.Jet2' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Jet2

/-- info: 'RNT.V2.evalJet2' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.evalJet2

/-- info: 'RNT.V2.responseTensorPower_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseTensorPower_finrank

/-- info: 'RNT.V2.AlgebraLift' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.AlgebraLift

/-- info: 'RNT.V2.relaxation_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.relaxation_tendsto

/-- info: 'RNT.V2.Oracle.base_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.base_equation

/-- info: 'RNT.V2.Oracle.exactResponseEquilibriumQ' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseEquilibriumQ

/-- info: 'RNT.V2.Oracle.first_B0_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.first_B0_equation

/-- info: 'RNT.V2.Oracle.first_B1_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.first_B1_equation

/-- info: 'RNT.V2.Oracle.first_B2_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.first_B2_equation

/-- info: 'RNT.V2.Oracle.mixed_B0_B1_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.mixed_B0_B1_equation

/-- info: 'RNT.V2.Oracle.mixed_B0_B2_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.mixed_B0_B2_equation

/-- info: 'RNT.V2.Oracle.mixed_B1_B2_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.mixed_B1_B2_equation

/-- info: 'RNT.V2.Oracle.x0_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.x0_unique

/-- info: 'RNT.V2.Oracle.xB0_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB0_unique

/-- info: 'RNT.V2.Oracle.xB1_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB1_unique

/-- info: 'RNT.V2.Oracle.xB2_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB2_unique

/-- info: 'RNT.V2.Oracle.xB0B1_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB0B1_unique

/-- info: 'RNT.V2.Oracle.xB0B2_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB0B2_unique

/-- info: 'RNT.V2.Oracle.xB1B2_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB1B2_unique

/-- info: 'RNT.V2.Oracle.exactResponseStep_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseStep_fixed

/-- info: 'RNT.V2.Oracle.exactResponseStep_ne_self' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseStep_ne_self

/-- info: 'RNT.V2.Oracle.exactResponseFlow_iterate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseFlow_iterate

/-- info: 'RNT.V2.Oracle.exactResponseFlow_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseFlow_fixed

/-- info: 'RNT.V2.Oracle.exactResponseEnergy_step' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseEnergy_step

/-- info: 'RNT.V2.Oracle.exactResponseFlow_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseFlow_tendsto

/-- info: 'RNT.V2.exactResponseCarrierSystem' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.exactResponseCarrierSystem

/-! ## Permutation-symmetric response compression -/

/-- info: 'RNT.V2.b4Finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.b4Finrank

/-- info: 'RNT.V2.cellResponseTensorPower_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellResponseTensorPower_finrank

/-- info: 'RNT.V2.cellPermutationMonoidHom' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellPermutationMonoidHom

/-- info: 'RNT.V2.occupationCoordinateEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationCoordinateEquiv

/-- info: 'RNT.V2.cellTensorInvariants_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorInvariants_finrank

/-- info: 'RNT.V2.occupationOrbitBasis_eq_orbitSum' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationOrbitBasis_eq_orbitSum

/-- info: 'RNT.V2.occupationOrbitBasis_mul' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationOrbitBasis_mul

/-- info: 'RNT.V2.orbitCanaryX_sq' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.orbitCanaryX_sq

/-- info: 'RNT.V2.binarySectorSpan_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.binarySectorSpan_finrank

/-- info: 'RNT.V2.binarySector_complement_pairing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.binarySector_complement_pairing

/-- info: 'RNT.V2.cellTensorResponseIdeal_cube_ne_bot_of_two_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorResponseIdeal_cube_ne_bot_of_two_le

/-- info: 'RNT.V2.tensorOrbitEquivalent_not_mul_congr' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.tensorOrbitEquivalent_not_mul_congr

/-- info: 'RNT.V2.coinvariantRelations_not_mul_closed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.coinvariantRelations_not_mul_closed

/-- info: 'RNT.V2.fullResponseTensorInvariants_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullResponseTensorInvariants_finrank

/-- info: 'RNT.V2.responseCarrier_dimension_chain_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseCarrier_dimension_chain_eleven

/-- info: 'RNT.V2.dense_to_occupation_ratio_gt_ten_thousand' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.dense_to_occupation_ratio_gt_ten_thousand

/-! ## Equivariant star compliance -/

/-- info: 'RNT.V2.cellOccupation_intertwining' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellOccupation_intertwining

/-- info: 'RNT.V2.occupationCoordinate_mul' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationCoordinate_mul

/-- info: 'RNT.V2.starBaseMatrix_posDef' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starBaseMatrix_posDef

/-- info: 'RNT.V2.starBaseLinearEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starBaseLinearEquiv

/-- info: 'RNT.V2.starSolve_spec' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starSolve_spec

/-- info: 'RNT.V2.starSolve_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starSolve_unique

/-- info: 'RNT.V2.StarResponse.liftedStarMatrix_decomposition' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarMatrix_decomposition

/-- info: 'RNT.V2.StarResponse.liftedStarMatrix_solution_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarMatrix_solution_unique

/-- info: 'RNT.V2.StarResponse.liftedStarApply_equivariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarApply_equivariant

/-- info: 'RNT.V2.StarResponse.liftedStarSolution_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarSolution_fixed

/-- info: 'RNT.V2.StarResponse.denseResponseSum_pow_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseResponseSum_pow_zero

/-- info: 'RNT.V2.StarResponse.denseStarCompliance_eq_starCompliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseStarCompliance_eq_starCompliance

/-- info: 'RNT.V2.StarResponse.denseResponseSum_zero_cube_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseResponseSum_zero_cube_eq_zero

/-- info: 'RNT.V2.StarResponse.denseResponseSum_one_cube_eq_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseResponseSum_one_cube_eq_zero

/-- info: 'RNT.V2.StarResponse.denseResponseSum_two_cube_coordinate' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseResponseSum_two_cube_coordinate

/-- info: 'RNT.V2.StarResponse.denseResponseSum_two_cube_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseResponseSum_two_cube_ne_zero

/-- info: 'RNT.V2.starClosedCoefficient_inverse_equation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starClosedCoefficient_inverse_equation

/-- info: 'RNT.V2.starClosedCoefficient_two_values' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starClosedCoefficient_two_values

/-- info: 'RNT.V2.starClosedCoefficient_three_table' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starClosedCoefficient_three_table

/-- info: 'RNT.V2.StarResponse.occupationConvolution_starZ_radial_explicit' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.occupationConvolution_starZ_radial_explicit

/-- info: 'RNT.V2.StarResponse.invariantStarCompliance_eq_starOccupationEvaluator' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.invariantStarCompliance_eq_starOccupationEvaluator

/-- info: 'RNT.V2.StarResponse.invariantStarCompliance_occupation_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.invariantStarCompliance_occupation_zero

/-- info: 'RNT.V2.StarResponse.threeCycle_localX_orientation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.threeCycle_localX_orientation

/-! ## Exact radial quotient and all-degree growth -/

/-- info: 'RNT.V2.solution_mem_invariants' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.solution_mem_invariants

/-- info: 'RNT.V2.mulVec_liftAlong' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.mulVec_liftAlong

/-- info: 'RNT.V2.lumped_solve_and_observable' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.lumped_solve_and_observable

/-- info: 'RNT.V2.commutator_solution_defect_norm_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.commutator_solution_defect_norm_le

/-- info: 'RNT.V2.dense_to_occupation_ratio_gt_ten_thousand_of_ge_eleven' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.dense_to_occupation_ratio_gt_ten_thousand_of_ge_eleven

/-- info: 'RNT.V2.dense_to_occupation_coordinate_ratio_unbounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.dense_to_occupation_coordinate_ratio_unbounded

/-- info: 'RNT.V2.dense_to_radial_coordinate_ratio_unbounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.dense_to_radial_coordinate_ratio_unbounded

/-- info: 'RNT.V2.occupation_to_radial_coordinate_ratio_unbounded' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupation_to_radial_coordinate_ratio_unbounded

/-- info: 'RNT.V2.StarResponse.starRadialState_card' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starRadialState_card

/-- info: 'RNT.V2.StarResponse.radialOccupationFiberEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.radialOccupationFiberEquiv

/-- info: 'RNT.V2.StarResponse.radialOccupationFiber_card' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.radialOccupationFiber_card

/-- info: 'RNT.V2.StarResponse.radial_eq_iff_sameFlipPermOrbit' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.radial_eq_iff_sameFlipPermOrbit

/-- info: 'RNT.V2.StarResponse.tensorFlip_starZInvariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.tensorFlip_starZInvariant

/-- info: 'RNT.V2.StarResponse.invariantStarCompliance_eq_radialLift' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.invariantStarCompliance_eq_radialLift

/-- info: 'RNT.V2.StarResponse.occupationConvolution_starZ_radial_finite' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.occupationConvolution_starZ_radial_finite

/-- info: 'RNT.V2.StarResponse.starResponse_carrier_dimensions' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starResponse_carrier_dimensions

/-! ## Complete public radial/reduction surface -/

/-- info: 'RNT.V2.GenericOccupation' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.GenericOccupation

/-- info: 'RNT.V2.genericOccupationFintype' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.genericOccupationFintype

/-- info: 'RNT.V2.genericOccupation_card_choose_left' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.genericOccupation_card_choose_left

/-- info: 'RNT.V2.genericOccupation_card_choose_right' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.genericOccupation_card_choose_right

/-- info: 'RNT.V2.genericOccupationCoordinates_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.genericOccupationCoordinates_finrank

/-- info: 'RNT.V2.finrank_eq_genericOccupation_of_linearEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.finrank_eq_genericOccupation_of_linearEquiv

/-- info: 'RNT.V2.RowEquitable' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.RowEquitable

/-- info: 'RNT.V2.rowFiber' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.rowFiber

/-- info: 'RNT.V2.rowFiberSum' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.rowFiberSum

/-- info: 'RNT.V2.liftAlong' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.liftAlong

/-- info: 'RNT.V2.liftAlongLinear' depends on axioms: [Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.liftAlongLinear

/-- info: 'RNT.V2.lumpedMatrix' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.lumpedMatrix

/-- info: 'RNT.V2.mulVec_liftAlong_iff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.mulVec_liftAlong_iff

/-- info: 'RNT.V2.commutator_solution_defect' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.commutator_solution_defect

/-- info: 'RNT.V2.inverse_solution_defect_norm_le' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.inverse_solution_defect_norm_le

/-- info: 'RNT.V2.nonRowEquitableMatrix_not_rowEquitable' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.nonRowEquitableMatrix_not_rowEquitable

/-- info: 'RNT.V2.asymmetricLoadTwo_not_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.asymmetricLoadTwo_not_fixed

/-- info: 'RNT.V2.StarResponse.SameFlipPermOrbit' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.SameFlipPermOrbit

/-- info: 'RNT.V2.StarResponse.StarRadialCoordinates' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.StarRadialCoordinates

/-- info: 'RNT.V2.StarResponse.StarRadialFiber' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.StarRadialFiber

/-- info: 'RNT.V2.StarResponse.starRadialCoordinates_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starRadialCoordinates_finrank

/-- info: 'RNT.V2.StarResponse.occupationEquivRadialFiberSigma' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.occupationEquivRadialFiberSigma

/-- info: 'RNT.V2.StarResponse.sum_radialOccupationFiber_card' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.sum_radialOccupationFiber_card

/-- info: 'RNT.V2.StarResponse.sum_radialOccupationFiber_card_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.sum_radialOccupationFiber_card_eleven

/-- info: 'RNT.V2.StarResponse.tensorFlip' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.tensorFlip

/-- info: 'RNT.V2.StarResponse.tensorFlip_denseResponseSum' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.tensorFlip_denseResponseSum

/-- info: 'RNT.V2.StarResponse.tensorFlip_radialTensor' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.tensorFlip_radialTensor

/-- info: 'RNT.V2.StarResponse.invariantStarCompliance_eq_of_radialState_eq' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.invariantStarCompliance_eq_of_radialState_eq

/-- info: 'RNT.V2.StarResponse.occupationRadialState' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.occupationRadialState

/-- info: 'RNT.V2.StarResponse.occupationRadialState_surjective' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.occupationRadialState_surjective

/-- info: 'RNT.V2.StarResponse.radialLift' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.radialLift

/-- info: 'RNT.V2.StarResponse.radialLift_injective' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.radialLift_injective

/-- info: 'RNT.V2.StarResponse.starResponse_carrier_dimensions_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starResponse_carrier_dimensions_eleven

/-- info: 'RNT.V2.StarResponse.radialFiber_card_three_two_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.radialFiber_card_three_two_zero

/-- info: 'RNT.V2.StarResponse.distinct_occupations_same_radial' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.distinct_occupations_same_radial

/-- info: 'RNT.V2.StarResponse.distinct_occupations_same_compliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.distinct_occupations_same_compliance

/-- info: 'RNT.V2.StarResponse.mixed_state_changes_center_compliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.mixed_state_changes_center_compliance

/-- info: 'RNT.V2.StarResponse.liftedStarMatrix_not_fixed_by_local_flip' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarMatrix_not_fixed_by_local_flip

/-! ## Exhaustive public facade axiom fence -/

/-- info: 'RNT.V2.A' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.A

/-- info: 'RNT.V2.AugCommAlgCat' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.AugCommAlgCat

/-- info: 'RNT.V2.B4' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.B4

/-- info: 'RNT.V2.B4Subalgebra' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.B4Subalgebra

/-- info: 'RNT.V2.BinarySectorSpan' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.BinarySectorSpan

/-- info: 'RNT.V2.CellResponseTensorPower' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.CellResponseTensorPower

/-- info: 'RNT.V2.CellState' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.CellState

/-- info: 'RNT.V2.CellTensorInvariants' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.CellTensorInvariants

/-- info: 'RNT.V2.CellTensorResponseIdeal' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.CellTensorResponseIdeal

/-- info: 'RNT.V2.ChosenH3' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ChosenH3

/-- info: 'RNT.V2.CoinvariantRelations' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.CoinvariantRelations

/-- info: 'RNT.V2.Cotangent' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Cotangent

/-- info: 'RNT.V2.FinAugCommAlgCat' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.FinAugCommAlgCat

/-- info: 'RNT.V2.ForwardSystem' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ForwardSystem

/-- info: 'RNT.V2.Gen' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.Gen

/-- info: 'RNT.V2.Infinitesimal' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Infinitesimal

/-- info: 'RNT.V2.IsoInvariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.IsoInvariant

/-- info: 'RNT.V2.LaxInvariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.LaxInvariant

/-- info: 'RNT.V2.OrdinaryH' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.OrdinaryH

/-- info: 'RNT.V2.Occupation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Occupation

/-- info: 'RNT.V2.PermutationEquivariant' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.PermutationEquivariant

/-- info: 'RNT.V2.PermutationInvariants' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.PermutationInvariants

/-- info: 'RNT.V2.PresentationQuotient' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.PresentationQuotient

/-- info: 'RNT.V2.Response' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.Response

/-- info: 'RNT.V2.ResponseAlgebra' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ResponseAlgebra

/-- info: 'RNT.V2.ResponseTensorPower' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ResponseTensorPower

/-- info: 'RNT.V2.ReversibleSystem' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ReversibleSystem

/-- info: 'RNT.V2.StarNode' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.StarNode

/-- info: 'RNT.V2.WeilLayer' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.WeilLayer

/-- info: 'RNT.V2.WeightComponent' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.WeightComponent

/-- info: 'RNT.V2.WeightedSeed' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.WeightedSeed

/-- info: 'RNT.V2.affineResponseSystem' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.affineResponseSystem

/-- info: 'RNT.V2.affineStep' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.affineStep

/-- info: 'RNT.V2.augmentation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.augmentation

/-- info: 'RNT.V2.augmentation_surjective' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.augmentation_surjective

/-- info: 'RNT.V2.b4CommRing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.b4CommRing

/-- info: 'RNT.V2.b4CoordinateEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.b4CoordinateEquiv

/-- info: 'RNT.V2.b4Finite' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.b4Finite

/-- info: 'RNT.V2.binarySector' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.binarySector

/-- info: 'RNT.V2.binarySectorInvariant' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.binarySectorInvariant

/-- info: 'RNT.V2.binarySectorSpan_finrank_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.binarySectorSpan_finrank_eleven

/-- info: 'RNT.V2.binaryTop' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.binaryTop

/-- info: 'RNT.V2.cellPermutation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellPermutation

/-- info: 'RNT.V2.cellOccupationReducedOperator' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellOccupationReducedOperator

/-- info: 'RNT.V2.cellResponseTensorPower_finrank_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellResponseTensorPower_finrank_eleven

/-- info: 'RNT.V2.cellTensorAugmentation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorAugmentation

/-- info: 'RNT.V2.cellTensorCommRing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorCommRing

/-- info: 'RNT.V2.cellTensorInvariants_finrank_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorInvariants_finrank_eleven

/-- info: 'RNT.V2.cellTensorPowerFinite' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorPowerFinite

/-- info: 'RNT.V2.cellTensorPowerFree' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorPowerFree

/-- info: 'RNT.V2.cellTensorResponseIdeal_cube_ne_bot' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cellTensorResponseIdeal_cube_ne_bot

/-- info: 'RNT.V2.certifiedAffineResponseSystem' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.certifiedAffineResponseSystem

/-- info: 'RNT.V2.chosenH3Equiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.chosenH3Equiv

/-- info: 'RNT.V2.coeff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.coeff

/-- info: 'RNT.V2.coordinateBasis' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.coordinateBasis

/-- info: 'RNT.V2.coordinateEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.coordinateEquiv

/-- info: 'RNT.V2.cotangentEquiv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.cotangentEquiv

/-- info: 'RNT.V2.energy' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.energy

/-- info: 'RNT.V2.energy_step' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.energy_step

/-- info: 'RNT.V2.evalJet2_mixed_symmetry' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.evalJet2_mixed_symmetry

/-- info: 'RNT.V2.fullCanary' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullCanary

/-- info: 'RNT.V2.fullResponsePermutation' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullResponsePermutation

/-- info: 'RNT.V2.fullResponsePermutationMonoidHom' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullResponsePermutationMonoidHom

/-- info: 'RNT.V2.FullResponseTensorInvariants' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.FullResponseTensorInvariants

/-- info: 'RNT.V2.fullResponseTensorInvariants_finrank_eleven' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.fullResponseTensorInvariants_finrank_eleven

/-- info: 'RNT.V2.matrix_perturbed_inverse_formula' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.matrix_perturbed_inverse_formula

/-- info: 'RNT.V2.nilPart' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.nilPart

/-- info: 'RNT.V2.nilPart_pow_three' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.nilPart_pow_three

/-- info: 'RNT.V2.occupationConvolution' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationConvolution

/-- info: 'RNT.V2.occupationFintype' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationFintype

/-- info: 'RNT.V2.occupationMulCoeff' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationMulCoeff

/-- info: 'RNT.V2.occupationOrbitBasis' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationOrbitBasis

/-- info: 'RNT.V2.occupationOrbitSum' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationOrbitSum

/-- info: 'RNT.V2.occupationOrbitSum_mul' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.occupationOrbitSum_mul

/-- info: 'RNT.V2.oneFactorCascade' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.oneFactorCascade

/-- info: 'RNT.V2.perturbed_inverse_formula' depends on axioms: [propext] -/
#guard_msgs in #print axioms RNT.V2.perturbed_inverse_formula

/-- info: 'RNT.V2.relaxationFlow' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.relaxationFlow

/-- info: 'RNT.V2.relaxation_iterate_formula' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.relaxation_iterate_formula

/-- info: 'RNT.V2.responseDegree' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.responseDegree

/-- info: 'RNT.V2.responseDegree_theta' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.responseDegree_theta

/-- info: 'RNT.V2.responseIdeal' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseIdeal

/-- info: 'RNT.V2.responseTensorCommRing' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseTensorCommRing

/-- info: 'RNT.V2.responseTensorPowerFinite' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseTensorPowerFinite

/-- info: 'RNT.V2.responseTensorPowerFree' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.responseTensorPowerFree

/-- info: 'RNT.V2.starBaseMatrix' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starBaseMatrix

/-- info: 'RNT.V2.starBaseMatrix_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starBaseMatrix_zero

/-- info: 'RNT.V2.starCenterScalar' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starCenterScalar

/-- info: 'RNT.V2.starClosedCoefficient' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starClosedCoefficient

/-- info: 'RNT.V2.starLoad' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.starLoad

/-- info: 'RNT.V2.starSolve' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starSolve

/-- info: 'RNT.V2.starSolve_load_compliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.starSolve_load_compliance

/-- info: 'RNT.V2.rntWeight' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.rntWeight

/-- info: 'RNT.V2.rntWeight_theta' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.rntWeight_theta

/-- info: 'RNT.V2.weightCochainComplex' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.weightCochainComplex

/-- info: 'RNT.V2.weightHomology_one_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.weightHomology_one_finrank

/-- info: 'RNT.V2.weightHomology_two_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.weightHomology_two_finrank

/-- info: 'RNT.V2.weightHomology_zero_finrank' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.weightHomology_zero_finrank

/-- info: 'RNT.V2.StarResponse.LiftedStarState' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.LiftedStarState

/-- info: 'RNT.V2.StarResponse.StarRadialState' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.StarResponse.StarRadialState

/-- info: 'RNT.V2.StarResponse.closedRadialTensor' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.closedRadialTensor

/-- info: 'RNT.V2.StarResponse.closedRadialTensor_eq_starCompliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.closedRadialTensor_eq_starCompliance

/-- info: 'RNT.V2.StarResponse.denseResponseSum' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseResponseSum

/-- info: 'RNT.V2.StarResponse.denseStarCompliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.denseStarCompliance

/-- info: 'RNT.V2.StarResponse.invariantStarCompliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.invariantStarCompliance

/-- info: 'RNT.V2.StarResponse.invariantStarCompliance_occupation_formula' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.invariantStarCompliance_occupation_formula

/-- info: 'RNT.V2.StarResponse.liftedStarApply' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarApply

/-- info: 'RNT.V2.StarResponse.liftedStarLoad_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarLoad_fixed

/-- info: 'RNT.V2.StarResponse.liftedStarMatrix' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarMatrix

/-- info: 'RNT.V2.StarResponse.liftedStarMatrix_solution' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarMatrix_solution

/-- info: 'RNT.V2.StarResponse.liftedStarSolution' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarSolution

/-- info: 'RNT.V2.StarResponse.liftedStarSolution_center' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarSolution_center

/-- info: 'RNT.V2.StarResponse.liftedStarSolution_spec' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarSolution_spec

/-- info: 'RNT.V2.StarResponse.liftedStarSolution_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.liftedStarSolution_unique

/-- info: 'RNT.V2.StarResponse.orientationThreeCycle' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.orientationThreeCycle

/-- info: 'RNT.V2.StarResponse.starCompliance' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starCompliance

/-- info: 'RNT.V2.StarResponse.starCompliance_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starCompliance_zero

/-- info: 'RNT.V2.StarResponse.starEdgePerturbation' depends on axioms: [propext] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starEdgePerturbation

/-- info: 'RNT.V2.StarResponse.starLeafPerturbation' does not depend on any axioms -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starLeafPerturbation

/-- info: 'RNT.V2.StarResponse.starOccupationEvaluator' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starOccupationEvaluator

/-- info: 'RNT.V2.StarResponse.starSchur' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starSchur

/-- info: 'RNT.V2.StarResponse.starSchur_isUnit' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.starSchur_isUnit

/-- info: 'RNT.V2.Oracle.A0' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.A0

/-- info: 'RNT.V2.Oracle.B0' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.B0

/-- info: 'RNT.V2.Oracle.B1' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.B1

/-- info: 'RNT.V2.Oracle.B2' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.B2

/-- info: 'RNT.V2.Oracle.G0' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.G0

/-- info: 'RNT.V2.Oracle.Mat4' depends on axioms: [propext] -/
#guard_msgs in #print axioms RNT.V2.Oracle.Mat4

/-- info: 'RNT.V2.Oracle.Vec4' depends on axioms: [propext] -/
#guard_msgs in #print axioms RNT.V2.Oracle.Vec4

/-- info: 'RNT.V2.Oracle.ExactResponseState' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.ExactResponseState

/-- info: 'RNT.V2.Oracle.exactResponseEnergy' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseEnergy

/-- info: 'RNT.V2.Oracle.exactResponseEquilibrium' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseEquilibrium

/-- info: 'RNT.V2.Oracle.exactResponseFlow' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.exactResponseFlow

/-- info: 'RNT.V2.Oracle.load' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.load

/-- info: 'RNT.V2.Oracle.solution_unique' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.solution_unique

/-- info: 'RNT.V2.Oracle.x0' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.x0

/-- info: 'RNT.V2.Oracle.xB0' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB0

/-- info: 'RNT.V2.Oracle.xB0B1' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB0B1

/-- info: 'RNT.V2.Oracle.xB0B2' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB0B2

/-- info: 'RNT.V2.Oracle.xB1' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB1

/-- info: 'RNT.V2.Oracle.xB1B2' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB1B2

/-- info: 'RNT.V2.Oracle.xB2' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.Oracle.xB2

/-! The replacement internal carrier is itself pinned at the kernel boundary. -/

/-- info: 'RNT.Algebra.BasisAlgebra.basis_cardinality' depends on axioms: [propext, Quot.sound] -/
#guard_msgs in #print axioms RNT.Algebra.BasisAlgebra.basis_cardinality

/-! Exact-versus-approximate and full-equilibrium boundary canaries. -/

/-- info: 'RNT.V2.ApproximateCanary.E' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.E

/-- info: 'RNT.V2.ApproximateCanary.H' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.H

/-- info: 'RNT.V2.ApproximateCanary.Hlin' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.Hlin

/-- info: 'RNT.V2.ApproximateCanary.HlinInv' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.HlinInv

/-- info: 'RNT.V2.ApproximateCanary.P' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.P

/-- info: 'RNT.V2.ApproximateCanary.avg' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.avg

/-- info: 'RNT.V2.ApproximateCanary.b' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.b

/-- info: 'RNT.V2.ApproximateCanary.e0' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.e0

/-- info: 'RNT.V2.ApproximateCanary.x' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.x

/-- info: 'RNT.V2.ApproximateCanary.commutator_e0_coords' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.commutator_e0_coords

/-- info: 'RNT.V2.ApproximateCanary.commutator_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.commutator_ne_zero

/-- info: 'RNT.V2.ApproximateCanary.defect_identity' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.defect_identity

/-- info: 'RNT.V2.ApproximateCanary.load_fixed' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.load_fixed

/-- info: 'RNT.V2.ApproximateCanary.solution_defect_coords' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.solution_defect_coords

/-- info: 'RNT.V2.ApproximateCanary.solution_defect_ne_zero' depends on axioms: [propext, Classical.choice, Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.ApproximateCanary.solution_defect_ne_zero

/-- info: 'RNT.V2.StarResponse.tensorFlip_liftedStarSolution_one_leaf_not_fixed' depends on axioms: [propext,
 Classical.choice,
 Quot.sound] -/
#guard_msgs in #print axioms RNT.V2.StarResponse.tensorFlip_liftedStarSolution_one_leaf_not_fixed
