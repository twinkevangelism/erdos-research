# Exclusion of the 14-edge zero fibre

## Scope and plan

Start from checkpoint `110261e` and the 264 retained order-13,
14-edge zero graphs. The existing arithmetic proofs settle
zero graphs with triangles. For the triangle-free family, use
the attachment budget to force strong local requirements on
nonisolated owned slots. Test the minimum residual catalogue
at 21 and 22 attachments before considering any larger
catalogue or joint SAT instance.

The finite check covers every six-vertex subset of each of
the eleven published minimum residual graphs. Cuts are
represented by bit masks and scanned in lexicographic order.
No quotient by slot symmetries or graph assignment search
is needed. Replay on one thread with a 30-second cap, using
the independent 23-attachment cuts as a positive control.
The existing 264-case ledger and its proof files are retained.

## Attachment counts

For the pure profile write x_i for the attachments of A_i,
X for their sum, and b(v) = 9 − d_G(v) for a zero vertex.
The wedge bound gives x_i ≥ 21. Set t = X − 84. Then
0 ≤ t ≤ 5 and Σ_v b(v) = 5 − t. The capacity vectors,
up to permutation, are obtained by adding 21 to each entry
of the following sorted excess vectors.

| t | Excess vectors |
| --- | --- |
| 0 | 0000 |
| 1 | 0001 |
| 2 | 0002, 0011 |
| 3 | 0003, 0012, 0111 |
| 4 | 0004, 0013, 0022, 0112, 1111 |
| 5 | 0005, 0014, 0023, 0113, 0122, 1112 |

If u slots have sole owners, the other 13 − u zero vertices
use at least two slots each. Thus max(0, 26 − x_i) ≤ u ≤ 6.
The multiplicities of the nonowners are obtained by adding
a partition of x_i − 26 + u to their baseline of two.
Each multiplicity is at most six and at most 6 − d_Z(v),
since d_R(v) ≤ 6. The arithmetic vectors impose neither
the common graph nor local adjacency. The contradiction
below eliminates all of them without a search over these
partitions. The density bound forces at least
max(0, 23 − x_i) internal edges in A_i.

## Triangle-free zero graphs

Let y_i count the owned slots of A_i incident with an
internal fibre edge. From the [simultaneous insertion
argument](SIXTEEN.md#attachments-and-nonisolated-owned-slots),
a zero vertex with deficit b ≤ 2 can supply at most b such
slots across the four fibres. Every zero vertex supplies at
most four, since it can own only one slot in each fibre.
At most one zero vertex can have b ≥ 3, since the deficit
sum is at most five. Therefore Σ_i y_i ≤ 6 − t.
This includes deficits three, four and five. The possible
one-unit loss comes only from a vertex of deficit three
owning a nonisolated slot at all four anchors.

We claim the following stronger local bounds.

**If x_i = 21, then y_i ≥ 3.** Suppose y_i ≤ 2. There are
at least five owners, at most one vacancy, and all internal
edges are supported on the vacancy and the nonisolated owned
slots. Density requires at least two edges. This leaves
exactly five owners, eight double users and no higher
multiplicities. The internal fibre graph has either two or
three edges on three vertices.

The residual R = G[Z ∪ A_i] is K₄-free in either case.
A K₄ cannot use three or more zeros because Z is triangle-free.
With one zero and three slots it would require a triple
attachment. With two zeros and two slots both zeros would
use exactly that slot pair. Since there is at most one
vacancy, it is a pair with an owner. The [occupied-pair
bound](SHARED_RESIDUALS.md#occupied-slot-matching-and-the-dense-equality)
allows at most one double user there. Finally the slot graph
is supported on only three nonisolated vertices.

If there are three internal edges, they form a triangle
and R has 38 edges. The triangle-edge density bound gives
at least 37 + ceil(3/2) = 39 edges. If there are two internal
edges, R has 37 edges, hence is triangle-free and belongs to
the eleven-record minimum catalogue. That catalogue has no
six-slot cut with 21 attachments, two internal slot edges,
positive attachment degrees and distinct sole owners.

**If x_i = 22, then y_i ≥ 1.** Otherwise all internal
edges are supported on at most two vacancies. There must
be one edge by density and hence exactly two vacant slots.
The residual has 37 edges and is triangle-free by the
order-19 bounds. None of the minimum catalogue cuts with
22 attachments and one internal slot edge has four owners.
In fact all 36 such cuts have six owners and two
nonisolated owned slots.

Together with the trivial bound at x_i ≥ 23 these yield
y_i + 2(x_i − 21) ≥ 3 at each anchor. Summing gives
Σ_i y_i ≥ 12 − 2t, while the deficit bound gives
Σ_i y_i ≤ 6 − t. This would require t ≥ 6, a contradiction.

## Coverage and verification

The 264 retained zero graphs include 31 with triangles.
All 31 have an existing exact attachment certificate.
The other 233 are triangle-free and the argument above
excludes their entire family, including the 144 unresolved
cases. It does not need any of the 86 earlier SAT refutations.
The ledger remains a historical record of those runs.

The catalogue completeness input is Radziszowski and
Kreher, Tables VI and VIII. The cut checker verifies all
eleven records from their edge bits, including independence
at most six and pairwise nonisomorphism, following the
[15–16-edge audit](SIXTEEN.md). It checks all three
attachment counts possible for a 37-edge residual with
e(Z) = 14. The original sparse catalogue supplies coverage
of the 264 input graphs up to isomorphism.
[Radziszowski and Kreher, Tables VI and VIII](https://www.cs.rit.edu/~spr/PUBL/paper14.pdf#page=14)

Python 3.13.5 replayed the cut and triangle checks in 1.72 seconds
on one thread. Regenerating the sparse catalogue with nauty 2.8.9
and the existing C++ checker reproduced both archived files. The
16 earlier 12–13-edge RUP proofs also replayed, as did the 15–16
and 17–18 certificates.

```sh
timeout 30s python3 problem151/fourteen.py
lake build
lake env lean Verify.lean
```

Both Lean commands passed. The declarations
`Erdos151.card_add_le_of_single_trace_insertions` and
`Erdos151.fourteen_attachment_budget` each use only
`propext`, `Classical.choice` and `Quot.sound`. The former
checks the cardinality conclusion for a free set of simultaneous
insertions and the latter checks the final arithmetic contradiction.
The structural slot argument and the finite computations are external
to Lean.

Thus the unique 13-zero profile is excluded at every
admissible edge count. The total becomes 80 of 92
marked-K₄ profiles. The order-41 case remains open.
