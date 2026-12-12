import «137»
import problem963.Parity
import problem151.FourExtensions
import problem272.Graph
import problem272.Structural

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
