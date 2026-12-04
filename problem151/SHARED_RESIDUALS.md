# Shared support residuals and the 14-edge zero graphs

## Plan

Resume issue #3 and PR #6 at `4bfd4a5`. The target is still a
41-vertex graph with no ambient free ten-set. See the
[pinned statement and Ramsey implication](PLAN.md).
The 75 certified profile exclusions and 16 fixed-zero RUP
certificates are replay inputs. The independent clique-number-three
and oracle lanes remain separate.

First use the full exterior support of an omitted anchor in
place of its singleton fibre. Check the resulting degree and
density restrictions on all 17 profiles. For a fixed zero graph
precompute the neighbourhood masks that can attach even one
traced vertex. Couple those masks with actual degree capacities
before building a full shared-adjacency SAT instance. Retain
component and independence statistics, the old result for each
graph, and separate mathematical, solver-only and replayed results.

Cover all 264 retained 14-edge graph6 records in deterministic
catalogue order. Start with inexpensive necessary screens and
then test every remainder in the fixed-zero framework. Allow
four independent solver workers, one thread per case, an initial
six-second cap per case and a 12-minute total budget for this
pass. Use the 12-edge survivors and small path/cycle graphs as
controls. Handle 15–18 edges with structural screens or small
calibrations. Any UNSAT claim requires a replayable proof or a
separate exact finite certificate.

## Reduced shared-fibre experiment

The full encoding has a large block of variables for edges between
singleton fibres. The density, mixed-clique and occupied-slot
conditions need none of these variables. Test the relaxation on the
four fibres and their common zero graph, also testing a single
representative fibre at the average attachment budget. This isolates
compatibility of the four residuals from global maximality tests
involving edges across the fibres. Rebuild either model from graph6 and
the chosen layer. Use a four-second cap and four workers for an initial
batch, with a six-minute total cap.

## Full-support residuals

Let Q be a marked clique, let P ⊆ Q be selected anchors, and let
i belong to Q − P. A set S outside Q can be enlarged by P while
preserving freeness if each vertex of S either sees i or misses
all of P. Indeed, a maximal clique in S ∪ P would have to contain
a vertex of P. Its vertices in S then see i, and every vertex of
P also sees i. The clique extends to i. Lean verifies the general
extension as `Erdos151.free_union_anchor_support` and the
marked-clique specialization as `Erdos151.free_union_erase_anchor`.
Both import-time axiom reports list only `propext`,
`Classical.choice` and `Quot.sound`.

For P = Q − {i}, take the full residual R_i = G[Z ∪ B_i], where
B_i is the entire exterior neighborhood of i. Every free set in
this induced graph is ambient-free. Hence β(R_i) ≤ 6, including
when B_i contains shared slots. If r_i = |Z| + |B_i|, every
residual degree lies between max(0,r_i−18) and six. The density
bounds for orders 19–22 from [the earlier proofs](PROFILES.md)
apply to R_i. For a degree-nine anchor, e(B_i) is at most six
minus the number of fixed spokes from B_i to the other anchors.
This follows by subtracting the anchor triangle and its spokes
from the nine-edge cap on the link. At degree seven B_i is
independent by the earlier link argument.

Write x_i for edges Z–B_i and U_i for the resulting bound on
e(B_i). For a density lower bound L_i and e = e(Z), use

    max(L_i−e−U_i, 2(L_i−e)−6|B_i|, |B_i| max(0,r_i−18)−2U_i) ≤ x_i
    x_i ≤ 6|Z|−2e.

The parallel inequalities on shared trace counts apply to the
same zero rows. Replaying positive-integer certificates checks
60 edge counts and excludes **four of the 17 profiles**. The
excluded profiles include both remaining three-doubleton
patterns and two other multitrace patterns. The new total is
**79 of 92 marked-K₄ profiles excluded**. A separate test
imposing all smaller selected-anchor residual degree bounds
replayed the same tally and found no additional exclusions.

```sh
timeout 30s python3 problem151/shared_residuals.py --replay problem151/shared_residual_certificates.jsonl
timeout 90s python3 problem151/shared_residuals.py --partial-anchors > .scratch/shared-partial-certs.jsonl
lake build
lake env lean Verify.lean
```

CLP 1.17.10 proposed weights. The checker uses integer
arithmetic alone and starts from the same 17 profile identifiers.
