# The six-pair case at order 54

Assume $\beta(G)\le11$ in a [minimum-edge spanning reduction](FRONTIER.md#safe-spoke-deletion-and-enlarged-residuals)
and that **every** four-clique has profile $(W,z,d)=(6,24,0000)$
with one pair slot per pair. Fix such a clique $Q$. Each support
$B_i=N(i)\setminus Q$ consists of the three ports $p_{ij}$ shared
with partners $j\in Q\setminus\{i\}$ and five singletons seeing only
$i$ in $Q$. Write

* $A_i$ for the number of active singletons, those with a neighbor in $B_i$,
* $H_i$ for the sum of the three ports' degrees inside $B_i$,
* $L_i$ for the number of partners $j$ for which some active singleton
  of $i$ misses $p_{ij}$.

Each port has positive degree in each of its two supports by the
[blocking triangle argument](NEIGHBOR.md#four-cliques-at-53-and-54),
so $H_i\ge3$. For the 24 vertices $Z$ missing all of $Q$, put
$e=e_G(Z)$, $x_i=e_G(Z,B_i)$ and $X=\sum_i x_i$. We assume the
aggregate bound
$$
4e+X+\sum_i(A_i+2H_i)\le464.
$$

## Enlarging the target support

Draw $i\to j$ for each partner counted in $L_i$. At target $j$,
choose one witnessing singleton for each incoming arrow. These
vertices form an [admissible enlargement](FRONTIER.md#safe-spoke-deletion-and-enlarged-residuals)
of $Z\cup B_j$ since they come from distinct groups and each misses
the unique port in $B_i\cap B_j$. Its order $32+k$ is at most 34,
where $k$ is the indegree of $j$. Its free number is at most eight,
so each added vertex has degree at most eight there.
By the [residual bound](MIXED_COST.md), subtracting at most $8k$
edges incident to added vertices gives
$$
e+x_j\ge f_8(32+k)-8k\ge104+\tfrac92 k.
$$
The three intermediate bounds are $104,110,113$ by the
[price table](FRONTIER.md#residual-prices-at-the-jump).
Summing and using the aggregate bound gives
$$
\sum_i\left(A_i+2H_i+\tfrac92 L_i\right)\le48.
$$

## Each anchor costs at least twelve

Fix $i$ and suppress subscripts. Its link consists of the partner
triangle, $G[B_i]$, and the matching from partners to their ports.
An independent set hitting every maximal link clique would allow
deletion of all other spokes at $i$, since the retained spokes
become maximal edges. In each selection below include **all inactive
singletons**, which are isolated in the link. Selecting two
nonadjacent ports and the partner of the third hits the partner
triangle and all three matching edges.

If $A=0$, the ports span a path or triangle. The ends of a path give
the selection above and hit both path edges, impossible. A triangle
gives $H=6$ and cost twelve.

Suppose $A>0$. We may take $H\le5$, since otherwise the cost exceeds
twelve. If $L>0$, the cost is at least $12.5$ except possibly when
$H=3$ and $A=1$. If $L=0$, each active singleton sees all three ports.
Thus $3A\le H\le5$, giving $A=1$ and $H=3$ or $5$, since each edge
between ports contributes two more.

In these exceptions let $s$ be the only active singleton.

* For $H=3$ every port has degree one in $B_i$. If two ports are
  joined, select one endpoint and the port joined to $s$, with the
  partner of the omitted port. This hits both internal edges.
  Otherwise $s$ sees all three ports. Delete the spokes from $i$ to
  $s$ and to the three partners. The partner triangle becomes maximal
  since no outside vertex sees a triple of $Q$. All retained spokes,
  including those to inactive singletons, become maximal edges.
  These cover every old maximal clique through $i$ other than $Q$.
* For $H=5$ and $L=0$, all three ports see $s$ and two are joined.
  Select one endpoint of that edge, the third port and the partner
  of the omitted endpoint. This hits the internal triangle and the
  remaining edge at $s$.

Each deletion contradicts minimality, since maximal cliques avoiding
$i$ survive. Thus active singletons force cost strictly above twelve.
The sum bound forces all four supports to have inactive singletons
only and a triangle of ports.

## A simultaneous deletion on ten vertices

Label the anchors by $1,2,3,4$. Identify anchor $i$ with the edge
$0i$ of $K_5$ and $p_{ij}$ with $ij$. Each star is a four-clique,
either $Q$ or $Q_i$ consisting of $i$ and its three ports. Opposite
ports $p_{ij},p_{kl}$ cannot be adjacent since $p_{kl}$ already sees
$p_{ik},p_{il}$ in $Q_i$. Thus these ten vertices induce $L(K_5)$.
For every star, the six edges of $K_5$ avoiding its center already
supply its six pair slots. By the profile hypothesis no vertex
outside the ten sees an adjacent pair inside.

Keep all edges outside this induced subgraph and all edges crossing
its boundary. Inside, retain the adjacency of $ta,tb$ exactly when
$a+b=2t$ modulo five. This keeps a perfect matching in each star.
For a triangle of $K_5$ on $a,b,c$, exactly one center satisfies
$3t=a+b+c$. Indeed the solution is the midpoint of the two omitted
labels, hence distinct from both. Exactly one adjacency of that
triangle survives.

Every pairwise intersecting family of edges of $K_5$ lies in a star
or a triangle. Consequently the retained graph inside is triangle-free
and meets each old maximal clique there in an edge. Every such edge
is globally maximal since it has no outside common neighbor.
All other old maximal cliques survive unchanged. This proper deletion
therefore preserves lifting of free sets, contradicting minimality.
