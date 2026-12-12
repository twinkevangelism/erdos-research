# Minimum edge counts for all orders at free number at most seven

**Theorem.** For every $0\le b\le7$ and every order $n$,
$f_b(n)=e(3,b+1,n)$. In words, whenever a graph of order $n$
with free number at most $b$ exists, a triangle-free graph with
independence number at most $b$ attains the minimum edge count.
Both minima are infinite on the empty domain. At $b=0$ only
the empty graph is feasible.

We use the [spanning theorem and notation](DENSITY.md), including
Bikov's two-colouring input for four-clique-free graphs of maximum
degree at most seven, the small order bounds $U_i$, and the
[triangle-free minima in Table 3 of Goedgebeur–Radziszowski](https://arxiv.org/pdf/1210.5826#page=10).
This is a written argument using those published results.


We use a vertex removal observation. Let $D\subseteq N(v)$ hit every
maximal clique of the link $G[N(v)]$, **including singleton cliques**.
Every free set in $G-(D\cup\{v\})$ stays free on adjoining $v$,
because a blocking clique through $v$ would give a missed maximal
clique of the link. Thus the remaining free number drops by at least
one. This is the link argument used in the [earlier reductions](../REDUCTIONS.md#further-candidate-restrictions).

## A linear bound

For $\beta\le7$ the edge count $m$ satisfies
\[
 m\ \ge\ \max(0,n-\beta,3n-5\beta,5n-10\beta).
\]
The bound $n-\beta$ follows by deleting one endpoint of each edge
to obtain an independent set. Prove the last two inequalities
simultaneously by induction on order, the empty case being immediate.
If a removal of $r$ vertices lowers $\beta$ by at least one, it
suffices to remove at least $\max(3r-5,5r-10)$ edges. Both target
inequalities are additive on disjoint unions.

* At minimum degree zero or one remove a minimum-degree vertex and
  its neighbourhood. At degree two with adjacent neighbours take
  just one of them for $D$. Otherwise, if a degree-two vertex has a
  neighbour of degree at least three, deleting its closed neighbourhood
  costs at least five edges since the neighbours are nonadjacent.
  In the remaining degree-two case there is a cycle component. Its
  length $\ell$ is at least four and its free number
  $\lfloor\ell/2\rfloor\ge2\ell/5$ gives both inequalities directly.
* A four-clique-free graph with $\Delta\le7$ admits the Bikov
  reduction. The triangle-free minima in Table 3 satisfy both
  inequalities for all feasible $\beta\le7$ (orders below three and
  $\beta\le1$ are immediate). Thus we may assume $\delta\ge3$ and
  fix any four-clique $Q$. Let $v$ have smallest degree $d$ in $Q$,
  and put $B=N(v)\setminus Q$.
* If each vertex of $B$ is isolated in the link, take $D=B\cup\{j\}$
  for any other anchor $j$. This removes $r=d-1$ vertices.
  The edges incident with $v,j$ cost at least $2d-1$.
  Each vertex of $B$ contributes at least two further distinct edges
  since its link degree is zero. The cost is at least $4d-7$,
  enough for $3\le d\le7$.
* Otherwise choose $x\in B$ nonisolated in the link. If $x$ sees
  another anchor, choose one as $j$, else take any other anchor.
  Put $D=(B-\{x\})\cup\{j\}$. A link clique avoiding $D$ lies
  in the other two anchors together with $x$. It extends by $j$
  unless it is the singleton $x$ with $x$ missing every other
  anchor, which extends by nonisolation. This removes $r=d-2$
  vertices. In addition to the $2d-1$ edges through $v,j$,
  each of $d-4$ other removed vertices has a neighbour outside
  $\{v,j\}$. Each extra edge counts at most twice. The resulting
  cost $2d-1+\lceil(d-4)/2\rceil$ suffices for $4\le d\le7$.

For $b\le7$ and $n\le3b$ the displayed maximum with $b$ in place
of $\beta$ equals the finite triangle-free minimum in Table 3,
whenever feasible. The infeasible cases there follow from
$U_1=2,U_2=5,U_3=8$. For $b\le5$ and $n>3b$, a four-clique is
impossible. Indeed $b<3$ is immediate and the full-support bound
$n\le4+U_{b-3}+3(b-3)$ excludes it for $3\le b\le5$.
The same bound holds for a four-clique that is not maximum by
counting any full traces in $M$. Apply the Bikov reduction.
The spanning theorem covers the rest for $b=6$ and all but
one order for $b=7$.

## The transition at 22 vertices

Suppose $\beta\le7$ at order 22 with $m\le41$, choosing such a
graph with fewest edges. It contains a four-clique by the
triangle-free bound 42 and Bikov. For a maximum clique of size at least six the full-support bound
gives $n\le21$. A maximum five-clique has $M\le3$ and admits
the deletion proved in the spanning theorem.
Thus the clique number is four.

Minimum degree is at least three. A vertex of degree at most one,
or of degree two with adjacent neighbours, permits deleting at
most two vertices leaving free number at most six, requiring at
least 44 edges in the remainder. A degree-two vertex with
nonadjacent neighbours of degrees summing to at least five costs
at least five edges to remove with them, leaving at least 37
more. Otherwise degree two gives a cycle component of length
$\ell\ge4$. Put $s=\lfloor\ell/2\rfloor\le7$. For $3\le s\le7$,
$22-\ell\ge21-2s>U_{7-s}$. For $s=2$, the remaining order
is at least 17 and free number at most five, requiring at least
40 edges in addition to the cycle. All cases contradict the budget.

For any four-clique take $v,d,B$ as in the induction. With $B$
isolated in the link, the same removal would give at least
$4d-7+f_6(23-d)$ edges. With a nonisolated vertex in $B$, it
gives $2d-1+\lceil(d-4)/2\rceil+f_6(24-d)$. For $d\le6$
these are at least 42 (the second expression needs $d\ge4$).
Thus all vertices of every four-clique have degree seven.
Four such degrees and eighteen degrees at least three already
sum to 82. Consequently a fixed four-clique $Q$ is the unique
one and all its exterior vertices have degree three.

Delete any edge $ij$ of $Q$. Both opposite faces of $Q$ are
private by uniqueness. Every other affected maximal clique
is a triangle $ijw$. If both $iw,jw$ extend outside it, the
degree-three vertex $w$ has only one further neighbour, which
must then see both $i,j$. This yields another four-clique.
Thus each triangle has a private opposite face and deletion
contradicts minimality. This proves $f_7(22)=42$ and completes
the density theorem.
