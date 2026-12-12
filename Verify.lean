import problem1206.PrefixDensity
import problem1206.Gap
import Lean
import problem864.Reflection
import problem272.Graph
import problem272.Structural
import problem151.Neighborhood
import problem151.AnalyticInputs
import problem151.Excess
import problem151.Aggregate
import «137»
import problem963.Parity
import problem151.FourExtensions
import problem151.Deletion
import problem151.Order50

/-! Audit the axioms of the proved reduction lemmas from an importing module. -/

#print axioms Erdos137.powerful_triple_iff
#print axioms Erdos963.addDissociated_insert_odd
#print axioms Erdos963.no_dissociated_subset_filter_even

#print axioms Erdos151.transversal_compl_iff_free
#print axioms Erdos151.exists_free_iff_transversal_le
#print axioms Erdos151.neighborFinset_free
#print axioms Erdos151.degree_lt_of_no_free
#print axioms Erdos151.order41_witness_of_no_free_ten

#print axioms Erdos151.free_four_of_nine
#print axioms Erdos151.free_five_of_fourteen
#print axioms Erdos151.free_six_of_nineteen
#print axioms Erdos151.free_seven_of_twenty_six
#print axioms Erdos151.order41_cliqueFree_six
#print axioms Erdos151.free_union_of_indep_insertions
#print axioms Erdos151.adj_of_no_free_ten_of_two_insertions
#print axioms Erdos151.degree_nine_has_private_clique
#print axioms Erdos151.free_six_of_eighteen_of_triangle
#print axioms Erdos151.free_six_of_eighteen
#print axioms Erdos151.free_seven_of_twenty_five

#print axioms Erdos151.six_supports_of_four_extensions
#print axioms Erdos151.six_supporting_neighbors
#print axioms Erdos151.order41_degree_eight_six_supports

#print axioms Erdos151.sole_attachment_maximal
#print axioms Erdos151.sole_attachments_injective
#print axioms Erdos151.common_neighbor_attachment_card_le
#print axioms Erdos151.lone_attachment_to_independent_of_clique
#print axioms Erdos151.free_union_anchor_support
#print axioms Erdos151.free_union_erase_anchor
#print axioms Erdos151.lone_crossing_of_nonfree_union_indep
#print axioms Erdos151.cross_edge_of_shared_slot_and_free_remainder
#print axioms Erdos151.free_union_of_single_trace_insertions
#print axioms Erdos151.card_add_le_of_single_trace_insertions
#print axioms Erdos151.card_add_le_of_distinct_sole_insertions
#print axioms Erdos151.free_insert_of_sole_neighbor_extends
#print axioms Erdos151.card_add_le_of_distinct_extended_sole_insertions
#print axioms Erdos151.four_group_deficit_bound
#print axioms Erdos151.fourteen_attachment_budget

#print axioms Erdos151.IsFree.map_of_comap
#print axioms Erdos151.free_subset_of_threshold
#print axioms Erdos151.universal_free_mono
#print axioms Erdos151.full_support_card_le
#print axioms Erdos151.full_support_induced_card_le
#print axioms Erdos151.free_insert_of_link_covered
#print axioms Erdos151.link_intersection_bound
#print axioms Erdos151.cliqueFree_of_link_threshold
#print axioms Erdos151.order50_cliqueFree_four
#print axioms Erdos151.spanning_triangleFree_of_link_bound
#print axioms Erdos151.free_succ_of_link_threshold
#print axioms Erdos151.order50_from_order41
#print axioms Erdos151.cliqueFree_of_exterior_threshold
#print axioms Erdos151.order50_cliqueFree_six
#print axioms Erdos151.order28_cliqueFree_five
#print axioms Erdos151.IsFree.indep_of_triangleFree
#print axioms Erdos151.sharp_transversal_interval

#print axioms Erdos151.free_lift_deleteEdge_iff
#print axioms Erdos151.free_lift_deleteEdge_of_link_twins
#print axioms Erdos151.free_lift_deleteEdge_of_closed_face

#print axioms Erdos151.residual_density_bound
#print axioms Erdos151.aggregate_attachment_density
#print axioms Erdos151.crossing_repeat_budget

#print axioms Erdos151.exists_deletionMinimal
#print axioms Erdos151.DeletionMinimal.link_signatures_injective
#print axioms Erdos151.DeletionMinimal.two_faces_of_uncovered_pair
#print axioms Erdos151.trace_excess_upper
#print axioms Erdos151.trace_excess_obstruction
#print axioms Erdos151.DeletionMinimal.excess_of_seed

#print axioms Erdos151.subsetMax_le
#print axioms Erdos151.le_subsetMax
#print axioms Erdos151.IsFree.card_le_beta
#print axioms Erdos151.beta_eq_compl_transversal
#print axioms Erdos151.hitCost_attained
#print axioms Erdos151.Hits.free_remainder
#print axioms Erdos151.free_combination
#print axioms Erdos151.coupledScore_le
#print axioms Erdos151.global_coupling
#print axioms Erdos151.zeroFibre_coupling

#print axioms Erdos151.CoversTriangles.mem
#print axioms Erdos151.CoversTriangles.lone
#print axioms Erdos151.CoversTriangles.bigIn_iff
#print axioms Erdos151.CoversTriangles.split
#print axioms Erdos151.CoversTriangles.score_le
#print axioms Erdos151.triangle_free_exterior
#print axioms Erdos151.CoversTriangles.alpha_le_beta
#print axioms Erdos151.canonical_exterior
#print axioms Erdos151.CoversTriangles.attachment_independent
#print axioms Erdos151.CoversTriangles.no_shared_exterior

#print axioms Erdos151.aggregate_trace_bits
#print axioms Erdos151.entropy_threshold
#print axioms Erdos151.beta_of_shearer

#print axioms Erdos151.CoversTriangles.neighborhood_gain
#print axioms Erdos151.CoversTriangles.high_degree_gain
#print axioms Erdos151.CoversTriangles.neighborhood_exclusion

#print axioms Erdos272.vertices
#print axioms Erdos272.card_vertices
#print axioms Erdos272.arithGraph
#print axioms Erdos272.IsArithInterSet.eq_singleton_of_empty_mem
#print axioms Erdos272.IsArithInterSet.empty_notMem_of_one_lt_card
#print axioms Erdos272.isClique_iff_isArithInterSet
#print axioms Erdos272.IsArithInterSet.exists_clique_of_empty_notMem
#print axioms Erdos272.exists_family_iff_exists_isNClique
#print axioms Erdos272.maxArithInterCard_eq_cliqueNum
#print axioms Erdos272.maxArithInterCard_lt_iff_cliqueFree

#print axioms Erdos272.isAP_of_card_le_two
#print axioms Erdos272.IsArithInterSet.inter_nonempty
#print axioms Erdos272.IsArithInterSet.pair_hits
#print axioms Erdos272.IsArithInterSet.common_of_singleton_mem
#print axioms Erdos272.IsArithInterSet.insert_pair_iff
#print axioms Erdos272.IsArithInterSet.pair_mem_iff_of_max
#print axioms Erdos272.IsArithInterSet.two_le_card_of_no_common
#print axioms Erdos272.IsArithInterSet.pair_or_min_three
#print axioms Erdos272.IsArithInterSet.exists_subfamily_no_common

#print axioms Erdos864.differenceStarts
#print axioms Erdos864.repeatedEndpoints
#print axioms Erdos864.repeated_sum_of_distinct_starts
#print axioms Erdos864.reflection_of_distinct_starts
#print axioms Erdos864.card_differenceStarts_le_two
#print axioms Erdos864.differenceStarts_eq_singleton_iff
#print axioms Erdos864.mem_repeatedEndpoints_of_multiple_starts
#print axioms Erdos864.endpointWeight
#print axioms Erdos864.weighted_difference_le_one
#print axioms Erdos864.sum_on_repeatedEndpoints
#print axioms Erdos864.sum_endpointWeight
#print axioms Erdos864.sum_sq_endpointWeight
#print axioms Erdos864.shiftedWeight
#print axioms Erdos864.sum_shiftedWeight_mul
#print axioms Erdos864.shiftedWeight_inner
#print axioms Erdos864.shiftedWeight_inner_le
#print axioms Erdos864.sum_sq_shiftedWeight_le
#print axioms Erdos864.weighted_translate_bound
#print axioms Erdos864.weighted_interval_bound
#print axioms Erdos864.weighted_interval_explicit

#print axioms Erdos1206.prefixRatio
#print axioms Erdos1206.candidates
#print axioms Erdos1206.candidates_nonempty
#print axioms Erdos1206.D
#print axioms Erdos1206.le_D_iff
#print axioms Erdos1206.le_D_of_prefixes
#print axioms Erdos1206.D_antitone
#print axioms Erdos1206.finite_agreement
#print axioms Erdos1206.all_le_D_iff
#print axioms Erdos1206.prefixRatio_bounds
#print axioms Erdos1206.eventually_le_prefixRatio
#print axioms Erdos1206.le_lowerDensity_of_prefixRatio
#print axioms Erdos1206.part_ii_iff_uniform_D
#print axioms Erdos1206.sidon_double_insert
#print axioms Erdos1206.ncard_double_insert
#print axioms Erdos1206.D_shift
#print axioms Erdos1206.part_ii_iff_start_one
#print axioms Erdos1206.part_ii_iff_reciprocal_D
#print axioms Erdos1206.loss
#print axioms Erdos1206.loss_budget
#print axioms Erdos1206.collision_loss
#print axioms Erdos1206.two_prefix_obstruction
#print axioms Erdos1206.D_12_51_upper

-- Check the whole module tables as well, including generated and nested names.
open Lean in
run_cmd do
  let env ← getEnv
  let allowed : Array Name := #[`propext, `Classical.choice, `Quot.sound]
  for modName in #[`problem1206.PrefixDensity, `problem1206.Gap] do
    let some idx := env.getModuleIdx? modName
      | throwError "missing audit module {modName}"
    let names := env.header.moduleData[idx.toNat]!.constNames
    if names.isEmpty then throwError "empty audit module {modName}"
    for name in names do
      let deps ← collectAxioms name
      for dep in deps do
        unless allowed.contains dep do
          throwError "unexpected dependency {dep} in {name}"
-- End #1206 audit
