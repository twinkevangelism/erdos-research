# Erdős #151 calibration and search constraints

## Calibration

One C++20 process tested all 1,099 labeled graphs on 1 through 5 vertices
at all 5,405 thresholds. The three controls have maximum free sizes
4 (edgeless), 3 (triangle with an isolate) and 3 (diamond). A Z3 run on the
exported CNFs agreed with every bitset decision. Both implementations of the
decision problem use the C++ maximal-clique list. The Python replay independently enumerates every vertex subset and checks
each candidate clique against the entire graph using
[`direct_is_free`](omega4_probe.py). It recomputes each maximum before
calling Z3 and also validates the returned control witnesses.

The calibration CSV uses one row per graph, sorted by order and then by edge
mask. Its SHA-256 is
`7ad02836e452d1cbe7cb485078da86681a53ca085a49bff39d273c1296996579`.
There are 1,100 lines including the header. Both runs used one thread and no
random seed, with a 60-second cap each. The bitset run took 0.003 seconds and
the SAT replay took 23.669 seconds. Both finished within the cap. The compiler
was GCC 14.2.0. The replay used Python 3.13.5 and Z3 4.13.3.0.

```bash
mkdir -p .scratch
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/search.cpp -o .scratch/erdos151-search
timeout 60s .scratch/erdos151-search calibrate > .scratch/calibration.csv
sha256sum .scratch/calibration.csv
timeout 60s python3 problem151/check_dimacs.py .scratch/erdos151-search .scratch/calibration.csv
```

For a fixed graph, send zero-based edge pairs on standard input. The two
modes return a free set or the decision on its existence, and a DIMACS
instance for the same decision.

```bash
printf '0 1\n1 2\n0 2\n' | .scratch/erdos151-search query 4 3
printf '0 1\n1 2\n0 2\n' | .scratch/erdos151-search dimacs 4 4
```

## Lean reductions

`Erdos151.transversal_compl_iff_free` and
`Erdos151.exists_free_iff_transversal_le` connect the fixed-graph decision
at threshold k ≤ n to the pinned `SimpleGraph.cliqueTransversalNumber`
definition. `Erdos151.neighborFinset_free` and
`Erdos151.degree_lt_of_no_free` justify the degree bound. The graph
inequality in `Erdos151.order41_witness_of_no_free_ten` takes 10 ≤ h as a
hypothesis. On setting h = H(41), that hypothesis comes from Angeltveit's
published bound. [Ramsey bound](https://doi.org/10.37236/12936)

With Lean 4.33.1 and the committed manifest, `lake build` and
`lake env lean Verify.lean` both returned success. The five declarations
above each use only `propext`, `Classical.choice` and `Quot.sound`.
The build also reported warnings on the inherited #137 and #963 placeholders.

## An elementary clique-number restriction

An order-41 graph with no free 10-set must be K₆-free. The following
paper proof supplies a prospective search constraint.

First, if β(F) ≤ b, then |V(F)| ≤ b(b+1). Every independent set and every
open neighborhood is free, so both α(F) and Δ(F) are at most b. A maximal
independent set dominates F. Its at most b closed neighborhoods each
have size at most b+1.

For a q-clique Q in a graph G with β(G) < k, omit one vertex from Q to make
W, and let R be the vertices outside Q anticomplete to W. The graph has
Δ(G) ≤ k−1, so each of the q−1 vertices of W has at most k−q neighbors
outside Q. Consequently |R| ≥ |V(G)|−q−(q−1)(k−q). A free set of G[R]
joins freely with W. A clique in W extends to Q, a global maximal clique
inside R would still be maximal in G[R], and the absence of cross edges
precludes a mixed clique. Thus β(G[R]) ≤ k−q.

Every graph on at least nine vertices has β ≥ 4. Otherwise, use the preceding
clique argument with k = 4 and q = 3 if it has a triangle. This gives
|R| ≥ |V(G)|−5 and β(G[R]) ≤ 1, hence |V(G)| ≤ 7. In the triangle-free case
a nine-vertex induced subgraph must have an independent four-set. Indeed,
in a triangle-free graph on six vertices a vertex of degree at least three
gives three independent neighbors. If all degrees are at most two, a vertex
has three nonneighbors, two of which are nonadjacent and join it in an
independent triple. Back at order nine, a vertex of degree at least four
gives an independent four-set, while one of degree at most two has six
nonneighbors and extends an independent triple there. The only remaining
degree sequence is 3-regular on nine vertices, impossible by parity.

Every graph on at least 14 vertices then has β ≥ 5. If β ≤ 4, deleting a
vertex's closed neighborhood leaves at least nine vertices. A free four-set
of that residual joins freely with the deleted center. Applying the clique
argument at n = 41, k = 10 and q = 6 gives |R| ≥ 15 and β(G[R]) ≤ 4,
a contradiction. The restriction agrees with the frontier described in
the external order-41 work. [External research record](https://github.com/edisonymy/erdos-lean-research/blob/main/research/campaign-dossier.md)
