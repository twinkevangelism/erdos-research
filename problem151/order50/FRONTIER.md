# Second pass on issue 7

Starting from 2f558fd. Test the next Ramsey jump on the 60-vertex adjacency array of Nagda, Raghavan and Thakurta, [repository record](https://www.ramseygraphs.org/graph/3-13-60-1). Read the array as 60 binary strings. Check symmetry, zero diagonal and triangle-freeness. Search all independent subsets in increasing labels, pruning a branch only when the remaining vertex count cannot reach 13. Exhibit a 12-set separately, pilot on the first 20 vertices by direct combinations. Recompute the marked-four ledger and check every orbit against the strengthened signature bound. Use a single deterministic Python process, 60 seconds, expected under 100 MB. This checks one lower witness and a finite regression domain. No adjacency-level search for counterexamples.

## Projection plan

For each n=54,53 start with a marked four-clique and enumerate the multiplicities of six pairs and four triples, with 6 ≤ W ≤ 63−n. Fill the support deficits by nondecreasing total, testing every ordered four-tuple with D−min d ≤ 63−n−W. This bounds D by floor(4(63−n−W)/3). Profiles are invariant under the 24 permutations. Canonicalize shared traces before filling deficits, then use their stabilizers. Compare to the full labelled count before local pruning. Test distinct signatures and uncovered pairs, the slot degree bounds, repetition budgets and aggregate densities on all 15 subsets. Keep a ledger of every surviving orbit. Estimate below 200,000 labelled choices per order and under 200 MB. One thread, pilot at 55 and then 60 seconds per order. This certifies a relaxation only.

## Iterated projection plan

For every live row enumerate the edges between shared slots meeting in at least two anchors. At most 12 binary choices in the two ledgers. Reject forced five-cliques, enforce the exact possible extensions on anchor faces inside a triangle swap, and propagate to a fixed point by requiring a live profile at each swap. Generate an index using all labelled images. Omit unconstrained singleton contacts for a necessary test. Pilot on 54 before 53, 60 seconds and 200 MB per order. Recheck all 21 archived orbits before iteration.

Further test before swapping. For every support of residual order at least 34 enumerate candidate edges among at most eight slots, one edge at a time. Test whether each partner can be avoided by an edge. For an active singleton require enough remaining neighbors to cover every other order-34 support by trace. Use at most one additional neighbor since the internal degree cap is two. Same pilot and limits as above.

## Residual prices at the jump

Use [the four-vertex recurrence](RECURRENCE.md) for the minimal triangle core facts. We claim that at orders 30 through 35 the minima under β ≤ 8 are respectively 86, 95, 104, 118, 129, 140.

First descend by safe single-edge deletions until none applies. If a four-clique survives, (1) of [PROOF](PROOF.md) forces order 30, maximum clique size four, and equality for every four-clique. All supports have size five, z = 12 and [the six-repeat classification](DENSITY.md) gives one pair slot on each pair. Each support has at least 19 crossings by saturation and at least two internal edges to serve its three shared slots. Supports intersect in single vertices, so these edges are distinct. A shared slot has at most four zero neighbors, having two anchors and two distinct support neighbors. Thus there are at least 6 + 20 + 4·19 − 6·4 + 8 = 86 edges.

In the four-clique-free case, a minimal noncolorable core would have every active degree eight in both the core and the host. For any such center at order r the eight neighbors must send at least 2(r−9)−8 edges outside the closed neighborhood by saturation. Thus the link has at most (56−2(r−9)+8)/2 = 41−r ≤ 11 edges. But the core's mean edge codegree is at least three, so its average active link has at least 12 edges. Hence a coloring exists and keeping one color plus lone edges gives the lower bounds by [Goedgebeur–Radziszowski Table 4](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf#page=11). Triangle-free witnesses give the reverse inequalities. At 35 the host has at most 140 edges, so it must already be triangle-free and eight-regular.

## Safe spoke deletion and enlarged residuals

Choose a spanning subgraph of minimum edge count among those whose free sets lift to the original. This permits simultaneous safe deletions as well as individual ones. If the link of i has an independent set meeting every maximal link clique **including isolates**, delete all spokes to its complement. Each old forbidden clique at i contains a retained spoke which becomes a maximal edge. Other forbidden cliques survive. Thus no such set is possible at a clique anchor.

In particular, **for every ordered pair of distinct anchors i,j, the support difference B_i minus B_j spans an edge**. Otherwise j together with this difference is independent in the link of i. A maximal link clique missing j must contain someone missing j, and all such vertices belong to the difference. This would delete at least one spoke. This argument works for all q ≥ 3.

Also a shared slot of trace size t needs at least ceil(log₂ t) exterior neighbors distinguishing the t adjacent anchors. Equal binary signatures make adjacent twins in its link, permitting a single deletion. Thus its zero degree is at most b−t−ceil(log₂ t), in addition to the full-support degree cap. With three anchors and b = 11 this gives six.

Fix i. For each j distinct from i select independent singleton slots of trace j that have a neighbor in B_j but no neighbor in the intersection of B_j and B_i. Add these selected vertices to the residual Z ∪ B_i. There is no independence requirement between different groups. Every free set in this enlarged graph accepts Q minus i. A newly forbidden clique using an added anchor and no selected vertex extends to i. One using a selected vertex at j can only be the spoke to j, which extends by the support neighbor. Thus the enlarged graph has free number at most a.

At b = 11, q = 4 **every such enlargement has order at most 34**. At 35 it would be triangle-free and eight-regular as proved above. Delete an internal edge of B_i, which exists by the support difference lemma. The resulting triangle-free graph has only 139 edges and supplies an independent nine-set. Within the enlarged graph the only possible edge of this set is the deleted one, which extends to i in the ambient graph. The same anchor argument still works, giving twelve free vertices. Larger orders were already excluded by the universal threshold.

Consequently each active singleton must meet every other order-34 support within its own support. In a support of residual order 34 each slot has at least six zero neighbors by [AGGREGATE](AGGREGATE.md) and hence at most two internal neighbors. For a proposed internal edge incident to a singleton, its opposite endpoint and at most one other slot must cover those required anchors. The spoke test allows an extra slot even if it would repeat a vertex, a harmless weakening. It also excludes identical triple endpoints since these make a five-clique.

## What was enumerated

At 53 and 54 the only unresolved Ramsey branch is H = 12. In a minimum spanning reduction with β ≤ 11 the maximum clique has size at most four by (1). Palomar handles the four-clique-free case at 54. At 53 that case remains a separate obligation. For a marked four-clique let d_i = 8−s_i and D be their sum. Counting gives z = n−36+W+D and W+D−min d ≤ 63−n. The ledgers implement the plan above. The initial labelled count at 53 exceeded the estimate, but the pilot and full runs remained within the time budget.

For each profile jump.py tests the distinct signatures and private faces of PROOF. Pair slots have cap eight, reduced to seven in the unique private-face case of [NEXT](NEXT.md). Put r_i = z+s_i. In each support the slot floors are r_i−28, maximized over all memberships. Use the largest of their sum and the two attachment lower bounds of [CENSUS](CENSUS.md), with missed counts U_d = 0,2,5,8,13,17. Call this h_i. At fixed e = e(Z), take the smallest allowed crossings

    x_i = max(h_i, 2 f_8(r_i) − 8 s_i − 2e, z(r_i−28) − 2e).

Use zero as a lower price outside the table. Test x_i ≤ min(8s_i,8z−2e) and the 15 subset budgets of AGGREGATE with the corrected caps. Larger x_i never help. Start at e ≥ z−8 since deleting one endpoint per edge leaves an independent set. The upper endpoint comes from the constant h terms. After expansion all remaining budget inequalities containing any density term are constant or weaken when e increases. Thus the surviving integer window is contiguous.

For the swap test retain adjacencies between shared slots whose traces meet in exactly two anchors. Identical triple slots cannot be adjacent. For each anchor edge, a blocking maximal clique must have both opposite faces extended. Allow Q when both relevant triples occur, a pair slot as a possible isolated triangle, or two adjacent slots meeting on the pair. For a triangle swap using one triple slot x, both faces opposite the pair must extend via slots adjacent to x seeing the corresponding two retained anchors. Other witnesses are impossible since only the omitted old anchor remains and it misses x. This is a necessary test with deliberately relaxed cases.

For each triple slot x replace its missed anchor with x. Index all labelled images of surviving rows by the three retained deficits and the traces meeting the retained triple at least twice, including the outgoing anchor. Adjacencies already guessed determine these data exactly. At the new anchor x subtract from its new support size both the known adjacent shared slots meeting the retained triple twice and all pair slots containing x in the new profile. This leaves an upper bound on its old zero degree. Every old shared trace meets the retained triple, but a singleton attached only to the omitted anchor does not. Each such neighbor of x contributes one to the remainder in addition to the old zero neighbors. Use the largest compatible cap and rerun the budgets. Iterate until no row disappears. A real graph provides witnesses for all its rows at every iteration, even though independent compatible choices need not fit together globally.

| n | labelled | orbits | after signatures | initial windows | final orbits | final labelled |
|---|---:|---:|---:|---:|---:|---:|
| 54 |112876|5522|438|110|69|1110|
| 53 |304344|14428|1472|442|318|5822|

The initial swap-only pilot left 108 and 441 orbits. With the spoke test the 53 run goes through 321 before reaching 318. Columns give W, z, four ordered deficits, hexadecimal shared masks with anchor zero the low bit, labelled multiplicity and inclusive **initial** edge window. The final lists are exact for the stated filters only. In particular the saturated six-pair row survives at both orders. No surviving row certifies existence.

## Replay from the repository root

    python3 problem151/order50/frontier.py --pilot
    python3 problem151/order50/frontier.py
    python3 problem151/order50/jump.py 55 54 53
    python3 problem151/order50/swaps.py 54 53

The 60-vertex array of [Nagda, Raghavan and Thakurta](https://arxiv.org/abs/2603.09172) has 349 edges, no triangle and independence twelve. A zero-based independent set is 0,1,2,3,4,14,16,19,29,31,43,45. This caps H at twelve through 60. With the [Ramsey bounds](https://www.ramseygraphs.org/numbers) and NEXT this proves #151 at 55–60, with exact maxima 47 and 48 at 59 and 60. The equality H = 12 for all n ≥ 55 is false. Order 61 is the first possible thirteenth level. See [RECURRENCE](RECURRENCE.md) for the proof at 66. These are written arguments using external results and local finite checks. No priority or formal verification claim is made.

Python 3.13.5, single process, deterministic, no seed. Pilot about 0.5 s, witness and regression replay 2.14 s, initial 55/54/53 windows about 0.2/0.4/0.9 s and final 54/53 iterations 0.48/1.30 s. All domains completed within 60 seconds each. The independent include/exclude maximizer in witnesses.py also returns 12. The archived 21 orbits (144 labelled patterns) match byte for byte and all fail the signature gate before the order-34 refinement could be relevant. Orbit weight checks verify coverage before filtering. The filters still need independent implementation and expert review.
