# The 16- and 15-edge zero fibres

## Plan

Work from `b53c991` on draft PR #6. The target is the unique
13-zero profile under the [original no-free-ten condition](PLAN.md).
Use the earlier wedge exclusion of a 20-attachment fibre when
e(Z) ≤ 17. Classify the fibres with 21 attachments and use the
84–85 total budget before running any finite search.

The extremal order-19 residuals can be tested against their
published catalogue of eleven graphs. Verify its records from
their edges, then enumerate all six-slot cuts and retain their
13-vertex zero graphs and attachment degrees. Couple only
isomorphic zero graphs, with all permissible relabellings.
Use the same catalogue for any adjacent-slot equality case
that the stronger budget leaves at 15 zero edges. Replay the
finite calculation on one thread with a 30-second cap.

## Attachments and nonisolated owned slots

Write x_i for the number of Z–A_i edges, X for their sum,
and b(v) = 9−d_G(v) for a zero vertex's degree deficit.
The wedge result gives x_i ≥ 21 at both edge counts.
At x_i=21 there are exactly two possible distributions:

| Occupied slots | Sole users | Double users | Triple users |
| ---: | ---: | ---: | ---: |
| 5 | 5 | 8 | 0 |
| 6 | 6 | 6 | 1 |

Indeed, if u slots are occupied, the other 13−u vertices
cost at least twice each, so 21 ≥ 26−u. Equality at u=5
leaves only doubles. For u=6 the one extra incidence produces
one triple. Sole owners are distinct by the earlier injectivity
lemma.

An owned nonisolated slot a in A_i has a deficient owner v.
The anchor q_i sees only a among the vertices of N(v), and the
edge q_i a is not globally maximal because a has a neighbor
in A_i. This also makes q_i individually admissible for N(v).
Each vertex of N(v) sees at most one anchor, because this
profile has only singleton and empty traces. Any set of up to
three individually admissible anchors can be inserted together.
A maximal clique using two inserted anchors can have no vertex
of N(v) and would extend by the omitted anchor. A clique using
just one inserted anchor was already avoided by its individual
insertion.

Consequently a zero vertex with b(v) ≤ 2 can own nonisolated
slots in at most b(v) fibres. Otherwise choose b(v)+1 of their
anchors to obtain a free ten-set from N(v). Lean verifies the
simultaneous insertion lemma
`Erdos151.free_union_of_single_trace_insertions`.
This argument needs singleton traces for the one-anchor
condition. It applies equally to insertions of any free set
satisfying that condition.

## The 16-edge case

Here 84 ≤ X ≤ 85, so at least three fibres have 21 attachments.
The deficit sum on Z is 117−32−X. At X=85 it is zero.
Every owned slot is isolated and a 21-attachment fibre has
at most one unoccupied slot, so every such fibre is independent.
At X=84 all four have 21 attachments and the deficit sum is
one. A nonindependent fibre must contain a nonisolated owned
slot, since it has at most one vacant slot. The simultaneous
insertion bound allows that in at most one fibre. Hence in
either case there are three independent 21-attachment fibres.

Each of their induced residuals Z ∪ A_i has order 19,
free number at most six, and exactly 37 edges. The existing
order-19 count excludes K₄ at 37 edges. In the K₄-free case
the triangle-edge density bound excludes every triangle at
37 edges. Consequently each residual is one of the eleven
published minimum (3,7;19)-graphs.
[Order-19 bounds](PROFILES.md#order-19-also-forces-at-least-37-edges) · [Triangle-edge bound](SHARED_RESIDUALS.md#limits-of-the-14-edge-exclusion) · [Radziszowski and Kreher, Tables VI and VIII](https://www.cs.rit.edu/~spr/PUBL/paper14.pdf#page=14)

The [catalogue transcription](ramsey_37_19_37.hex) uses the
six hexadecimal words in Table VIII and the upper-triangular
bit order of the HEX-INC procedure on the preceding page.
The checker independently verifies 37 edges, triangle-freeness,
independence at most six, and pairwise nonisomorphism for all
eleven records. Completeness uses the published catalogue.

There are 111 six-slot cuts with independent slots,
21 crossing edges, positive zero attachment degrees, and
distinct sole owners. All 111 have six owners, so every
independent 21-attachment fibre is of the triple-user type.
They yield 43 isomorphism classes of zero graphs and 73
attachment-degree vectors on their chosen representatives.
The checker includes every isomorphism to each representative,
including its automorphisms. It tries each of the 167 unordered
triples of vectors with repetition. Every triple has a zero
vertex whose internal degree plus its three prescribed slot
degrees is already at least nine. The fourth saturated anchor
still needs an attachment there, exceeding degree nine.
Thus the 16-edge case is excluded. This certificate does
not need further matching or wedge restrictions on the
individual catalogue cuts.

## The 15-edge case

Set t = X−84. Then 0 ≤ t ≤ 3, at least 4−t fibres have 21
attachments, and the total deficit is 3−t. Every 21-attachment
fibre now needs an internal edge. Without one, its residual
would have 36 edges, below the order-19 bound. At least one
endpoint of that internal edge is owned, since the fibre has
at most one vacancy.

If every zero vertex had deficit at most two, the insertion
bound would permit at most 3−t such fibres. This contradicts
the required 4−t. Thus t=0 and one zero vertex has all three
units of deficit. All four fibres have 21 attachments. Each
has exactly five owners, since otherwise it could have at
most one nonisolated slot. Its only possible internal edge
joins the unique unoccupied slot to the slot of the deficient
owner. Therefore all four residuals again have exactly 37
edges and are triangle-free.

Across the same eleven catalogue graphs there are 31 cuts
with six slots inducing one edge, exactly 21 attachments,
positive zero attachment degrees, and distinct sole owners.
Each has six owners. There is no five-owner cut, so the
15-edge case is also excluded.

## Verification

The [finite certificate](sixteen_certificate.json) records
each residual's cut counts and the contradicting vertex for
each triple, by representative and six-slot cut. The replay
regenerates every cut, isomorphism, vector and witness.
It uses Python 3.13 on one thread and took under two seconds.
As a cross-check, nauty canonical labels independently gave
43 classes for the 111 induced zero graphs.

```sh
timeout 30s python3 problem151/sixteen.py --replay problem151/sixteen_certificate.json
lake build
lake env lean Verify.lean
```

Both Lean checks passed under the pinned toolchain and manifest.
The new declaration has only `propext`, `Classical.choice`
and `Quot.sound` in its import-time axiom report. The catalogue
dependency and finite exclusions remain external to Lean.

At this checkpoint only 14 edges remained open for the unique 13-zero profile.
The preceding 14-edge ledger still has 120 certified exclusions
and 144 unresolved graphs. The total of 79 excluded marked-K₄
profiles is unchanged.

The [next checkpoint](FOURTEEN.md) excludes the 14-edge case.
