# Avoiders whose intersection steps form a divisibility chain

**Claim for review.** Let $\mathcal F$ be a family of distinct subsets
of $[n]$ with empty total intersection. Every two distinct members meet
in a nonempty arithmetic progression (AP). Suppose $\{c,x\}$ and
$\{c,y\}$ meet every member, where $c,x,y$ are distinct. Write $G$ for
the members avoiding $c$. Assume the steps of all intersections of
distinct members of $G$ are totally ordered by divisibility. Call a
progression *aligned* if its step divides $x-c$. Assume every AP
member of $G$ either is aligned or contains a point occurring in no
other member of $G$.

Then $|\mathcal F|\le 1+\binom n2$.

In particular if $|x-y|$ is a prime power, the chain hypothesis holds
automatically, as every intersection step divides $|x-y|$. If also
$|x-y|$ divides $x-c$, alignment is automatic. This case allows
arbitrarily many different steps and does not require any avoider
to be an AP.

We use the rectangle inequalities of [PRIME_GAP.md](PRIME_GAP.md).
The prime there will be chosen separately for each active step. The
argument below does not need its small-order restriction, which arose
in the unaligned case.

## One point per irregular avoider

Take $|G|\ge3$, as [LATTICE.md](LATTICE.md) handles one or two
avoiders. Translate $c$ to zero on $[-A,B]$ and order $x<y$.

Call a point private if it occurs in just one member of $G$. Set
aside every avoider with a private point and select one such point
in each, even if the avoider is an AP. All references to privacy and
intersections use the original $G$ throughout.

For each remaining avoider $D$ let $d_D$ be the least step of an
intersection with a different avoider. The chain condition implies
$d_D$ divides every such step. Since all points of $D$ are shared,
$D$ lies on $x+d_D\mathbb Z$. The intersection attaining this minimum
contains the full step-$d_D$ progression from $x$ to $y$. In particular
if $D$ itself is an AP it has step exactly $d_D$, since it contains
$x,x+d_D$ and is on this grid.

In each remaining non-AP $D$ select an extreme $z_D$ beyond a missing
point of its grid, on one side of $[x,y]$. This point cannot occur
in any other row $D'$ containing $x,x+d_D$. Otherwise
$D\cap D'$ would include $x,x+d_D,z_D$ and $y$. Its step divides
$d_D$, so it fills the missing grid point, impossible. The selected
extremes are therefore distinct by comparability, as any remaining row
of step dividing $d_D$ contains $x,x+d_D$. They cannot coincide with
private selections either. Let $d_*$ be the least intersection step
in the original $G$. Both rows attaining this minimum contain every
point of the step-$d_*$ grid from $x$ to $y$, in particular $x+d_D$
since $d_*\mid d_D$. At least one of these rows differs from $D$ and
misses $z_D$. Thus no selection is common to all avoiders.

Let $I$ be the remaining interval avoiders. No selection occurs in a
member of $I$, by privacy or the preceding divisibility argument.
Use $S,Q$ from the interval proof formed from $I$. Thus our selections
are disjoint from $S$, and each costs a free central pair.

## Multiple aligned steps

If any AP avoider remains, it is aligned and sits on one side of zero.
Reflect and relabel to have $0<x<y$. The steps
greater than one are a chain. Extend it to

$$
1=d_0\mid d_1\mid\cdots\mid d_s,\qquad d_j=p_jd_{j-1},
$$

by inserting intermediate divisors with prime quotients. Only use
indices $j\ge1$ for which a remaining AP of step $d_j$ actually
occurs. For each such index let $J_j$ consist of those APs, and put

$$
W_j=\{1\le u\le B:u\equiv d_{j-1}\pmod{d_j}\},\qquad
E_j=\binom{W_j}{2},\qquad E=\bigcup_j E_j.
$$

The $W_j$ are disjoint, since their points are multiples of $d_{j-1}$
but not $d_j$. Every member of $J_j$ is a positive AP of multiples
of $d_j$, missing $W_j$. This forbids the rooted triples for $E_j$.

With $w_j=\lfloor B/d_j\rfloor$, the number of grid intervals through
$x,y$ is at most $\lfloor w_j^2/4\rfloor$, since the endpoint choice
counts sum to at most $w_j$. At least $w_j$ points belong to $W_j$,
including $x+d_{j-1}$ strictly between $x,y$. On a selection of $w_j$
including that point, the pairs in $Q$ go between disjoint parts
excluding the point. Thus

$$
|J_j|\le\lfloor w_j^2/4\rfloor
=\binom{w_j}2-\lfloor(w_j-1)^2/4\rfloor\le |E_j\setminus Q|.
$$

These resources can be summed because the $E_j$ are disjoint.

## Rooted nonprogressions

As in the prime-gap proof, a defect is a pair whose smallest AP hull
with zero is not contained in its rooted member. If all defects of a
rooted non-AP of size at least four belong to $E$, its nearest nonzero
point $t$ belongs to some $W_j$ by [STAR.md](STAR.md). A hit $z$ of
a member of $J_j$ is a positive multiple of $d_j$. The pair $t,z$
lies outside $E$, so its hull is filled and $t\mid z$ by minimality.
As $t/d_{j-1}$ is coprime to $p_j$, this forces $p_jt$ into the hull.
For every other $v\in W_j$ in the rooted member, the pair $p_jt,v$
lies outside $E$, and

$$
\gcd(p_jt,v)=\gcd(t,v).
$$

Indeed divide both arguments by $d_{j-1}$ and use
$p_j\nmid v/d_{j-1}$. Its filled hull therefore contains the hull
of $0,t,v$. All hulls with $t$ are filled, a contradiction.

Consequently one can take a minimum-gap defect outside $E$. The
missing-interval argument in [PRIME_GAP.md](PRIME_GAP.md) applies
unchanged. If that defect belongs to $Q$ and its endpoint interval
were a member, the trace AP has at least three terms. An adjacent
pair in any $E_j$ would force the entire positive trace into the
same residue class, contrary to the endpoints lying outside $E$ as
a pair. Both adjacent end pairs are thus nondefective by minimality,
forcing the original hull. Hence for $z_0$ rooted exceptions having
no defect outside $E\cup Q$, we still have

$$
|I|+z_0\le |S|+|Q|+1.
$$

## Rooted progressions and the extra unit

Suppose there is a remaining AP avoider.
At each rooted AP step $e$ of size at least four, primitive pairs have
original gcd $e$. If any such pair is in $E_j$ then

$$
d_{j-1}\mid e,\qquad d_j\nmid e.
$$

These conditions hold for at most one index, including when some links
of the chain have no avoiders. For such an active index write
$e=d_{j-1}f$, with $p_j\nmid f$. Scaled points in $W_j$ occupy one
nonzero residue modulo $p_j$, given by $fu\equiv1\bmod p_j$.
Every rooted AP at this step must reach at least $p_j$ to the right
in scaled units, since it meets a member of $J_j$. The good pair
$\{-e,e\}$ misses that member too. These are precisely the inputs to
case E of the rectangle proof in [PRIME_GAP.md](PRIME_GAP.md).

At steps with no such active index, use case U there with no extra
consecutive pairs reserved. In both cases the negative good pair is
available when present. If $I$ is empty use the initial cut zero.
Otherwise the initial cut is $\lfloor(L-1)/e\rfloor$ with $L$ the
greatest left endpoint in $I$. In case E raise it to at least one.
The same completion applies to incomplete rectangles, since all
newly covered pairs are mixed pairs, outside $E\cup Q$, and map to
distinct added cells. Thus the same checker bounds the occupied cells
at every step.

## When all avoiders have point selections

If no AP avoider remains, $I,E,Q$ are empty. Use the starred count,
so only a unit deficit at steps with the five-term cell $e[-2,2]$
needs attention, as proved in [LATTICE.md](LATTICE.md).
Every point outside $\Lambda=x+d_*\mathbb Z$ belongs to at most one
avoider, since all intersection steps are multiples of $d_*$.

If $0\notin\Lambda$, apply the argument of
[LATTICE.md](LATTICE.md) under **Steps with no reserved primitive
bad pair**, with no pure rows. We give the details to check the
interaction with the new selections. At most two of
$-2e,-e,e,2e$ lie in $\Lambda$, since any three include a consecutive
pair in scaled coordinates. Any good pair with both endpoints outside
$\Lambda$ is missed by some avoider as $|G|\ge3$.

* Prefer a primitive good pair with both endpoints outside, choosing
  a one-sided pair whenever possible.
* If precisely $-2e,2e$ are outside, use this nonprimitive good pair.
  Then $d_*\mid 2e$, so all nonzero multiples of $2e$ are outside.
  Step $2e$, if it needs a charge, chooses a one-sided pair, avoiding
  any conflict.
* Otherwise the exterior points are $u,-2u$ for $u=e$ or $-e$.
  Use any missed primitive good pair. If none exists, each avoider's
  trace covers the three edges of the path $-2e,-e,e,2e$. The trace
  has at most two points since no three form an AP. Thus any avoider
  containing $-2u$ must also contain $u$.

In the last unresolved case draw $u\to-2u$. These edges form directed
paths of exterior points. The sets of avoiders containing successive
vertices are nested and each has size at most one. At most one vertex
of each path can have been selected, since all vertices occurring at
all belong to a single avoider. Hence a path of $k$ edges has at
least $k$ available central pairs, as needed.

If $0\in\Lambda$, the step-$d_*$ grid from $x$ to $y$ avoids zero,
so we may orient it positively. Call rows containing that entire
segment dense. There are at least two by attainment of $d_*$. Two
dense rows intersect in step $d_*$, so every negative point belongs
to at most one dense row. At each deficit step take the good pair
$\{-2e,-e\}$ if some dense row misses it. This works unless there
are exactly two dense rows and each contains a different endpoint.
The exceptional edges form a forest of doubling paths. Their vertices
are missed by one dense row, and cannot have been selected by any
non-dense row. Indeed a private selection from a non-dense row is
private even against dense rows, and its exterior hole selection
cannot occur in any dense row by the argument with $x,x+d_D$.
Thus at most two vertices were selected. If there are $k>0$ edges,
at least $k+1$ vertices give at least $k-1$ free central pairs after
the selections. This leaves at most one unpaid cell.

Finally the central pairs pay for all selections, and the interval
count pays for $I$ together with the
rooted exceptions. Each $J_j$ is paid by its own $E_j\setminus Q$.
The possible excesses are mutually exclusive. When $I$ is nonempty
only the interval count can cost one, and when $I$ is empty only
the two-dense-row doubling paths can cost one.
Adding the rooted pairs and triples as in the prime-gap proof gives
$|\mathcal F|\le1+\binom n2$.

The finite verification is exactly the same as in the prime-gap
argument, using **python3 -OB problem272/check_prime_gap.py**. No
bound on the number of distinct steps enters the verification.
