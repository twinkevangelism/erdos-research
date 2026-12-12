# Order 53 with a marked four-clique

**Proposed reduction for review.** In the [spanning reduction](FRONTIER.md#safe-spoke-deletion-and-enlarged-residuals)
with $n=53$, $\beta\le11$ and clique number four, every four-clique
must have one of the following three profiles, up to permutation.

| Repeats $W$ | Zeros $z$ | Deficits | Shared traces | Orbit |
| ---: | ---: | --- | --- | ---: |
| 6 | 23 | 0000 | 3569ac | 1 |
| 6 | 24 | 0001 | 3569ac | 4 |
| 7 | 24 | 0000 | 33569ac | 6 |

The strings use the hexadecimal masks of [the earlier census](NEIGHBOR.md).
No graph realizing these necessary conditions is known here. The
four-clique-free case at 53 is a separate open obligation.

## Large zero fibres

Use the [order-54 notation and charging argument](ORDER54.md) with
$z=17+W+D$. The same proof gives $W\ge6$ and $r_i=z+8-d_i\le34$.
Thus $W+D-\min d_i\le9$. Either some anchor is saturated and $D\le3$,
or $W=6$ and all four deficits are one. Consequently $31\le r_i\le34$.
The [mixed bound](MIXED_COST.md), including the two-vertex argument at
order 31, gives
$$
P=\sum_i f_8(r_i)\le4e+X.
$$

Let $C$ bound the repeated zero crossings, counting each shared slot's
zero degree with multiplicity one less than its trace size. Write $b_i$
for the singleton count at anchor $i$, and $t$ for the triple count.
The signatures of the three pairs at $i$ are distinct, so at least two
shared slots meet it and $b_i\le6-d_i$. Doubling the global degree budget
and subtracting [the insertion charge](ORDER54.md#charging-the-missing-degrees) gives
$$
4e+X+\sum_i(1+d_i)A_i
\le 14z+2C+\sum_i(1+d_i)b_i+t+h+\ell. \tag{1}
$$
Here $h$ counts triples missing all saturated anchors and $\ell$ allows
for truncation at three insertions.

* Each group of three ownerships at one slot costs one unit. A triple
  shared only by deficient anchors may incur that loss twice, since in
  that case every positive deficit is one.
* If at most two supports are missed at a zero, the old truncation
  argument applies. With $m=3,4$ misses the extra loss is at most
  $m-2$, respectively one or two. A support with deficit one can be
  missed by at most two zeros. Otherwise two of three missing vertices
  can be added to the open neighborhood, since three vertices cannot
  have all three pairs globally maximal edges. Thus $\ell=0$ suffices
  except for deficits 0111 and 1111, where at most six and eight total
  misses give $\ell\le2,4$ respectively.
* In case 0111 the three deficient anchors see at least $6+h$ shared
  incidences together. There are $12-t$ in all, and the saturated
  anchor sees at most $6-t-h$. Thus $\sum d_i b_i+h\le15$.

For $z=26$, start with $C\le8W-4t$ from the pair and triple degree
bounds. Let $u$ count pairs on which we can save a further unit each.

* With no triples, save one on all six pairs, including repeated pairs.
  If two slots on a pair are adjacent, each needs another exterior
  neighbor distinguishing its two anchors by the
  [twin argument](MIXED_COST.md#excluding-four-cliques-from-the-minimizing-graph)
  in its link. Thus it sees at most seven zeros. If the slots are
  independent, the original clique has unextended opposite faces, so
  [blocking edge deletion](PROOF.md#deleting-one-edge) requires some
  slot triangle with both spokes extended by distinct vertices.
* With one triple, each of the three pairs through its omitted anchor
  requires a pair slot, and at least two slots inside the triple are
  needed to distinguish its three pair signatures. Thus $W\ge7$ and at
  least $10-W$ of the three pairs are unique. Each unique slot has at
  most seven zero neighbors by the same blocking argument.
* With two or more triples take $u=0$.

Use $\sum b_i=32-D-2W+t$. For $z=26$ the saving $6t+2u$ is at least
$12,12,10,8$ at $W=6,7,8,9$. For $z=27$ use $h\le t$ and drop the
net saving $5t$. In (1) we may therefore use
$$
14(z+W)+32-D+\sum_i d_i(6-d_i)+\ell-\text{saving}
$$
as an upper bound, with zero saving at 27.

| $z$ | $W$ | Deficits | $P$ | Upper |
| ---: | ---: | --- | ---: | ---: |
| 26 | 9 | 0000 | 516 | 514 |
| 26 | 8 | 0001 | 505 | 502 |
| 26 | 7 | 0002 | 491 | 488 |
| 26 | 7 | 0011 | 494 | 490 |
| 26 | 6 | 0003 | 482 | 474 |
| 26 | 6 | 0012 | 480 | 478 |
| 26 | 6 | 0111 | 483 | 482 |
| 27 | 6 | 1111 | 516 | 514 |

Hence $z\le25$ independently of the census.

## Reapplying the overlap test

Starting at the [260 archived rows](compatible53.txt), the bound on $z$
leaves 104. For each remaining shared-slot assignment use the simultaneous
upper bounds on zero degrees in [compatible.py](compatible.py) to compute
$C$ in (1). Drop the nonnegative $A_i$ terms. Here $h=\ell=0$. Reject
if the upper bound is below $P$. Repeat the compatibility test against
the remaining rows until stable. A real graph would witness the assignments
at all its four-cliques simultaneously, so induction justifies each pass.
The counts are 75, 27, 11, 11. The [fixed point](mixed53.txt) contains
70 labelled possibilities. The next two steps use only those eleven rows.

## The only triple

A clique $abcd$ with a triple has one slot per pair and one triple slot
$x$ on $abc$. In $abcx$ the sole triple is $d$. Its three pair slots
through $x$ thus require distinct neighbors of $x$ seeing exactly one
of $abc$, giving at most five zero neighbors. No four-clique can block
edge deletion, since that requires two extended faces. Every pair of
$abcd$ therefore has a blocking triangle. Its third vertex must be
the pair slot, since a triple extends with the third anchor. Each pair
slot has at most seven zero neighbors.

Now (1) gives $472\le4e+X\le350+2(42+10)+17+1=472$. No singleton
is active. Every pair slot has exactly two neighbors outside the zeros
and its anchors, one in each support. The three extra neighbors of $x$
must be the three ports on pairs through $d$, since a singleton would
be active. These ports each need one further neighbor through $d$.
There are only those three ports and inactive singletons in that
support. A one-regular graph on three vertices is impossible.

The [pair-only argument](PAIRS53.md) excludes every remaining row with
$z=25$, leaving the three rows above.

## Replay

From the repository root, use standard Python 3.11 or later with assertions enabled.

```sh
for name in jump swaps compatible mixed53; do
  python3 -B "problem151/order50/$name.py" 53 || exit 1
done
python3 -BOO problem151/order50/check_pairs53.py
```

The first four steps reproduced the stored lists in about 40 seconds
on a loaded machine with one process per step. The new projection alone
took about 2.5 seconds. The last step checked all eight large-fibre bounds,
seven low-cost links of each type and the final three profiles in under
one second. The [plan](MIXED53_PLAN.md) describes the
domains. The checks rely on the archived projection's coverage argument
and the written lemmas. No Lean or independent human review is claimed.
