# A reduction by deleting edges of large maximal cliques

**Private review draft, issue [#7](https://github.com/twinkevangelism/erdos-research/issues/7).** We obtain the Erdős–Gallai inequality at every order through 52 and in particular maximum transversal number 39 at order 50. The central step is a general lower bound on repeated incidences at a maximal clique where no edge can be deleted safely. This proof avoids the earlier order-41 profile certificates and uses the external Palomar theorem. Independent expert review is pending.

## Conventions and statement

All graphs are finite and simple. A forbidden set is an inclusion-maximal clique in the entire graph, of size at least two. A free set contains no forbidden set. Write $\beta$ for the largest free size. Complementation gives $\tau=n-\beta$. In a triangle-free graph the forbidden sets are exactly the edges, so $\beta=\alpha$. The minimum of $\alpha$ over triangle-free graphs of order $n$ is the pinned statement's $H(n)$, since the set of guaranteed sizes is finite, nonempty and downward closed. Thus the target $\beta\ge H(n)$ is sharp whenever proved.

An induced free set stays free in the ambient graph, since any ambient forbidden set it contained would still be maximal inside the induced graph. Consequently a universal threshold propagates upwards. Open neighborhoods are free, so $\Delta\le\beta$.

## Deleting one edge

Call a deletion **safe** if every free set afterwards was free before it. Equivalently every old forbidden set contains a new one, by testing that set itself. Safety composes and $\beta$ cannot increase.

For an edge $xy$, it suffices and is necessary that **each** maximal clique $C$ on $xy$ have size at least three and at least one of $C-x,C-y$ have no common neighbor outside $C$. Indeed other maximal cliques survive. Any new forbidden set inside $C$ must be an entire one of these two faces, since each is still complete and every surviving subclique lies in one of them. Each face is maximal precisely when it has no outside extension, as the missing endpoint can no longer extend it. The choice of face can depend on $C$.

Fix a maximal clique $Q$ of size $q\ge4$. Each exterior vertex $w$ has a proper trace $T_w=N(w)\cap Q$. Write $P_{xy}$ for the set of exterior vertices whose traces contain both $x,y$. Two consequences follow.

1. If $P_{xy}$ is empty, only $Q$ is maximal on $xy$. Failure of safe deletion requires both $Q-x$ and $Q-y$ to occur as traces.
2. If $x,y,z$ are distinct in $Q$ and $P_{yx}=P_{yz}$, then $xy$ is safe to delete. In the link of $y$, vertices $x,z$ are adjacent twins. Every maximal clique on $xy$ contains $z$, and any exterior extension of its face omitting $x$ would see $y,z$, hence $x$ as well, contradicting maximality.

These criteria are proved in [Deletion.lean](../Deletion.lean).

## The trace bound

**Theorem.** If no edge of $Q$ is safe to delete then
$$
 M(Q)=\sum_{w\notin Q} (|T_w|-1)_+ \ \ge\ 2q-2 .
$$

Keep the exterior fixed. For any $A\subseteq Q$ let $M_A$ be the same sum with traces intersected with $A$. The signatures $P_{yx}$ still distinguish the partners of $y$ inside $A$. If $|A|\ge4$, at least two exterior vertices see $y$ and some other point of $A$, since a single such vertex gives only two possible signatures for at least three partners. Removing $y$ therefore costs at least two units of excess.

If a trace contains a triple, retain this triple and remove all other anchors. At the triple the chosen trace contributes two. The three pair signatures are pairwise distinct, as any two pairs meet. Traces containing the whole triple contribute identically to the three signatures. At least two further traces must meet the triple in exactly two points to distinguish all three pairs. This gives $M\ge 2(q-3)+4$. If all traces have size at most two, consequence 1 requires every pair to be covered, giving $M\ge\binom q2\ge2q-2$.

**Stronger form for large cliques.** At a restriction of size $r$, the $r-1$ distinct signatures are subsets of the exterior vertices seeing the removed anchor and at least one remaining anchor. Their number therefore forces a loss of at least $\lceil\log_2(r-1)\rceil$. In the triple case this gives
$$
 M\ge 4+\sum_{r=4}^q\lceil\log_2(r-1)\rceil .
$$
The pair-only case gives the same inequality since $\binom42=6$ and each increment $r-1$ suffices. Thus one can reduce the right side of (1) below by $\sum_{r=4}^q(\lceil\log_2(r-1)\rceil-2)$. The improvement starts at six anchors.

The constant is attained at $q=4$ in the line graph of $K_5$. A star gives a four-clique with the six pair traces. Each adjacency of the line graph lies in a maximal triangle arising from a triangle of $K_5$, and both opposite edges extend in stars. The one-edge criterion fails everywhere.

## Full supports and a general reduction

Let $U_a$ be any upper bound on the order of graphs with $\beta\le a$. Suppose $\beta(G)\le b$, and put $a=b-q+1\ge0$ since $q-1$ vertices of $Q$ are free. Let $Z$ be the empty-trace class and $B_i$ the entire exterior support of anchor $i$. Set $z=|Z|$ and $s_i=|B_i|\le a$. A free set of the induced graph on $Z\cup B_i$ can be enlarged by $Q-i$. Any newly forbidden clique would use an added anchor, hence avoid $Z$, and would extend to $i$. Thus $z+s_i\le U_a$ even for overlapping supports. Counting exterior vertices gives
$$
 n+M=q+z+\sum_i s_i\le q+U_a+(q-1)a .
$$
In particular, if no edge of this clique is safe,
$$
 \boxed{n\le U_{b-q+1}+(q-1)(b-q+1)-q+2.} \tag{1}
$$
A sharper right side subtracts $\sum_i(a-s_i)-\min_i(a-s_i)$. This follows by taking the largest support in $z+s_i\le U_a$.

For **any** $b,n$, if (1) fails for every $4\le q\le b+1$, every graph of order $n$ with $\beta\le b$ has a spanning $K_4$-free subgraph whose free sets lift. While a four-clique remains, choose a maximum clique and apply the theorem. The edge count strictly decreases. This is also a restriction on every edge-minimal counterexample to the unrestricted conjecture, with $b=H(n)-1$. It does not assume that arbitrary graphs admit a safe descent.

## Application through order 52

We use the pinned theorem of SanskarX10 and contributors, $\tau\le n-H(n)$ for $K_4$-free graphs if $8\le H(28)$, $H(n)\le12$ and $n\ne53$. McKay–Zhang gives its first premise. The pinned 52-vertex witness gives $H(n)\le11$ throughout our range. See [sources and scope](SOURCES.md).

For clarity we bootstrap universal thresholds without assuming the earlier order-41 proof. The small bounds $U_0,\ldots,U_4=0,2,5,8,13$ follow from the elementary argument in [the manuscript, Lemma 1](../../papers/151/order41.tex). For $U_5=17$, a graph of order 18 with $\beta\le5$ containing a triangle has two free triangle vertices with at least nine anticomplete vertices outside the triangle, supplying four more. The triangle-free case uses $R(3,6)=18$.

In the following table $b$ is the assumed free-number cap. The fourth column lists (1) for $q=4,5,\ldots,b+1$ in that order. Each entry is strictly less than the target order. The third column is the minimum order at which $H(n)$ can reach $b+1$, using the classical lower witnesses and the Palomar bounds. For the first three rows the matching Ramsey upper bounds give the next $U$ directly after descent.

| $b$ | Order used for next $U_b$ | Minimum order for $H\ge b+1$ | Right sides of (1) |
|---:|---:|---:|---|
| 6 | 23 | 23 | 15, 10, 3, −5 |
| 7 | 28 | 28 | 23, 17, 11, 3, −6 |
| 8 | 36 | 36 | 30, 26, 19, 12, 3, −7 |
| 9 | 41 | 40 | 38, 34, 29, 21, 13, 3, −8 |
| 10 | 50 | 47 | 46, 43, 38, 32, 23, 14, 3, −9 |

At each row a proposed counterexample with $H(n)=b+1$ would descend safely to a $K_4$-free counterexample, contradicting Palomar. At the specified orders the Ramsey upper bounds force $H(n)\ge b+1$ and the same descent contradicts even $\beta\le b$. Thus $U_6,U_7,U_8,U_9,U_{10}$ may be taken as $22,27,35,40,49$ respectively. For smaller $H$ use the preceding elementary thresholds, with the classical lower witnesses at orders $2,5,8,13,17$ and the trivial cases 0 and 1. The two uncertain jumps need no interpolation downwards. Order 40 uses the $b=9$ row if $H=10$ and the free-nine threshold otherwise. Orders 47–49 use the $b=10$ row if $H=11$ and the free-ten threshold otherwise.

**Sharpness.** Angeltveit gives $R(3,10)\le41$ and Goedgebeur–Radziszowski give $R(3,11)\le50$. Induced subgraphs of the 46- and 52-vertex triangle-free witnesses have independence at most 10 and 11 respectively. The upper Ramsey bounds force equality on the indicated intervals. Hence
$$
 \max_{|V|=n}\tau = n-10\quad(41\le n\le46),\qquad
 \max_{|V|=n}\tau = n-11\quad(50\le n\le52).
$$
In particular the maximum is **39 at order 50**. The argument through 52 uses no enumeration of adjacency matrices or proof of the exact values of $R(3,10)$ or $R(3,11)$.

## A second route to order 50

If every graph of order $m$ has a free $b$-set, any edge $vw$ in an order-$n$ graph with $\beta\le b$ satisfies
$n+|N(v)\cap N(w)|\le m+d(v)$. Delete $v$ and $N(v)\setminus N(w)$. A free $b$-set in the remainder would accept $v$, since any new forbidden clique would extend to $w$. For $m=41,b=10,n=50$ every edge therefore belongs to at most one triangle. Keep all lone edges and delete the edge opposite the lowest labelled vertex of each triangle. The resulting triangle-free graph hits every old forbidden set in an edge. Apply the Ramsey bound at 50. This entire transfer, conditional on the two stated numerical premises, is [checked in Lean](../Order50.lean) as `Erdos151.order50_from_order41`. It can use either the shorter order-41 argument above or PR #6.
