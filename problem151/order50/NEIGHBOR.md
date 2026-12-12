# Neighborhood extension at the Ramsey jump

Plan from b879698 for issue 7. Test the proposed bound symbolically at arbitrary order. Formalize the optimal compatible contribution using the existing exterior split. For the two marked-four ledgers, test common-neighbor signature separation across every swap, then use the residual degree and zero attachment budgets jointly. Pilot at 54 and run at 53 with a 60-second limit per run and one Python process. Retain all feasible windows, never treating survivors as graphs. Recheck the 300 graph controls with the neighborhood extension. No adjacency-level exhaustive search.

For each assignment in swaps.py use all compatible images at a triple swap. Require exact distinct link signatures of retained anchors, and enforce the slot degree bound of eight separately for each support using the image pair counts. For any two adjacent shared slots with two common anchors, require a live marked clique on those four vertices. Index its common neighbors of that pair, including their two slot-adjacency bits, all determined by the assignment. For every shared slot w, each support it inhabits needs two distinct binary signatures for every pair of other members of the marked clique adjacent to w. Apply the same test as a necessary condition for an unsafely deletable edge. Use the unchanged 12-bit domain and a fixed point. Under 250 MB expected.

Tighten each anchor edge by requiring an explicit candidate blocking clique. For a four-clique with two new slots, require a compatible image extending both faces opposite the anchor endpoints. For an isolated slot triangle require both spokes to extend and charge both contacts. For a one-slot swap the extensions are explicit in the adjacent slot bits. Apply the necessary budgets even if different pairs choose incompatible witnesses.

The first fixed point at 54 leaves only pair traces. For z = 26 enumerate each support's total shared degree H_i and count of active singleton slots. Bound their internal degrees by 36−r_i, charge one contact per other order-34 support, and require H_i ≥ 3 as proved below. Enumerate the common integer e in the original window, use the required residual edges to lower-bound crossings, and test the combined zero budget. In the two-saturated case also charge both supports against their single common slot. Pilot on W=8 before all ten rows. Single process under 60 seconds.

For the next possible jump at 61–65 use b=12. In a marked five-clique the same support difference and 35-vertex extremal argument apply with a=8. Thus W ≤ 71−n ≤ 10. Test all multisets of subsets of a labelled five-set with sizes 2 through 4, total cost at most 10. Enumerate the triples and quadruples first. Every uncovered pair needs its own pair slot unless both opposite quadruples occur. Test global signature containment. Pilot with cost 8. This is only a necessary trace test, no deficit or zero choices. One process and 60 seconds.

## What the exterior theorem gives

For a vertex v write A = N(v) ∩ T. Define g(v) to be the largest size of a core-free S avoiding all neighbors of A. By [Exterior](../Exterior.lean), A is independent, and this is exactly the optimal core contribution while keeping all of A. Thus

    β(G) ≥ |A| + g(v).

Choose a vertex of maximum T-degree when T is nonempty. This gives at least the mean degree plus its own gain. At a jump with b = H(n)−1 we require g(v) ≥ b+1−|A|. A lower bound of b on the score would still allow a counterexample.

The proposed inference about this score fails even at the Ramsey orders. For b large take n = R(3,b+1), J a disjoint triangle and T a bipartite graph on n−3 vertices. Use two equal parts of size floor((n−3)/2), a possible isolated vertex, and join each left index cyclically to the next floor(b/2) right indices. These are distinct since R(3,b+1) ≥ 2b+1 by the complete bipartite lower witness. Then m/n tends to one, d = b/2 + O(1), the boundary is empty and g(v)=2. Even the largest score is floor(b/2)+2 < b. Yet a whole part is independent, so these graphs do not disprove #151. This example refutes the sufficiency of the density and attachment hypotheses for the proposed single-neighborhood score. It does not model all conditions on a first obstruction. It also does not cap extensions by further vertices of T.

[Neighborhood.lean](../Neighborhood.lean) proves Erdos151.CoversTriangles.neighborhood_gain, high_degree_gain and neighborhood_exclusion with the explicit strict threshold. The maximal-degree proof uses a finite sum bound. No asymptotic premise is silently converted into a finite strict bound.

## Four-cliques at 53 and 54

Use the spanning-minimum reduction of [FRONTIER](FRONTIER.md), including its six-through-eight incidence budgets where applicable. The marked-clique zero fibre Z is generally different from the triangle-free exterior T. In particular the original rows alone cannot be used to compute g(v).

[compatible.py](compatible.py) refines [swaps.py](swaps.py). It retains the original exhaustive bit assignments on pairs of slots sharing two anchors. With clique number four, identical triple slots cannot be adjacent. All tests below are necessary, so every real graph gives a simultaneous witness among the current rows at every iteration.

* On replacing the omitted anchor by a triple slot x, its new pair counts give exactly the numbers of adjacent old slots meeting the retained triple in just one specified anchor. The assignment accounts for the neighbors meeting at least two retained anchors. Let u be the number of neighbors of x whose old trace was the omitted anchor alone. In the new clique they have the same trace {x} as neighbors from the old zero fibre. Thus the remainder after subtracting the assigned neighbors and the three new pair counts from 8−dₓ equals d_Z(x)+u. It bounds d_Z(x) from above, with equality only if u=0. In each incident support the internal degree plus d_Z(x) is at most eight. Even adding the whole remainder to that internal degree gives at most 8−dₓ, since its counted contacts are among those just subtracted. The three retained anchors need distinct signatures in the link of x or adjacent twins permit safe deletion.
* If slots x,y are adjacent and share a pair ij, then ijxy is another four-clique. Index the labelled images of all rows by the two retained deficits and **every trace containing ij**. Their identities follow from the other two old anchors and the other old common slots, whose adjacencies to x and y are known. In this image the codegree of i,x is two plus its number of exterior common slots. Subtracting |trace(x)|−1 gives the required internal degree of x in the old support of i. Likewise for j. Any extra contacts beyond the assigned ones are distinct across i and j since a neighbor meeting both would have been assigned. Subtract these contacts, the assigned neighbors and the old trace from the total degree in the image to cap the old zero degree. Apply also the residual degree cap. Maxima over different compatible images only weaken this test.
* Every anchor edge ij needs some blocking maximal clique with both opposite faces extended, by [PROOF](PROOF.md). The possibilities are Q itself, a triangle with one pair slot, a four-clique with one triple slot and a third old anchor, or ijxy as above. For Q require both opposite triples. For a triangle the slot must be isolated among common slots. If it is the only possible witness, its two spokes require distinct extensions, so at most seven zeros. For one triple slot the extenders must be assigned neighbors seeing the corresponding two retained anchors. For ijxy the indexed image must contain both triples opposite i and j (masks 13 and 14). No other type is possible.

The new fixed points have 260 orbits at 53 and 10 at 54. The latter have only pair slots, **at every marked four-clique**. Thus no four-clique can block an edge via two extended faces at 54. For each pair ij at least one triangle ijx blocks, forcing a positive internal degree of x in both supports. These witnesses for the three partners of an anchor are distinct.

## Joint budget at 54 for z = 26

Here W+D = 8, with W the number of pair slots and D the total support deficit. Let k be the number of saturated supports. A support of size s has residual order r = 26+s. Every slot sees at least s−2 zeros and has internal degree at most 36−r. A shared slot belonging also to a saturated support needs at least six zeros. Write H_i for the sum of internal degrees of the shared slots in support i. The preceding triangle witnesses give H_i ≥ 3.

Every internally nonisolated singleton in support i must meet a shared slot on ij for each other saturated j. Otherwise it enlarges the order-34 residual of j to 35 by the enlargement lemma of FRONTIER. Each required contact consumes one unit of H_i. For a_i such singletons, write ℓ_i for the actual number of internal edges. Double counting endpoints gives 2ℓ_i ≤ H_i+(36−r)a_i, hence ℓ_i ≤ L_i = floor((H_i+(36−r)a_i)/2). This couples all four residuals through their common crossing budget.

When k=2 there is exactly one slot on each pair. For the two saturated anchors i,j, all their active singletons use the common slot. It sees at least six zeros, hence at most three additional vertices apart from its anchors. Each support supplies at most two by the internal degree bound. Also H_i ≥ 2+a_i since the other two shared slots have positive degree.

For a saturated support in this last case exclude H_i=3 and H_i=4 with a_i<2. At H_i=3 there is at most one active singleton. Odd parity forces one singleton contact and one edge between the other two shared slots. Choose the shared slot with the singleton contact and one endpoint of the shared edge. At H_i=4 with no active singleton the shared graph is a path, so choose its ends. With one active singleton parity forces two contacts and one shared edge, and the contacts cannot be the two ends of that edge since the third shared slot must be active. Choose the two contacts. In every case the chosen slots are independent and cover all internal support edges. Add the partner of the unchosen shared slot and every isolated singleton. This independent set hits every maximal clique of the anchor link, including isolates, permitting simultaneous spoke deletion, a contradiction.

For e = e(Z), take the larger of the sum of the slot floors and the bound x_i ≥ f₈(r)−e−ℓ_i ≥ f₈(r)−e−L_i. Each pair slot has at most nine exterior neighbors apart from its anchors, and its two internal neighbor sets are disjoint unless another slot on the same pair is adjacent. Such adjacency would make a four-clique ijxy. In that case the other two old anchors see i,j but neither slot, so this alone does not exclude it. The budget below therefore needs an explicit correction for a possible double count whenever W > 6.

For multiplicity p at least one slot is isolated among those p, since it witnesses a maximal triangle. The overcount is at most (p−1)(p−2) directed adjacencies. Summing actual zero degrees thus gives

    2e + Σ x_i ≤ 11·26 + 9W − Σ H_i + Σ_pairs (p−1)(p−2).

[pair_budget.py](pair_budget.py) checks every integer e of the original window and every H_i and a_i in their trivial ranges with the necessary restrictions above. It eliminates all seven rows with z=26. Surviving rows (W, z, deficits, masks) are (6,24,0000,3569ac), (6,25,0001,3569ac), (7,25,0000,33569ac). The old edge windows in the files are initial bounds only.

## Five-clique exclusion at 61–65

Consider the H=13 branch with β ≤ 12 and take a minimum-edge spanning reduction preserving the lifting of free sets. The earlier general bound in PROOF excludes q ≥ 6 (largest cap 58). For a five-clique each support has size at most eight. No full residual has order 35 or more. Indeed the support-difference lemma gives an internal support edge, and at 35 the residual is triangle-free eight-regular by FRONTIER. Deleting that edge gives an independent nine-set by the 140-edge minimum. Its only possible internal edge in the original residual extends to the anchor, and adjoining the other four anchors gives thirteen free vertices. Larger orders already violate the universal free-nine threshold.

Hence z+s_i ≤ 34. With s_i = 8−d_i and D = Σd_i one has z = n−45+W+D, so W+D−min d_i ≤ 71−n. [five_jump.py](five_jump.py) generates all labelled shared-trace multisets of cost at most ten. Each triple or quadruple costs at least two. Insert all mandatory pairs by the uncovered-pair lemma, then all remaining pair multisets within budget. The global separation lemma of [RIGIDITY](RIGIDITY.md) requires at least |e minus f| additional bits whenever P_e is contained in P_f. The surviving 48 multisets all cost ten. They have respectively 0,3,4,5 triples with counts 1,20,15,12 and no quadruples. Thus n=61, all deficits vanish, z=26 and every residual has order 34.

Let X be the sum of the five crossing counts. Each of the 40 slot incidences needs six zeros, so X ≥ 240. In the pair-only case each pair has one slot whose spokes must both extend, so each slot sees at most seven zeros by the residual degree bound. Otherwise every triple sees at most seven zeros since it needs at least two exterior contacts distinguishing its three anchors in its link. Each pair sees at most eight. Write B = Σ_slots (|trace|−1)d_Z(slot) for repeated incidences. In the pair-only case B ≤ 70. Otherwise at least three triples each save two units, so B ≤ 8·10−6 = 74. The sum of degrees in Z is 2e+X−B. The degree cap gives 2e+X ≤ 12·26+B ≤ 386. Consequently e ≤ 73. By the residual price 129 and the degree cap eight,

    970 = 5(2·129−64) ≤ 10e+X ≤ 386+8·73 = 970.

Equality forces X=240 and every slot sees exactly six zeros. The repeated incidences then give B=60, whence 2e+X ≤ 372, contradicting the required equality 2e+X=386. This excludes clique number five throughout the indicated branch. The four-clique and four-clique-free cases remain unresolved.

## Replay and evidence

From the repository root run lake build and lake env lean Verify.lean. Then from problem151/order50 run

    python3 swaps.py 54 53
    python3 compatible.py 54
    python3 compatible.py 53
    python3 pair_budget.py --pilot
    python3 pair_budget.py
    python3 five_jump.py 8
    python3 five_jump.py 10
    python3 coupling_controls.py 300

Python 3.13.5, deterministic single processes under individual 60-second limits, no timeouts. The archived input replay took 2.1 s. Compatible used 0.16 s and 2.51 s, with counts 69 → 22 → 10 and 318 → 283 → 260. The corrected joint budget took under 3 s including the pilot. Five-anchor counts took 0.06 s and 0.61 s. The 3.61 s controls passed 300 graphs, 889 cliques, 1,810 caps, 86,176 splits and 784 neighborhood tests (seed 151). The final marked counts are 260 orbits / 4,666 labels at 53 and 3 orbits / 11 labels at 54. These are necessary projections only. The 53 four-clique-free exception remains separate. The finite eliminations are written arguments plus deterministic computations pending independent review.

The Lean 4.33.1 root build completed 9,001 jobs. All 92 audited declarations (89 prior and three new) use only permitted dependencies. Existing warnings concern inherited placeholders in 137 and 963 and a pre-existing dependency checkout modification. No new placeholders, custom axioms or dependency changes.
