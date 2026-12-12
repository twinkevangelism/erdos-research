# Spanning reduction and exact residual densities

Write $\beta(G)$ for the largest size of a set containing no entire
inclusion-maximal clique of size at least two. Let $f_b(n)$ be the
minimum edge count at order $n$ subject to $\beta\le b$, with value
$\infty$ on the empty domain. Write $e(3,k,n)$ for the analogous
triangle-free minimum with $\alpha<k$.

**Spanning theorem.** If $\beta(G)\le b$ and either $b=6,\ n\ge15$ or
$b=7,\ n\ge23$, there is a triangle-free spanning subgraph containing
an edge of every original nontrivial maximal clique. In these ranges
$f_b(n)=e(3,b+1,n)$. An input with a triangle has at least two edges
above that minimum, and one with a four-clique has at least four above it.

| $b$ | consecutive orders $n$ | $f_b(n)$ in order |
| --- | --- | --- |
| 6 | 15–22 | 15, 20, 25, 30, 37, 44, 51, 60 |
| 7 | 23–27 | 49, 56, 65, 73, 85 |

Beyond each row the value is infinite. The numerical inputs are
[Goedgebeur–Radziszowski, Table 3 and its attribution notes](https://arxiv.org/pdf/1210.5826#page=10),
including the earlier Radziszowski–Kreher results and the computation
at order 27 cited there. Their Tables 12–13 include the minimum-graph
counts at the larger orders. No local catalogue completeness assumption
is needed here. In particular the proposed lower bound 72 at order 25
is impossible even on triangle-free graphs.

## A sufficient edge deletion test

Call a face $C-\{u\}$ of a maximal clique $C$ private if it has no
common neighbour outside $C$. An edge $uv$ can be deleted if every
maximal clique $C$ containing it has size at least three and at least
one of $C-\{u\}, C-\{v\}$ is private. Indeed that face becomes maximal
after deletion. All other maximal cliques survive. Hence every old
nontrivial maximal clique contains a new one, so $\beta$ cannot
increase and successive such deletions compose.

This criterion is local. A general one-edge deletion rule for triangles
would fail on the [reported icosahedron example](https://github.com/1337isnot1337/solved-conjectures/issues/228).
See also the independent [edge-overlap and spanning-deletion work](https://gist.github.com/econman-aristotle/5ac553b14df92b204a530980b90396a3).

## Four-cliques with few repeated incidences

Suppose $\omega(G)=4$ and every four-clique $Q$ has at most six
repeated exterior incidences
\[
 M(Q)=\sum_{w\notin Q}\max(0,|N(w)\cap Q|-1)=p+2t ,
\]
where $p,t$ count double and triple traces with multiplicity.
If no edge in a four-clique passes the test, **every** four-clique
has $p=6,t=0$, one double trace on each pair. Furthermore each
double-trace vertex on $ij$ has a neighbour in each of the two
exterior supports $B_i=N(i)\setminus Q,\ B_j=N(j)\setminus Q$.

Here and below strings of distinct vertex labels denote sets. A pair
in $Q$ with no common neighbour outside $Q$ occurs in just the one
maximal clique $Q$. Its deletion can only fail the test when both
opposite faces have triple traces extending them.

* **No triple traces.** All six pairs must be covered. With one
  double trace $w$ per pair $ij$, the only maximal cliques on $ij$
  are $Q$ and $ijw$. If $w$ has no neighbour in $B_i$ then $iw$
  is a private face of $ijw$. This permits deletion of $ij$.
  The same applies to $j$.
* **One triple trace.** Say $Q=abcd$ and $x$ sees $abc$. All pairs
  must be covered, requiring double traces on $ad,bd,cd$. There
  is at most one further double trace. Relabel $abc$ so $ab$ and
  $bc$ have no double trace. The maximal cliques on $ab$ are $Q$
  and $abcx$, with private faces $bcd$ and $bcx$ respectively.
* **Three triple traces.** There are no double traces. If the same
  face occurs three times, any pair through the missed anchor works.
  If $abc$ occurs twice and $abd$ once, with vertex $x$ on $abd$,
  delete $ad$. The only affected cliques are $Q$ and $abdx$, with
  private faces $bcd$ and $bdx$.
  Otherwise let $x,y,z$ see $abc,abd,acd$ respectively. The common
  neighbours of $a,b$ are $c,d,x,y$. The maximal cliques on $ab$
  are $Q,abcx,abdy$ and, if $xy$ is an edge, $abxy$. The first
  three have private faces $bcd,bcx,bdy$. Thus failure requires
  $xy$ and some $w$ outside $abxy$ seeing $bxy$. Likewise failure
  at $ac$ and $ad$ requires $xz$ and $yz$. Now $w$ differs from
  $c,d,z$ since they miss $y,x,b$ respectively. At the four-clique
  $abcx$, vertices $d,y,z$ each see three anchors and $w$ sees at
  least two. This gives $M\ge7$, a contradiction.
* **Two triple traces.** At most two double traces occur. Equal
  triple traces leave an uncovered pair and only one extended face.
  Otherwise write $Q=abuv$, with $x$ on $abu$ and $y$ on $abv$.
  If neither $au$ nor $bu$ has a double trace, delete $au$. The
  affected cliques $Q,abux$ have private faces $buv,bux$.
  This also works with $v$ in place of $u$. Thus one double trace
  joins each of $u,v$ to the pair $ab$. Label the one at $u$ as
  $au$ and denote its vertex by $w$. The only affected cliques for
  $bu$ are $Q,abux$. The former has private face $auv$. For the
  latter both $aux$ and $abx$ must have exterior extensions. The
  only possibilities are $w$ and $y$, respectively, forcing $wx$
  and $yx$. Then at $abux$ the vertices $v,w,y$ have triple traces,
  the case already excluded.

All arguments use actual maximal cliques and all possible exterior
extensions of the indicated faces. Other exterior edges are unrestricted.

The line graph of $K_5$ shows that the local obstruction at six
repeats occurs. Its vertices are the pairs of five labels, adjacent
when intersecting. Every four-clique is a star and sees one double
trace on each pair. Every edge also lies in a maximal triangle from
three pairs on three labels. Both other edges of that triangle
belong to stars, so neither is a private face. This shows the
limitation of the deletion test, with no implication for the
numerical conjecture.

## Bounding the repeated incidences

For a maximum clique $Q$ of size $q$, let $a=b-q+1$, let $s_i=|B_i|$,
and let $Z$ be the vertices outside $Q$ missing every anchor, $z=|Z|$.
Each open neighbourhood is free, so $a\ge0$ and $s_i\le a$.
A free set in $G[Z\cup B_i]$ extends by $Q-\{i\}$, since a clique
using one of the added vertices avoids $Z$ and extends to $i$.
Thus $\beta(G[Z\cup B_i])\le a$. Write $U_a$ for an upper bound on
the order at free number at most $a$. We use
$U_0,\ldots,U_4=0,2,5,8,13$ from the
[small free-set bounds](../REDUCTIONS.md#vertex-separators).
For every $i$,
\[
 n=q+z+\sum_j s_j-M(Q)
 \le q+U_a+(q-1)a-M(Q).
\]
Equality for the final bound forces all $s_j=a$ by varying $i$.

For both ranges $q\ge6$ is impossible by this bound. For $q=5$
it gives $M\le3$ at $b=6$ and $M\le2$ at $b=7$.
If a trace has size four then it uses the entire budget, and we
can delete a pair through the missed anchor. Otherwise the traces
of size at least two together cover at most four pairs, so an
uncovered pair has both opposite faces private. Repeat the deletion
test as necessary.

For $q=4$ the bound gives $M\le6$. In the only possible obstruction
above, equality holds, so the four supports are saturated.
Their parameters $(a,z)$ are $(3,5)$ or $(4,9)$ respectively.
Three distinct double-trace vertices in each $B_i$ must be nonisolated
within it, implying at least two internal edges. The residual degree
cap $a$ then gives $e(Z,B_i)\le a^2-4$. On the other hand each zero
vertex must see $B_i$ and at most $a$ can use a sole slot there.
Indeed $N(i)$ is free of size $b$, so any sole attachment must be a
globally maximal edge, and two users of a common sole slot would be
nonadjacent and replace it, increasing the free size. Thus
$e(Z,B_i)\ge2z-a$, which exceeds $a^2-4$ in both cases.

## Finishing the spanning reduction

Repeatedly apply the test until the graph is four-clique-free.
Its maximum degree is at most seven. A minimal edge-Ramsey subgraph
for two monochromatic triangles would have clique number three and
minimum degree at least eight by
[Bikov, Theorem 8.2](https://arxiv.org/pdf/1604.03716#page=19).
Hence there is a red/blue edge colouring avoiding monochromatic
triangles. Keep all edges in no triangle and the smaller colour class
among edges in triangles. This graph is triangle-free and hits every
remaining nontrivial maximal clique in an edge, hence also every
original one. Its independent sets are free in the original graph.
Conversely on a triangle-free graph $\beta=\alpha$, proving equality
of the minima.

If the input was already four-clique-free with a triangle, at least
two edges were dropped. If a four-clique was present then the final
single-edge deletion breaking the last four-clique leaves a copy
of $K_4$ minus an edge. At least five edges still belong to triangles,
so the colouring drops at least three additional edges. This proof
concerns the resulting spanning subgraph. It allows the input to
contain higher cliques.

This is a written proof with published inputs. It bypasses the
order-19 and order-20 crossing count for the basic density bounds
and the two-edge gap used at those orders. The more specific
order-20 bound of 49 for inputs with a four-clique in the
[earlier audit](../AUDIT.md#census-and-density-audit) uses additional
information.
