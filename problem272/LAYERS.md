# Sparse traces on any long interval

Let $\mathcal F$ be a family in which distinct members intersect in
nonempty APs. It need not contain the interval under consideration. For
an interval $Q\subseteq[n]$ of $q$ points and $r=n-q\ge3$, suppose $q\ge7r$.
Let $f(m)$ be the unrestricted maximum at order $m$. Then
$$
\#\{C\in\mathcal F: |C\cap Q|\le1,\ |C\setminus Q|\ge2\}
\le f(3r-3)+\binom r2+(q-1)r.
$$
For a least counterexample to the nonstarred conjecture at order $n$,
the first term can be replaced by $B(3r-3)$ using the starred bound.
No covering pair is needed here.

Write $\alpha,\beta$ for the numbers of outer points to the left and
right. Those rows with empty trace and those with a unique point in
one of the three exceptional layers
$$
[\alpha+1,2\alpha-1],\quad [n-2\beta+2,n-\beta],\quad
[(n-\beta+2)/2,(n+\alpha)/2]
$$
compress together to an interval of length $3r-3$ by the relabelling
in COVER.md. When one side is empty omit the middle layer. In that case
there is no opposite pair of outer points.

For each other $x\in Q$ let $\mathcal H_x$ consist of the outer traces
$C\setminus Q$ of the counted rows with $C\cap Q=\{x\}$. This is a linear
hypergraph, meaning that two distinct edges have at most one point in
common. Otherwise their rows share an AP of at least three terms containing
$x$ and no other point of $Q$. In a three-term subprogression containing
$x$, the other points must be outer points. This places $x$ in one of
the exceptional layers. Furthermore, different hypergraphs are
cross-intersecting, since their original rows must intersect outside $Q$.
By the lemma below, at most one layer has more than $r$ edges. That layer
has at most $\binom r2$ edges by linearity and the size assumption. Since
$\binom r2\ge r$, this proves the estimate even if there is no such layer.

## A bound for two cross-intersecting linear hypergraphs

Suppose $\mathcal H,\mathcal K$ are linear hypergraphs on the same $r$
points. Every edge has size at least two and each edge in one hypergraph
meets every edge of the other. Then
$$
\min(|\mathcal H|,|\mathcal K|)\le r.
$$

Assume both sizes exceed $r$. Choose a shortest edge $E$ in either
family, of size $k$, say in $\mathcal H$. Every edge of $\mathcal K$
different from $E$ uses at least $k-1$ pairs crossing the cut
$E,E^{\rm c}$. Indeed an edge meeting $E$ in $t<k$ points uses at least
$t(k-t)$ such pairs, and a proper superset uses at least $k$.
By linearity these pairs are distinct. Hence
$$
r(k-1)\le k(r-k),\qquad r\ge k^2.
$$
In particular $r\ge4$.

If either family has two edges of size $k$, choose them as $E,F$ in
that family. For disjoint $E,F$, every opposite edge uses a distinct
pair across them, so there are at most $k^2\le r$ opposite edges. If
they meet at $v$, at most $(r-1)/(k-1)$ opposite edges contain $v$,
and at most $(k-1)^2$ use pairs between $E-v$ and $F-v$. The sum is
at most $r$ for $r\ge k^2$. Both cases contradict the assumption.

Thus each family has at most one edge of size $k$. With $E$ again in
$\mathcal H$, take a second shortest edge $F$ of $\mathcal H$, of size
$t\ge k+1$. The at least $r$ edges other than $E$ each use at least
$\binom t2$ disjoint pair resources, so $r-1>t(t-1)$. Disjoint $E,F$
would give at most $kt\le t(t-1)<r$ opposite edges. Otherwise, through
their common point there are at most $(r-1)/(k-1)$ opposite edges and
there are at most $(k-1)(t-1)$ avoiding it. For $k\ge3$ this sum is at
most $r$ since $(k-1)^2\le(k-2)t$ and $t(t-1)<r$.
For $k=2$ at most one edge in $\mathcal K$ has size two, so the common
point has degree at most $1+(r-2)/2=r/2$ in $\mathcal K$.
Adding $t-1\le r/2$ again gives at most $r$ edges, a contradiction.

The lemma and the reduction are written arguments pending review.
