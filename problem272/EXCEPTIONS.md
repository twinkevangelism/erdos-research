# Allowing exceptional non-AP members

Let $n\ge50$, let $F$ be a family in problem 272 with empty total
intersection and at least two members, and put $H=1+\binom n2$,
$f=\lfloor(n-1)/4\rfloor$. Write $D$ for the non-AP members and
$d(x)$ for the number of these containing $x$. Then
$$
 |F|\le H+|D|-\max_x d(x).
$$
In particular the proposed bound $H+f$ holds as soon as all but at
most $f$ of the non-APs contain a common point. The exceptions can
have any sizes, positions or intersection pattern allowed by the
original problem. This extends the [zero-exception case](MIXED50.md).
For $n\ge300$, the [quadratic exception bound](QUADRATIC.md) allows
up to $\lfloor n^2/250\rfloor$ exceptions and gives the stronger
conclusion $H$. Its [large-order application](EVENTUAL.md) removes
the exception hypothesis for $n\ge500000$.

## Proof

Assume $|F|>H$. No singleton belongs to $F$. For every point $y$,
at most $\lceil n/2\rceil$ pair members contain $y$. Otherwise two
of their other endpoints are consecutive, by partitioning $[n]$
into consecutive pairs and at most one singleton. The two pair
members are transversals, contradicting [the consecutive-leaf
bound](INTERVAL.md).

Any subfamily $G$ with a common point $y$ has size at most $H$.
Indeed its members of size at least three, together with the
singleton and all $n-1$ pairs through $y$, form a family with a
common point. Apply [the starred estimate](STAR.md) and add back
only the pairs actually in $G$. This gives
$$
 |G|\le H+f-n+\lceil n/2\rceil\le H.
$$

Now keep every AP and every non-AP containing $x$. The retained
family has size at most $H$ if it has a common point by the preceding
argument, or if it has fewer than two members by inspection. Otherwise
apply [the mixed-avoider bound](MIXED50.md) to it at $x$. Adding back
the $|D|-d(x)$ deleted members and minimizing over $x$ proves the
claim. The common-point case matters because deleting the exceptions
need not preserve empty total intersection.

## Consequences

In any counterexample to $H+f$, **every** point must be absent from
at least $f+1$ non-AP members. More locally, set $e=|F|-H>0$.
For any $A\in F$ with $a=|A|$, summing the inequality over $x\in A$
gives
$$
 ae\le\sum_{S\in D}|A\setminus S|
 \le (a-1)(|D|-\mathbf1_{A\in D}).
$$
Each different member hits $A$ and $A$ itself contributes zero.
In particular a pair member requires at least $2e$ non-APs,
and a non-AP triple member requires at least
$1+\lceil3e/2\rceil$. The argument relies on the computer-assisted
bounds linked above. It is not a solution for unrestricted $D$.
