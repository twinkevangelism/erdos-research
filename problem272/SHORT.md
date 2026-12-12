# Long progressions in a nonstarred family at orders 13 and 14

**Claim.** Let $n\in\{13,14\}$ and let $\mathcal F$ consist of distinct
nonempty subsets of $[n]$.
Suppose each pair of distinct members intersects in a nonempty arithmetic
progression (AP), and no point belongs to every member. If no member contains
a seven-term AP, then

$$
|\mathcal F|\le |\partial_2\mathcal F|+1\le \binom n2+1,
$$

where $\partial_2\mathcal F$ consists of pairs contained in at least one member.
Pair members are allowed. Consequently a nonstarred family of size at least
80 for $n=13$ or 93 for $n=14$ has a member containing a seven-term progression
$Q$. Every member $B$ has empty or AP trace on $Q$. Indeed, if $A$ contains
$Q$ and $B\ne A$, then $B\cap Q=(A\cap B)\cap Q$ is an intersection of APs.
The nonempty intersection of APs with at least two terms is a residue class
modulo the least common multiple of the steps, restricted to an interval.
Singleton intersections are also allowed. The trace of $A$ is $Q$.

Cameron-Lyons already established the
[rank reduction](https://github.com/Cameron-Lyons/formal-math-lab/blob/90160aa816e0ae27a5177aff3450d52c9ae2b89e/erdos-272-fourteen/rank.md)
including pair members. We give the argument in full for these two orders.
The diagonal method and the elimination of short AP relations follow
[FiveTermIntersections.md](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/FiveTermIntersections.md)
in notesbyjoshua's repository. The extra six-term columns follow its
[covered-core reduction](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/InducedPaths/Proof.md#a-covered-core-reduction-for-orders-thirteen-and-fourteen).
The latter states its reduction for families without pair members. The
short-row argument of the former handles pair members as well, so we
include them throughout. The finite calculation below uses only enumeration
of individual subsets.

## The diagonal calculation

For a nonempty set $S$, write $a_j(S)$ for the number of $j$-term APs
contained in it. Put

$$
D(S)=\binom{|S|-1}{2}-a_3(S)-a_4(S)-a_6(S).
$$

On an AP of length $s$ each count is
$\sum_{d=1}^{\lfloor(s-1)/(j-1)\rfloor}(s-(j-1)d)$, so $D=0$ for
$s=1,\ldots,6$. For non-AP subsets of $[n]$ containing no seven-term AP, $D$ is
strictly positive. This last assertion is the finite part of the proof.
The following computation is implemented in [check_short.py](check_short.py).

1. For $j=3,4,6,7$, list all $j$-subsets of $[n]$ with equal consecutive gaps.
2. Enumerate the $2^n-1$ nonempty subsets of $[n]$. Skip those containing
   any seven-term progression.
3. For each remaining set evaluate $D$ by counting contained progressions
   from the three shorter lists. Check that $D$ is nonnegative and vanishes
   exactly on APs.

| $n$ | Seven-term APs | Sets checked | APs with $D=0$ | Non-APs with $D>0$ |
| --- | --- | --- | --- | --- |
| 13 | 8 | 7891 | 175 | 7716 |
| 14 | 10 | 15631 | 204 | 15427 |

## The incidence argument

Let $P,V,T_j$ be the incidence matrices with rows indexed by $\mathcal F$
and columns indexed by pairs in the shadow, points, and $j$-term APs,
respectively. An entry records containment. Write $\mathbf 1$ for the column
of ones. Nonempty intersections give the identity

$$
\big(D(A\cap B)\big)_{A,B\in\mathcal F}
= PP^{\mathsf T}+\mathbf1\mathbf1^{\mathsf T}
  -VV^{\mathsf T}-\sum_{j=3,4,6}T_jT_j^{\mathsf T}.
$$

Indeed $\binom{s}{2}+1-s=\binom{s-1}{2}$ for $s\ge1$.
Every off-diagonal intersection is an AP of length at most six, so the left
side is diagonal. Take a real vector $z$ with
$P^{\mathsf T}z=0$ and $\mathbf1^{\mathsf T}z=0$. Then

$$
\sum_{S\in\mathcal F} D(S)z_S^2
=-\|V^{\mathsf T}z\|^2-\sum_{j=3,4,6}\|T_j^{\mathsf T}z\|^2\le0. \tag{1}
$$

The diagonal is nonnegative, so both sides of (1) vanish. Every non-AP
row therefore has zero coefficient, and $T_j^{\mathsf T}z=0$ for all three
lengths.

## Eliminating the short AP rows

Every supported row is now an AP of length at most six. A singleton would
be a common point, and the six-term columns force all six-term coefficients
to vanish. Extend $z$ by zero to the APs of lengths two through five on
$[n]$. Pair equations hold also outside the shadow, where all original
entries are zero.

For a five-term window with centre $c$ and step $d$, denote the basis row
of $\{c+id:i\in I\}$ by $[I]$. Consider the formal row combination

$$
L_{c,d}=[-2,-1,0,1,2]-[-2,-1,0,1]-[-1,0,1,2]
+[-1,0,1]-[-2,0,2]+[-2,0]+[0,2].
$$

Here bracketed lists give the offsets in $I$. This combination has zero
pair, three-term AP and four-term AP incidences. In the first four terms
only subsets containing both extreme points survive. Those columns consist
of the extreme pair and the sparse triple $[-2,0,2]$, and the final three
terms cancel both contributions.

Let $w_{c,d}$ be the coefficient of the window in $z$, with zero understood
for absent windows. Subtracting $\sum w_{c,d}L_{c,d}$ removes all five-term
rows and preserves the three sets of incidence equations. Looking successively
at four-term, three-term and pair columns forces every remaining coefficient
to vanish. Thus $z=\sum w_{c,d}L_{c,d}$.

At any step $d$ with nonzero weights let $u,v$ be the smallest and largest
supported centres. The pair rows $\{u-2d,u\}$ and $\{v,v+2d\}$ have
coefficients $w_{u,d}$ and $w_{v,d}$, since a pair of distance $2d$ can
arise only at step $d$ from a centre at one of its endpoints. Both are members.
They would be disjoint if $u<v$, so there is exactly one supported centre
per supported step.

If any step remains, take the least such $d$ and its centre $c$. The
middle triple $\{c-d,c,c+d\}$ has coefficient $w_{c,d}-w_{c,d/2}\ne0$,
with a nonintegral step contributing zero. It too belongs to the family.
Some member avoids $c$. To meet the two pair members it must contain
$c-2d,c+2d$. To meet the middle triple it must contain at least one
of $c-d,c+d$. Its intersection with the five-term window cannot be an AP,
since the two extreme points and either adjacent point force the missing
centre. This contradiction proves $z=0$.

The matrix $[P,\mathbf1]$ therefore has full row rank, proving the claim.
