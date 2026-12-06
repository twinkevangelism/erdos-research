# Deficit coupling at exclusive saturated anchors

## Plan

Start with the eight shared-trace profiles after the
[pure exclusions](WEDGES.md). For every preceding open edge
count, classify the aggregate possibilities at anchors whose
six support vertices all have singleton trace. Combine
their nonisolated owner demand with the degree deficit
on the common zero fibre. Use minimum residual cuts at
orders 20, 21 and 22 and the triangle-edge inequality
for one edge above minimum. Reuse the weighted row
certificate as a second stage. Enumerate only support
statistics and zero-vertex incidence rows. Use one thread
and a 90-second cap, beginning with the zero order-16
single-doubleton profile at 28 and 29 edges.

## Exclusive-anchor deficit inequality

An exclusive saturated anchor has no shared support slot.
Its link is the anchor triangle disjoint from a pure
six-vertex fibre, so the eight local shapes still apply
even when other anchors have shared slots. For any subset
J of at most three exclusive saturated anchors, write
y_i for the number of nonisolated owned slots. At every zero
vertex v the anchors assigning it such slots are individually
admissible for N(v), as before. Their traces on N(v) are
disjoint because the supports are exclusive. They form a
free set as a proper subset of Q, so the insertion lemma
gives

    Σ_{i ∈ J} y_i ≤ Σ_{v ∈ Z} (9 − d_G(v))
                 = 9|Z| − 2e(Z) − X.

Here X counts actual exterior attachment edges once.
Unlike the all-four budget, this inequality uses the
degree deficit with no loss for larger b.

For given e(Z), classify each exclusive support by
(x,u,y), the attachment, owner and active owner counts.
At minimum residual density use every six-slot cut in
the corresponding minimum catalogue. At greater
density use the wedge cap on double users, the six
residual degrees and the pure shape possibilities.
One edge above minimum a triangle would violate the
triangle-edge bound, so three slot edges need four
nonisolated slots. At residual order 20 the strengthened
K₄ proof in [the prior checkpoint](WEDGES.md#family-exclusions-and-pure-degree-budgets)
gives at least 46 edges for any residual containing a K₄,
justifying both densities 44 and 45. At 21 and 22 the
existing proof excludes K₄ altogether.

For each finite option set and integer slopes k and j,
minimize y + kx + ju over those options. With the
deficit inequality, this supplies a linear bound on
the total attachment and owner counts in the shared
row model. The option set includes all actual choices.
At nonminimum density it can overcount choices by
retaining only a lower bound on y, which gives valid
lower bounds for this minimization.

## Results

The replay certifies 16 of the 29 edge counts on the
eight remaining profiles. Four profiles are completely
excluded, bringing the total to **88 of 92**. The remaining
profiles and edge counts are as follows, in trace-mask order.

| Profile | Open zero edge counts |
| --- | --- |
| `[4,5,1,5,1,0,0,6,0,0,0,0,0,0]` | 20–22 |
| `[5,5,0,5,0,0,1,6,0,0,0,0,0,0]` | 22 |
| `[5,5,0,5,0,1,0,5,1,0,0,0,0,0]` | 20–23 |
| `[5,5,1,6,0,0,0,6,0,0,0,0,0,0]` | 14–18 |

The first target from the prior handoff, with 16 zeros
and 28 or 29 zero edges, also has a short degree argument.
Its two degree-eight anchors have four exclusive
singleton slots each. Their order-20 singleton
residuals require at least 43−e(Z) crossings per fibre
since each has at most one internal edge. The two
exclusive saturated supports need at least 27 each.
Thus the available deficit plus the excess of the two
saturated attachment counts above 27 is at most four,
even before charging any attachment to the shared slot.

At e(Z)=28, for x=27 or 28 the support needs five or
four internal edges, respectively. The maximum vacancies
are one or two, yielding y≥4 or y≥2. At x=29, y=0
would put three edges on at most three vacancies, forming
a triangle in a minimum order-22 residual of size 60.
So y+(x−27)≥3 for each exclusive saturated support,
which exceeds four when summed. At e(Z)=29, the same
analysis yields y+(x−27)≥2 with equality possible only
at x=29 and y=0. At x=28 a putative y=1 again requires
a triangle in a minimum residual. At x=29 and y=0 the
support needs exactly two edges, since three edges on
the vacancies would give a triangle in a 61-edge residual.
The unique minimum order-22 graph has no six-slot cut
with two slot edges and 29 crossings satisfying positive
attachment and sole-owner injectivity. This rules out the
equality. The weighted replay also covers this argument
through the same cut table.

Python 3.13.5 and CLP 1.17.10 generated the certificate
in 7.28 seconds on one thread. The replay checks integer
weights only. It verifies the minimum graph records at
orders 20–22 with the published counts and checks every
six-slot cut. The order-22 record is from the House of
Graphs. The new combinatorial counting and all finite
certificates are external to Lean.
[Radziszowski and Kreher, Table VI](https://www.cs.rit.edu/~spr/PUBL/paper14.pdf#page=12) · [House of Graphs catalogue](https://houseofgraphs.org/meta-directory/minimal-ramsey)

```sh
timeout 90s python3 problem151/profile_exclusive.py > .scratch/profile-exclusive.jsonl
timeout 30s python3 problem151/profile_exclusive.py --replay problem151/profile_exclusive_certificates.jsonl
```

## Shared-slot follow-up plan

Only the 13 surviving edge counts enter this pass. Group
a zero vertex's individually admissible anchors by their
sole attachment slot. Distinct groups can be inserted
together, and the repeated slot groups can be charged by
the actual trace counts of the zero row. Test the new
linear inequalities for all nonempty subsets of saturated
anchors. At shared supports retain the weaker general
link edge cap and triangle-free minimum cuts. Use only
the existing row domains and the same single-thread
90-second cap.

## Shared-slot deficit inequality

For a zero vertex v and a saturated anchor i that assigns
v a nonisolated owned slot, q_i is individually admissible
for N(v). The proof does not require the slot to have
singleton trace. The sole support slot is the only neighbor
of q_i in N(v), and its neighbor within the support extends
the edge to a triangle.

Take any proper subset J of the marked clique. Group the
admissible anchors in J by their actual sole support slot
and take one representative from each group. The
representatives are free since they form a proper subset of Q.
No vertex of N(v) sees two representatives, by the
distinction of their sole slots. The simultaneous insertion
bound therefore limits the number of groups to the deficit
b(v). If all four anchors are used, the number of groups is
still at most b(v) when b(v) ≤ 2, by taking b(v)+1 proper
representatives. It is at most 4b(v)/3 for b(v) ≥ 3 since
there are at most four groups.

For a zero row write r(v,J) for the total number of repeated
uses of a sole slot among anchors in J, even if the slot is
isolated. This is determined by trace counts. For each
trace mask m where the row has exactly one neighbor, let
k count the anchors in J∩m with total support degree one.
The contribution of that mask is max(0,k−1). Distinct
trace masks correspond to different slots. Removing the
isolated assignments can only decrease the repetitions.
Combining these facts yields

    Σ_{i ∈ J} y_i ≤ Σ_v b(v) + Σ_v r(v,J)               (|J| ≤ 3)
    3Σ_{i ∈ J} y_i ≤ 4Σ_v b(v) + 3Σ_v r(v,J)            (|J| = 4).

This grouping argument works for an arbitrary marked
maximal clique and a free-set threshold K when at most
|Q|−1 anchors are selected. Use the deficit K−1−d_G(v).
It does not require the marked clique to be maximum.
The Lean declaration
`Erdos151.card_add_le_of_distinct_sole_insertions`
checks the insertion bound for representatives with
distinct sole neighbors and a free inserted set.

A small control shows why counting distinct slots matters.
Outside Q, take a zero v adjacent only to a shared slot a
with trace {1,2}. Give a a neighbor of singleton trace 1
and another of singleton trace 2. Use no other exterior
edges. Both anchors are admissible individually for N(v),
and each owns the same nonisolated slot there. Inserting
both produces the globally maximal triangle {q₁,q₂,a}.
Direct enumeration of the maximal cliques confirms the
control.

Apply the exact same local option classification as at
exclusive supports, with two adjustments. Use the support
edge cap after subtracting its fixed spokes to the other
anchors, and count the minimum number of nonisolated
slots in any K₄-free support graph with the given number of
edges. At one edge above minimum use the triangle-free
bound on that slot count. At minimum, the catalogue cut
also records the number of internal slot edges. The
resulting option domain is a superset, since it allows
every minimum cut meeting the edge cap regardless of
whether its slot graph can coexist with the fixed spokes.
For the nonminimum cases it suffices to lower bound the
number of nonisolated owners.

As a control, direct enumeration of every six-vertex graph
with at most six edges reproduced the mixed support
slot-count minima both with and without triangles.

The integer certificate combines these per-support
bounds with the shared-slot deficit inequalities and
existing zero-row constraints. It excludes all 13 edge
counts of the last four profiles. Python 3.13.5 and
CLP 1.17.10 proposed weights in 11.78 seconds on one
thread. Replay uses integer arithmetic and no solver.

```sh
timeout 90s python3 problem151/profile_shared_slots.py > .scratch/profile-shared-slots.jsonl
timeout 30s python3 problem151/profile_shared_slots.py --replay problem151/profile_shared_slot_certificates.jsonl
```

All 92 marked-K₄ incidence profiles are now covered.
See [the coverage audit](CLIQUE4.md) for the full argument
and remaining clique-number case.
