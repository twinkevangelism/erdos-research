# A proposed proof of Erdős #151 at order 54

**Written argument for review.** The claim is $\beta(G)\ge H(54)$
for every simple graph on 54 vertices. Here $H(n)$ is the minimum
independence number of a triangle-free graph on $n$ vertices.
The complement of a free set meets every globally maximal clique of
size at least two, so the resulting sharp maximum transversal number
would be $54-H(54)$. Sharpness follows from a triangle-free minimizer.
This does not determine whether $H(54)$ is 11 or 12.

The argument uses two companion lemmas, [mixed residual cost](MIXED_COST.md)
and [the six-pair case](PRISM.md). It does not use the old enumerated
lists, SAT certificates or the order-41 manuscript's computational exclusions.
It does depend on external Ramsey and coloring results and earlier mathematical
reductions. The new argument has no Lean formalization or independent human review.

## Setup

Use the [definitions and universal bounds](PROOF.md#application-through-order-52).
A free set contains no whole globally maximal clique of size at least two.
We have $\beta(G)\ge11$ by $U_{10}=49$, and $H(54)\le12$ by restricting
[the sixty-vertex witness](FRONTIER.md#replay-from-the-repository-root).
Only $H(54)=12$ needs attention.

Suppose $\beta(G)\le11$. Pass to a spanning subgraph with fewest edges
such that its free sets stay free in the original graph. Keep the name $G$.
Any further proper deletion preserving this property contradicts minimality.
Open neighborhoods are free, hence $\Delta(G)\le11$. The
[pinned Palomar partial theorem](SOURCES.md) handles the four-clique-free
case since $54\ne53$, $H(54)\le12$ and $8\le H(28)$. For clique sizes
5 through 12 the bounds from [inequality (1)](PROOF.md#full-supports-and-a-general-reduction)
are at most 52. Thus the clique number is four.

For **any** four-clique $Q$ let $B_i=N(i)\setminus Q$ for $i\in Q$,
$s_i=|B_i|=8-d_i$, $D=\sum_i d_i$. A vertex outside $Q$ is a slot
when its trace on $Q$ is nonempty. There are $p$ pair slots and $t$
triple slots. Write $W=p+2t$. The set $Z$ of vertices missing $Q$ has
$$
z=18+W+D,\qquad W\ge6
$$
by counting incidences and [the trace bound](PROOF.md#the-trace-bound).

Every $B_i$ spans an edge by [safe spoke deletion](FRONTIER.md#safe-spoke-deletion-and-enlarged-residuals).
The residual on $Z\cup B_i$, or its admissible enlargement, has free number
at most eight, hence order at most 35. At 35 its degree bound gives at most
140 edges, yet [mixed cost](MIXED_COST.md) needs 140 even after omitting
the internal support edges. Thus its order is at most 34. In particular
$$
W+D-\min_i d_i\le8.
$$
Since $D-\min_i d_i\ge3\min_i d_i$, at least one anchor is saturated
and $W+D\le8$. All four residual orders $r_i=26+W+D-d_i$ are in
$[32,34]$. With $e=e_G(Z)$, $x_i=e_G(Z,B_i)$ and $X=\sum_i x_i$,
mixed cost gives
$$
4e+X\ge\sum_i f_8(r_i),\qquad(f_8(32),f_8(33),f_8(34))=(104,118,129).
\tag{1}
$$

## Charging the missing degrees

Write $\delta=\sum_{v\in Z}(11-d_G(v))$. In $B_i$ let $b_i$ count
singleton slots and $A_i$ count those singletons with a neighbor in $B_i$.
Call a zero vertex an owner at $i$ if it has just one neighbor in $B_i$.
Call this ownership eligible when the slot is shared or is an active
singleton. In either case its spoke to $i$ extends to a triangle.

At most $1+d_i$ zeros own the same slot at $i$. They can replace that
slot in $N(i)$, since they miss everything else there and their mutual
cliques extend to the removed slot. A saturated support cannot be missed
by a zero, since that zero could join $N(i)$.

At a fixed $v\in Z$, let $m$ count missed supports and $k$ eligible
ownerships. Add to $N(v)$ all missed anchors and one representative
anchor per distinct eligible slot owned by $v$. Stop at three anchors.
A mixed forbidden clique using one new anchor is impossible since its
only possible spoke extends. Two selected anchors have no common
neighbor in $N(v)$, and a proper subset of $Q$ extends. So the number
inserted is at most $11-d_G(v)$. Count two units per insertion. This
pays $2m+k$ except for one unit per group of three owners of the same
slot. Truncation causes no further loss as $m\le D\le2$ and
$2m+k\le4+m\le6$. A group of three uses a triple slot and includes
a saturated anchor, so any given triple slot incurs the loss at most once.

Counting every nonowner with a nonempty attachment at least twice now gives
$$
2\delta\ge 8z-X-\sum_i(1+d_i)(b_i-A_i)-t.
\tag{2}
$$
Indeed for each support, twice its missed count plus its owner count is
at least $2z-x_i$. The inactive singleton owners account for at most
$(1+d_i)(b_i-A_i)$ of this demand.

## No four-clique has excess above six

Suppose $W\ge7$, hence $D\le1$. Each pair slot sees at most eight
zeros by the residual degree bound. A triple slot sees at most six,
since its three anchors require distinct signatures in its link and thus
at least two neighbors outside $Q$ seeing some of the three. Otherwise
adjacent twins allow [a safe deletion](PROOF.md#deleting-one-edge).
Call a pair slot private here if no other exterior vertex sees both
anchors and one of the two opposite faces in $Q$ has no outside extension.
Each such slot sees at most seven zeros. Indeed the only maximal cliques
on the anchor pair are $Q$ and the slot triangle. Blocking deletion of
the pair therefore needs both spokes to extend outside the triangle,
by distinct vertices. Let $u$ count these slots.

Counting repeated crossings, a pair contributes once extra and a triple
twice extra. Consequently
$$
2e+X+\delta\le 11z+8W-4t-u.
$$
There are $32-D-2W+t$ singleton slots in total. A one-unit deficit
can increase their weighted count by at most seven. Combined with (2),
$$
4e+X\le14(z+W)+32+6D-6t-2u.
\tag{3}
$$

| $W$ | $D$ | $z$ | Lower bound (1) | Upper bound (3) |
| ---: | ---: | ---: | ---: | ---: |
| 8 | 0 | 26 | 516 | at most 508 |
| 7 | 1 | 26 | 505 | at most 500 |
| 7 | 0 | 25 | 472 | $480-6t-2u$ |

In the last row $t\ge2$ suffices. If $t=0$, every pair is covered,
so at least five have unique slots, all private. If $t=1$, all three
pairs through the omitted anchor need pair slots, as a missing pair
requires both opposite triples. At least two of the five pair slots
lie within the triple to distinguish its three pair signatures. Thus
all three pairs through the omitted anchor are unique and private.
In either case the upper bound is strictly below 472.

## Only the saturated six-pair case remains

We may now use [the six-repeat classification](DENSITY.md#four-cliques-with-few-repeated-incidences)
since $W=6$ holds at **every** four-clique. There is one pair slot on
each pair and no triple slot. Let $H_i$ sum the three pair slots'
internal degrees in $B_i$. Each has a neighbor there, so $H_i\ge3$.
A pair slot on $ij$ has nine exterior places beyond its anchors.
Neighbors in $B_i$ and $B_j$ are disjoint since these supports meet only
in that slot. Hence the total repeated crossing contribution is at most
$54-\sum_i H_i$. Substituting in (2) gives
$$
4e+X+2\sum_i H_i+\sum_i(1+d_i)A_i
\le14z+108+\sum_i(1+d_i)(5-d_i).
\tag{4}
$$

| Deficits up to permutation | $z$ | Lower bound (1) | Right side (4) less 24 |
| --- | ---: | ---: | ---: |
| 2000 | 26 | 491 | 472 |
| 1100 | 26 | 494 | 474 |
| 1000 | 25 | 458 | 457 |
| 0000 | 24 | 416 | 440 |

The last row is therefore forced at every four-clique. Here (4) becomes
$4e+X+\sum_i(A_i+2H_i)\le464$. The [enlargement and link argument](PRISM.md)
rules this out too. This completes the proposed contradiction.

## Reproduce the controls

From the repository root, run

```sh
timeout 60s python3 -BOO problem151/order50/check_order54.py
```

The [deterministic controls](check_order54.py) took about two seconds
in one process. They checked 1,421 labelled budget cases, the link
exceptions, and all 15 maximal cliques in the ten-vertex deletion.
They also verified that the 54-vertex restriction is triangle-free
with independence number 12. This last check proves only $H(54)\le12$.

The [test plan](ORDER54_PLAN.md) describes the domains. The logical
reductions, including the mixed residual bound, need mathematical review.
The checks do not enumerate graphs on 54 vertices.
