import «137»
import problem963.Parity
import problem151.FourExtensions
import problem1206.PrefixDensity
import problem1206.Gap
import Lean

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

-- Begin #1206 audit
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
      Elab.Command.elabCommand (← `(#print axioms $(mkCIdent name)))
      let deps ← collectAxioms name
      for dep in deps do
        unless allowed.contains dep do
          throwError "unexpected dependency {dep} in {name}"
      logInfo m!"checked {name} {deps}"
    logInfo m!"checked {names.size} declarations in {modName}"
-- End #1206 audit
