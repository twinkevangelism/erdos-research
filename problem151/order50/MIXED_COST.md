# Residual edge bounds at orders 53 and 54

This lemma for [order 54](ORDER54.md) and [order 53](MIXED53.md) needs only a graph $G$ with
$\beta(G)\le11$ and clique number four. It uses no incidence census.
Here a forbidden clique is a globally maximal clique of size at least two,
and $\beta$ is the largest size of a set containing no forbidden clique.

Fix a four-clique $Q$, an anchor $i\in Q$, the support
$B=N_G(i)\setminus Q$, and the set $Z$ of vertices outside $Q$ with
no neighbors in $Q$. Allow an optional
[enlargement](FRONTIER.md#safe-spoke-deletion-and-enlarged-residuals)
$Y$. For each $j\in Q\setminus\{i\}$ choose an independent set of
vertices whose only neighbor in $Q$ is $j$, each with a neighbor in
$B_j=N_G(j)\setminus Q$ and none in $B_j\cap B$. Take their union as
$Y$, with no restriction between groups. Put $A=Z\cup Y$,
$R=G[A\cup B]$ and $r=|V(R)|$. Write $e_G(A)$ for the edge count
inside $A$ and $e_G(A,B)$ for the count between the two sets.

**Claim.** For $31\le r\le35$,
$$
e_G(A)+e_G(A,B)\ \ge\ f_8(r),
$$
where $f_8(r)$ here denotes the minimum number of edges in a triangle-free
graph of order $r$ and independence number at most eight. Thus for
$Y=\varnothing$ we have $e_G(Z)+x_i\ge f_8(r)$ with $x_i=e_G(Z,B)$. The
[residual prices](FRONTIER.md#residual-prices-at-the-jump) use
[Goedgebeur–Radziszowski, Table 4](https://www.cs.rit.edu/~spr/PUBL/e3k12.pdf#page=11).
The five values in increasing order are $95,104,118,129,140$.

## Preserving the required cliques

For a spanning subgraph $H$ of $R$, call any forbidden clique of $H$
meeting $A$ a hit. Choose $H$ with fewest edges subject to every
forbidden clique of $R$ meeting $A$ containing a hit. The graph $R$
itself qualifies. In any deletion from $H$, hits whose edges survive
stay maximal, since deleting edges cannot create an extension.

Any set $S\subseteq V(R)$ containing no hit gives a free set
$S\cup(Q\setminus\{i\})$ in $G$. Indeed a forbidden clique of $G$
inside $S$ would still be maximal in $R$ and must meet $A$, since
every clique in $B$ extends to $i$. It would therefore contain a hit.
A clique using an added anchor avoids $Z$ and extends to $i$ unless
it uses a vertex $y\in Y$ from some group $j$. Then its only possible
anchor is $j$, it cannot use a second selected vertex by independence
within that group, and it avoids $B$ by the condition on $B_j\cap B$.
The edge $jy$ extends by the chosen neighbor in $B_j$. This proves
$|S|\le8$, in particular $\beta(H)\le8$ and $\Delta(H)\le8$ because
open neighborhoods are free.

For $v\in B$, remove $v$ and its $H$-neighbors in $A$ from $H$.
A free eight-set in the induced remainder would contain no hit and
could accept $v$ without containing one, since a hit using $v$ must
also use a neighbor in $A$. Hence the remainder has order at most
$U_7=27$ by [the universal bounds](PROOF.md#application-through-order-52).
Thus $d_A^H(v)\ge r-28$ and $d_B^H(v)\le36-r$.

At order 31 at most one vertex in $B$ has $H$-degree five in $B$.
Otherwise two such vertices together see at most six vertices of
$A$ in $H$. Remove both and these neighbors. The remaining order
is at least 23, so $U_6=22$ gives a free seven-set. It contains no
hit and can accept both removed vertices, since a hit must meet $A$.
This would again exceed eight.

## Excluding four-cliques from the minimizing graph

Suppose $C$ is a four-clique of $H$. It meets $A$ since a four-clique
in $B$ extends to a five-clique with $i$ in $G$. For each pair $yx$ in
$C$, let $P_{yx}$ be its common neighbors in $H$ outside $C$. At a
fixed $y$ these three signatures are distinct. Indeed if
$P_{yx}=P_{yz}$, then $x,z$ have identical neighbors apart from each
other in the link of $y$. Exchange $x,z$ if necessary so that either
$x\notin A$ or $z\in A$. Delete $yx$. Every destroyed hit contained
$z$ by maximality. Dropping $x$ leaves a clique of size at least two
still meeting $A$. No new vertex can extend it, since an extender
other than $x$ sees $y,z$ and therefore also saw $x$, while $x$
lost its edge to $y$. This contradicts minimality.

Write $M(C)$ for the sum of the excesses over one of all nonempty
exterior traces on $C$. If there is no triple trace, every pair must
be covered. Otherwise its deletion affects only $C$, and an opposite
face meeting $A$ is still maximal. Thus $M(C)\ge6$. For a triple
trace, restrict the same exterior vertices to its three anchors.
The triple contributes two and the three pair signatures need at
least two further vertices with two-point restricted traces to
distinguish them. Restoring the fourth anchor adds at least two,
since three distinct signatures there require at least two exterior
vertices seeing it and another anchor. Again $M(C)\ge6$.

The [full-support inequality](PROOF.md#full-supports-and-a-general-reduction)
in $H$ with $b=8$, $q=4$ and $U_5=17$ gives
$r+M(C)\le4+17+3\cdot5=36$, impossible. This uses only the counting
inequality, before imposing safe deletion on that section's graph.

## Paying for internal support edges

Let $m=e_H(B)$ and let $t$ count the vertices incident with these
edges. Every internal edge must occur in a hit, since otherwise
deleting it would preserve all hits. Thus it belongs to a triangle
meeting $A$. For each of the $t$ vertices $v$, its neighbors in $A$
must span an edge in $H$. Otherwise delete all edges from $v$ to
$B$. Every lost hit contains an edge $va$ with $a\in A$, now maximal
because the remaining neighbors of $v$ are independent. This again
contradicts minimality. So at least $2t$ distinct crossing edges
belong to triangles, and if $t>0$ so does at least one edge inside
$A$. For $r\ge32$ we have
$2m\le(36-r)t\le4t$. At $r=31$ the one possible exception gives
$2m\le4t+1$, so by parity $m\le2t$ throughout.

By the [four-clique-free case of the residual price proof](FRONTIER.md#residual-prices-at-the-jump),
$H$ admits an edge two-coloring without monochromatic triangles.
Indeed the [minimal noncolorable core bounds](RECURRENCE.md) would
force every nonisolated core vertex to have degree eight in both
the core and $H$, with at least 12 edges on average inside its
core neighborhood. For a degree-eight vertex in $H$, each vertex
outside its closed neighborhood must see at least one of its eight
neighbors, since otherwise the open neighborhood accepts a ninth
vertex. At most one can see just a given neighbor, since two such
vertices could replace that neighbor and give a free nine-set
(their possible mutual edge extends to the replaced neighbor).
Hence at least $2(r-9)-8$ edges leave the open neighborhood beyond
the center. It spans at most $(8\cdot7-2(r-9)+8)/2=41-r<12$
edges, a contradiction.

Keep all edges in no triangle and the smaller color class among
edges in triangles.
The resulting graph is triangle-free and hits every forbidden clique
of $H$ in an edge, since these cliques are maximal edges or triangles.
Its independence number is therefore at most eight. At least
$\lceil(m+2t)/2\rceil\ge m$ edges were dropped. Hence
$$
f_8(r)\le e(H)-m\le e_G(A)+e_G(A,B).
$$

If $t>0$, the extra triangle edge in $A$ increases the lower bound
on $e_G(A)+e_G(A,B)$ to $f_8(r)+\lceil(2t+1-m)/2\rceil$.
Equality in the original claim therefore forces $m=0$ and no
triangles in $H$, since any triangle would cost at least one edge.
It also forces $H$ to retain every edge of $R$ meeting $A$. In this
equality case deleting all internal support edges from $R$ gives
a triangle-free graph of independence number at most eight.
