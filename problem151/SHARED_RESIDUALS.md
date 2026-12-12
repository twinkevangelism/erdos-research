# Shared support residuals and the 14-edge zero graphs

The [next checkpoint](EIGHTEEN.md) excludes the full 17- and 18-edge ranges. The counts below describe this earlier pass.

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

## Baseline replay and encoding audit

The old arithmetic leaves e(Z) ≤ 18 in the 13-zero profile.
Each saturated anchor requires at least 20 edges to Z, and
all four singleton fibres are disjoint. So 2e(Z) ≤ 9·13−80.
The earlier written exclusions and the reproduced sparse
catalogue and 16 RUP proofs establish the lower end, e(Z) ≥ 14.
The regenerated 14-edge stage agrees byte-for-byte with the
previous 264 retained graph6 records. These are representatives
up to isomorphism from the complete degree-bounded input.
The new 264-case ledger also records their nauty canonical
labels separately.

The original joint encoding uses the actual graph edges as
variables. Its residual degree and density bounds apply to the
induced singleton residuals. Its local choices inside six-slot
pure fibres follow the previously checked eight link types.
The sole-neighbor implications follow from saturated free
neighborhoods. Clique indicators enforce edges and exclude
every one-vertex extender in the indicated scope. It suffices
to set an indicator when a maximal clique is used in a clause.
An induced free seven-set lifts to an ambient free seven-set,
and adjoining the three selected anchors explains the residual
cuts. Symmetry breaking sorts within trace classes and within Z
by degrees invariant under the relevant relabellings. It does
not fix either order independently of the graph.

The old fixed-zero separator used independent four-, five-
and six-sets, singleton residuals, and lacked saturation cuts
between zero vertices. The strengthened full CNF makes fixed
zero edges constants, includes full support residuals, and uses
all locally free four-, five- and six-sets in Z. For each
saturated zero vertex u, every nonadjacent zero v needs a common
neighbor with u. One common neighbor forces a lone edge at v.
These conditions follow by applying the earlier saturation
lemmas to N(u). They apply before searching any zero-to-slot
incidences.

## One-vertex attachment masks

For any exterior w with nonempty trace, β(G[Z ∪ {w}]) ≤ 6 by
the full-support argument, using any anchor seen by w. This is
a necessary restriction on the actual mask M = N(w) ∩ Z.
The domain of possible masks, given β(G[Z]) ≤ 6, can be checked
without choosing other exterior edges.

- For each free six-set S in G[Z], the graph on Z plus w must
  contain a maximal clique in S ∪ {w}. A clique containing w
  has the rest of its vertices in a maximal clique of G[M],
  counting singletons there. Every S needs to contain one.
  If a six-set already contains a maximal clique of Z, that
  clique either survives or extends to w inside the seven-set.
- A new vertex can also free a seven-set S wholly within Z.
  It does so exactly when all original maximal cliques contained
  in S lie within M. Take their union U_S and forbid U_S ⊆ M.
  A direct control found this case during the audit of the
  first attachment screen. The first screen was necessary
  and the second makes the single-vertex test exact up to
  the independent degree restrictions.

In the 13-zero case, a zero vertex v needs s_i(v) ≥ 1 slots
at each anchor i. If x_v is its total number of exterior
neighbors and u_v is the number of its sole attachments,
then x_v ≥ 8−u_v. Each sole attachment is a globally lone
edge, so v must be isolated in the Z-neighborhood mask of
that exterior slot. Therefore

    4 ≤ x_v ≤ 9−d_Z(v),
    x_v + number of its attachments isolated in their masks ≥ 8.

In particular d_Z(v) ≤ five, and if it equals five then all
four attachments must be lone. The integer certificate uses
positive weights on these componentwise capacities and applies
to all 24 traced vertices. The exact whole-seven-set option
shrinks the mask domains and certifies the same 34 exclusions
as the first pass. A fixed-graph oracle confirmed 78 controls
for the exact one-vertex test.

The retained-clique requirement has a joint version. Each
seven-set of Z must contain an original maximal clique that
survives **all** the exterior extensions, since it could
otherwise be joined to an anchor triple. One cheap clause
per seven-set uses global-maximality indicators only on its
existing maximal cliques. In a one-fibre relaxation these
indicators may use that fibre as their scope. The strengthened
joint-retention pilot used all four fibres and gave one new
checked refutation beyond the other runs.

## Occupied slot matching and the dense equality

At a saturated anchor, every zero vertex sees at least one
of six support slots. Say a slot is occupied if a zero vertex
uses it as its sole attachment. The sole users are distinct
and attach by lone edges. If an exterior-link slot is occupied
by an owner u, a zero neighbor of u cannot use that slot.

Let U denote the set of u owners at one anchor. A zero that
uses exactly two slots must be assigned to one of these
types of slot pairs:

- Two occupied slots can be used by at most one double user.
  That user is nonadjacent to both owners. The owners must
  form a globally lone edge, hence a lone edge already in Z.
- One occupied slot and one unoccupied slot can be used by
  at most one double user. It must miss the occupied owner.
- Two unoccupied slots can be used by at most two double users.

For any pair H of slots, the double users can be kept free
with N(i) − H because they share a neighbor in H. If H has
an occupied slot, its owner can also be kept with the
double users via that same neighbor, leaving room for just
one. When both are occupied, the two owners are anticomplete
to the double user. If the owners did not form a lone edge,
the resulting free triple could be kept with N(i) − H.
This proves the two-owner rule. It also explains why dropping
the global-lone requirement down to Z gives a sound necessary
test. The matcher agreed with direct enumeration of all 512
bipartite graphs on two three-vertex sides.

If a fibre has x attachments in all, the n−u nonowners
have at least two attachments and each nondouble among them
needs at least one more. Thus at least 3n−2u−x nonowners
must fit the slot pairs. Compute a maximum bipartite matching
of nonowners into the available pairs, using two copies of
each empty pair. At least one anchor in the pure profile
has x ≤ floor((117−2e(Z))/4). Also each degree-five zero
must appear in every owner set because it has four exterior
edges in total. These are inexpensive zero-only checks.
Transmission to a saturated anchor is sound even with mixed
traces. The averaging across anchors requires disjoint fibres
or explicitly counting trace multiplicities.

For e(Z) = 18 write u_i for the number of owners at anchor i,
s_i(v) for a zero's slot degree, and b(v) = 9−d_G(v).
The exact capacity identity is

    Σ_i (6−u_i) + Σ_{i,v} max(0,s_i(v)−2) + Σ_v b(v) = 1.

Every zero v must occur in at least max(0,d_Z(v)−1) of the
four owner sets, since the other anchors cost at least two
edges apiece. These lower counts sum to 23 plus the number
of isolated zeros. Thus the four packed owner masks can
exceed the lower counts only once. For each candidate owner
set U compute its best-case attachment cost using the
matching. Sum pairs of owner masks with base-eight digits
and keep the cheapest cost for each pair sum. Exact matching
of two pair sums to each admissible total then tests the full
four-anchor occurrence budget of 81. The computation permits
repeating owner sets at distinct anchors, so it is a necessary
condition for every labelling.

The same identity implies that all four singleton fibres are
independent at e(Z)=18. An owner of degree nine has a saturated
neighborhood, and the corresponding anchor has only one
neighbor in that neighborhood. The anchor–slot edge is then
lone, making that slot isolated in its fibre. In each fibre,
the number of unoccupied slots plus owned slots whose owners
have degree below nine is at most one. An internal edge
would require two such slots.

For any independent S ⊆ Z and independent I ⊆ B_i, let
N_lone(S) be the slots with a globally lone edge to S.
Set T = I − N_lone(S). If |S| + |T| ≥ 7, a seven-set of
S ∪ T is free. Indeed, every maximal clique in a union of two
independent sets would have to be a lone crossing edge. The
three selected anchors then yield a free ten-set by the
support extension. Hence

    |I ∩ N_lone(S)| ≥ |S| + |I| − 6.

When |I|=6, this is Hall's condition on every subset of S.
In particular, at e(Z)=18 each independent zero set must have
lone-edge matchings into all four fibres. Lean verifies
`Erdos151.lone_crossing_of_nonfree_union_indep`, the general
crossing assertion used here. The quantitative matching and
counting arguments are written and checked computationally
where applied.

## Limits of the 14-edge exclusion

The [264-case ledger](zero14/cases.jsonl) records the input
and canonical graph6 strings, each attempted relaxation,
solver times, restrictions, proof availability and dependencies.
The proof replay binds every stored proof to the SHA-256
digest of its exact reconstructed CNF.

| Stage | Checked cases | Result |
| --- | ---: | --- |
| Exact one-vertex domain and weighted capacities | 264 | 34 exclusions |
| Full joint model, six seconds per solve | 230 | 81 UNSAT outputs and 149 timeouts |
| One-fibre model, three seconds per solve | 264 | 61 UNSAT outputs and 203 timeouts |
| Tight density on 20 hard cases | 20 | 2 UNSAT outputs and 18 timeouts |
| Joint retention on the same cases | 20 | 2 UNSAT outputs and 18 timeouts |

The layers overlap. The union of all proof replays certifies
86 distinct cases beyond the 34 attachment certificates,
for **120 of 264 excluded**. Each of the other 144 reached a
solver cap in the tested models. There was no full-graph
model meeting the constraints, and no counterexample.
Two initial proof-generation timeouts recovered with
CaDiCaL 1.9.5 in place of Glucose4. Their trimmed proofs
also replay using reverse unit propagation only.

The density retry uses an equality refinement. If a residual
of order 19 with β ≤ 6 is K₄-free, let t be the number of its
edges lying in triangles. Bikov's degree theorem yields
a triangle-free spanning graph meeting every original
maximal clique. Keep the color with fewer triangle edges
and all lone edges. The spanning graph has independence at
most six and at most e(R)−ceil(t/2) edges, so
e(R) ≥ 37+ceil(t/2). If a K₄ is present, the written
order-19 argument gives e(R) ≥ 38. The two conditional
bounds are inexpensive at 37, 38 and 39 edges. Their
two new refutations complement the retention layer.
[Bikov, Theorem 8.2](https://arxiv.org/abs/1604.03716) · [Radziszowski and Kreher, Table VI](https://repository.rit.edu/article/640/)

## Denser catalogue calibration

The old 15–18-edge count is an upper envelope before the
new degree-five cap. A complete deterministic nauty partition
`1/64` restricted to degree at most five and 17–18 edges
gives the following envelope. These are exact counts for
that partition only. The split is unbalanced, so the counts
do not estimate the global number of survivors.

| e(Z) | Degree-five graphs in partition | Survive the old zero-only tests | Also survive one-anchor matching | Also survive exact four-anchor occurrence matching |
| ---: | ---: | ---: | ---: | ---: |
| 17 | 25,579 | 2,343 | 1,552 | Pending |
| 18 | 128,080 | 12,383 | 8,870 | 2,275 |

The 18-edge combined matching screen checked 12,383 cases
in 122 seconds with four independent workers. It excludes
10,108 within the partition. The degree-five class `1/1024`
pilot at 15–18 produced 1,902 records, all at 15 or 16 edges
and all with independent seven-sets. It does not cover
either full edge count.

Because at most one anchor at e(Z)=18 can exceed 20
attachments, there is an independent six-slot fibre with
exactly 20 attachments. Once its owner set and matching
are fixed, its residual on 19 vertices is determined.
A pilot took 128 of the remaining 18-edge graphs in
catalogue order and enumerated at most 600 assignments of
the slot-pair matching for each. All 128 reached that cap.
Each tested assignment violated the residual degree bound
or had a free seven-set. The assignment count makes direct
enumeration of this layer unattractive. The Hall constraints
or a proof-producing matching model can target the same
bottleneck without listing every permutation.

## Reproduction and scope

The checkpoint preserves the draft PR base and the pinned
toolchain. Both `lake build` and `lake env lean Verify.lean`
passed. The cached Formal Conjectures dependency produced
a warning limited to its local `AGENTS.md` edit. The three
new Lean declarations use only `propext`, `Classical.choice`
and `Quot.sound`. All finite catalogue and SAT conclusions
are external to Lean.

The tools and input catalogue are from the [previous
checkpoint](REALIZABILITY.md). The sorted full 14-edge run
took 8 minutes 43 seconds wall time with four independent
single-thread solver workers and no random sampling. The
new ledger contains measured per-case times. Proof files
contain trimmed clauses and use gzip. The alternate proof
runs use PySAT's `cd195` backend. The solver choice does
not change the recorded DIMACS instance.

```sh
mkdir -p .scratch
python3 problem151/attachment_masks.py problem151/zero13/sparse-survivors.g6 --replay problem151/zero14/attachment.jsonl
python3 problem151/certify14.py /path/to/drat-trim --replay problem151/zero14/rup.jsonl --workers 4 --seconds 25
timeout 720s python3 problem151/search14.py problem151/zero14/attachment.jsonl --workers 4 --seconds 6 > .scratch/full14.jsonl
timeout 300s python3 problem151/residual14.py problem151/zero13/sparse-survivors.g6 --fibres 1 --workers 4 --seconds 3 > .scratch/one14.jsonl
nauty-labelg -q problem151/zero13/sparse-survivors.g6 .scratch/canonical.g6
set -o pipefail
nauty-geng -D5 13 17:18 1/64 | .scratch/zero-lone-audit --survivors > .scratch/dense.g6
python3 problem151/zero_slot_matching.py --edges 17 --workers 4 .scratch/dense.g6 --replay problem151/zero14/dense-e17-class1-64.jsonl.gz
python3 problem151/zero_slot_matching.py --edges 18 --dense-equality --workers 4 .scratch/dense.g6 --replay problem151/zero14/dense-e18-class1-64.jsonl.gz
python3 problem151/dense_fibre.py problem151/zero14/e18-fibre-pilot.g6 --limit 600 --replay problem151/zero14/e18-fibre-pilot.jsonl
```

At this checkpoint the 13-zero profile was open at 14–18 edges. The immediate
mathematical bottleneck at 14 is realizing six slot neighborhoods
with few edges while all free zero sets retain appropriate
maximal cliques. At 18 the exact occurrence packing greatly
shrinks the candidate space, while the remaining perfect
matchings within a fibre still need global compatibility.
The clique-number-three lane remains separate.
