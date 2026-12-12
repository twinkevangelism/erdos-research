# The 18-edge equality family

The [next checkpoint](SIXTEEN.md) also excludes 15 and 16 zero edges.

## Plan

Work on issue #3 and draft PR #6 from `dd336de`. The target is the
unique 13-zero marked-K₄ profile at exactly 18 internal zero edges,
under the [original no-free-ten condition](PLAN.md). Keep the
independent clique-number-three work separate.

Use the 81-attachment capacity to select a 20-attachment fibre.
Prove a wedge inequality for its occupied-slot matching before
generating graphs. If tight, enumerate the owner graph and all
wedge choices, rather than the large ambient zero catalogue.
A covered construction must pass the definition-level fixed
19-vertex residual oracle. If some survive, use their cheap
fibre options in a four-anchor exact pack or a proof-producing
joint CNF. Preserve exact domains, independent checks and stop
at a short wall cap before widening scope.

## The wedge inequality

At least three anchors have only 20 attachments. Fix one such
fibre. It has six owners U and seven nonowners X, each assigned
to a distinct edge of a graph F on U. The graph F has seven
edges, each globally lone in G. Its endpoints are the owners
of the two slots used by the corresponding x in X. Thus x
misses both its assigned owners.

If x uses uv and y uses uw, then at least one of xw and yv
is an edge of Z. Otherwise {x,y} is free because any edge
xy extends by their shared slot, and {v,w} is independent
because uv is lone. The two pairs are anticomplete. Their
free union hits just three slots in the fibre, so it can be
joined to the remaining three slots and the three other
anchors. This would give a free ten-set. Each crossing edge
xw can pay for at most one such wedge. If x uses uv, then w
cannot be adjacent in F to both u and v, as uv is lone.

The seven edges of F force at least ten wedges, by summing
choose(d_F(u),2) at fixed degree sum fourteen. There are
therefore at least ten U–X edges. There is at least one edge
in X, since its order is seven. The 18-edge budget forces
e(Z[U]) = 7, e(U,X) = 10, and e(Z[X]) = 1. The owner
degrees are exactly 3,3,2,2,2,2. Each wedge has exactly
one crossing witness. This describes all ten crossing edges.

The triangle-free F is connected because minimum degree two
requires each component to have at least four vertices.
Suppress the degree-two paths. The two degree-three vertices
are linked by three paths, or each lies on a disjoint cycle
joined by a path. Two disjoint cycles need at least eight
vertices, so F is a theta graph. The lengths of its three
paths sum to seven. Simplicity and the absence of triangles
leave (1,3,3) and (2,2,3).

The fibre is independent by the earlier equality argument.
In its 19-vertex residual, any triangle uses the unique edge
of X. Within Z this is because every edge of F is lone.
A triangle involving a slot must use two nonowners, since
the owner–slot edge is lone and there are no slot edges.
Thus the residual is K₄-free. It has 38 edges and maximum
degree at most six. The triangle-edge density bound makes it
triangle-free. In particular, the endpoints of the unique
edge in X have disjoint assigned owner edges and no common
owner neighbor. [Density argument](SHARED_RESIDUALS.md#limits-of-the-14-edge-exclusion)

Label the seven vertices of X by the edges of F. Each wedge
independently chooses which of its two incident nonowners
sees the opposite owner, and there is one edge in X. This
is a direct labelled construction with at most
2 · 2^10 · choose(7,2) = 43,008 inputs. Labelling the six
owners by one of the two explicit theta models covers every
candidate up to isomorphism.

## The 17-edge exclusion

The wedge count needs freeness of the retained six vertices
of N(i). It applies even if the six-slot fibre is not
independent. In this profile a 20-attachment fibre therefore
forces at least 7 + 10 + 1 = 18 edges in Z. At 17 edges
there are at most 117−34 = 83 attachments. Each fibre
requires at least 20, so some fibre must have exactly 20.
This is a contradiction. More generally, below 18 each
fibre needs at least 21 attachments, which bounds e(Z) by 16.

## Independent sets and uniqueness of the owner set

For a given wedge orientation, leave X edgeless temporarily.
A subset S of Z with fewer than |S| slots in its neighborhood
can be augmented by the unused slots to an independent
seven-set if S is independent. Thus the single edge later
put in X must lie inside every deficient independent S.

The Hall test can instead run over just subsets T of X. Let
Y be the union of their assigned owner edges and let N be the
owner vertices adjacent to T in Z. Any independent owners
outside Y add an equal number of slots and vertices. Owners
in Y add vertices without adding slots. The deficiency
condition is therefore |T| + α(F[Y − N]) > |Y|. Intersect the
deficient T. The new edge's endpoints must lie in that
intersection and satisfy the two triangle-free conditions.

| Theta path lengths | Orientations | Rejected by loneness | Rejected by deficiency | Rejected by triangle avoidance | Retained constructions |
| --- | ---: | ---: | ---: | ---: | ---: |
| (1,3,3) | 1,024 | 1,008 | 6 | 0 | 10 |
| (2,2,3) | 1,024 | 896 | 96 | 8 | 24 |

The counts use labelled constructions so there is no need
to rely on graph-isomorphism software for coverage. A separate
pass enumerates all independent zero sets directly and agrees
with the deficiency test on all 144 orientations surviving
the loneness condition.

For each of the 34 remaining constructions, search for a
second possible owner set. An alternate set must have six
vertices, contain all degree-five vertices, induce seven
lone edges of internal degrees 3,3,2,2,2,2, and leave exactly
one edge outside. There are 24 alternate masks satisfying
these checks, counted with their labelled constructions.

For each alternate set, use seven variables per nonowner,
one per possible assigned edge. Each nonowner must be
assigned exactly one edge. Its owner neighbors must avoid the
assigned endpoints and each must be adjacent to an endpoint
in F, because every crossing edge pays for a wedge. Distinct
nonowners need distinct edges. If two assigned edges meet,
the nonowners must be nonadjacent and exactly one of the
two opposite crossing edges must occur. Encode the latter
conditions as binary incompatibilities. All 24 small CNFs
have UNSAT certificates, with 38 RUP additions in total.
The checker regenerates every alternate mask and every
clause, then checks reverse unit propagation using only
integer literals. No SAT solver or enumeration of full
fibre assignments is needed for replay. DRAT-trim separately
checks the 20 nontrivial formulas. The other four contain an
empty clause. The earlier fixed-graph oracle also confirms no
free seven-set in each of the 34 retained labelled residuals.

This forces the same six owners at all three or four
20-attachment anchors. A zero of internal degree d belongs
to at least d−1 owner sets, since each nonownership costs
at least two attachments and the total graph degree is at
most nine. In 32 constructions a nonowner has d ≥ 3,
requiring at least two owner appearances when only one is
available. In the other two constructions, the six
degree-two nonowners and two degree-five owners all need
slots in the fourth fibre. Eight required owners exceed
the six slots. This completes the 18-edge exclusion.

## Verification and reproduction

The wedge crossing assertion is formalised as
`Erdos151.cross_edge_of_shared_slot_and_free_remainder`.
It states the obstruction for an arbitrary free remainder
under the indicated adjacency and cardinality hypotheses.
The imported declaration depends only on `propext`,
`Classical.choice` and `Quot.sound`. The theta classification,
density argument and finite certificates are checked separately.

The recorded run used Python 3.13.5 on one thread. Certificate
generation used PySAT 1.9.dev25 with Glucose4. Both certificate
generation and replay finished in under one second. The
matching replayer is solver-independent. The formal commands
`lake build` and `lake env lean Verify.lean` use the pinned
toolchain and manifest.

```sh
python3 problem151/eighteen_theta.py --replay problem151/eighteen_theta_certificate.json
python3 problem151/eighteen_theta.py --audit
python3 problem151/eighteen_theta.py --certify > .scratch/e18-theta-certified.json
lake build
lake env lean Verify.lean
```

At this checkpoint the unique 13-zero profile was narrowed to 14–16 internal
zero edges. At 16 edges at least three fibres must have exactly 21
attachments. Each requires at least 21 after the wedge
argument, and their total is at most 85. The 14-edge
exclusions and the count of 79
fully excluded marked-K₄ profiles are unchanged in scope.
