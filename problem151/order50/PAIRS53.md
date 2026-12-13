# Pair slots at order 53

Continue [the order-53 reduction](MIXED53.md) with $z=25$. All remaining
four-cliques have only pair and singleton slots. Every anchor pair has
a blocking triangle. Designate its pair slot, called a port, choosing
one per pair. A port cannot be adjacent to another slot on the same
pair, since that would extend its triangle.

## Cost of the links

For anchor $i$ write $h_i(v)$ for the degree in its support $B_i$.
Every port on $ij$ has $h_i,h_j\ge1$ by the two extended spokes, and
its two sets of support neighbors are disjoint. Its zero degree is at
most $9-h_i-h_j$. An undesignated pair slot has zero degree at most
$8-\max(h_i,h_j)$ by the residual degree cap. Put
$$
K_i=2\sum_{v\text{ port at }i}(h_i(v)-1)+
    \sum_{v\text{ extra pair slot at }i}h_i(v).
$$
Thus twice the repeated crossing count is at most
$16W-12-\sum K_i$. In particular, the extra slots are charged even
if two of them see one another.

Count $i\to j$ if an active singleton at $i$ misses all slots on $ij$,
and write $L_i$ for the outdegree. At target $j$ add a witness from
each incoming source as in [the enlargement proof](PRISM.md). With
$k$ incoming arrows the order is $r_j+k\le34$ and
$$
e+x_j\ge f_8(r_j+k)-8k.
$$
This improves the baseline by at least $3k$ for $r_j=32,33$, and
by at least $3k-2$ at 31. The latter order occurs at most once, in
case 0002. In [(1)](MIXED53.md#large-zero-fibres) use $b_i\le5-d_i$
since every partner has its port. With $P=\sum f_8(r_i)$, this gives
$$
\sum_i(K_i+A_i+3L_i)\le
14(25+W)+32-D+\sum_i d_i(5-d_i)-12-P+
2\,\mathbf 1_{\max d_i=2}. \tag{2}
$$

## A local lower bound

Group the incident pair slots at $i$ by partner. A link of type 111
(one port per group) costs at least six in (2). A link of type 211
(one extra slot in one group) costs at least three. We need only
nonnegativity for larger types.

For the proof, the three partners form a triangle in the link, each
joined to its group. The two vertices of a doubled group are
nonadjacent since one is a port. Inactive singletons can always be
kept. As in [the link argument](PRISM.md#each-anchor-costs-at-least-twelve),
an independent selection hitting every maximal link clique contradicts
minimality. We may even leave the partner triangle unhit if none of its
vertices is selected, since deleting those spokes makes it globally
maximal. No other link clique is assumed to become globally maximal.

Write $H$ for the sum of the three port degrees, $a$ for the extra
slot's degree (zero if absent), and $A,L$ for the singleton and arrow
counts. The cost is $2(H-3)+a+A+3L$. Each active singleton meets at
least $3-L$ groups, so $A(3-L)\le H+a$.

* For 111 and cost below six, if $A=0$ the ports must span a path.
  Keep its ends and the partner of its middle. If $A>0$, then
  $L\le1$. For $L=1$ we get $H=3,A=1$. For $L=0$ we have $3A\le
  H\le5$, so $A=1$ and $H=3$ or $5$ by parity. Each is a deletable
  [one-singleton link](PRISM.md#each-anchor-costs-at-least-twelve).
* For 211 and cost below three, if $A=0$ the possibilities are
  $(H,a)=(3,1)$ or $(4,0)$. The first is a matching. Choose a partner
  whose group meets both edges, then all slots outside that group.
  Such a group exists since two pairs among three groups intersect.
  In the second case keep the ends of the port path and the partner
  of the middle, adding the isolated extra slot unless its partner
  was selected.
* For 211 and $A>0$ at cost below three, $L=0$, $H=3$, $a\le1$
  and $3A\le H+a$ give $A=1$. The singleton sees all groups.
  There is no edge between slots. Indeed their degree sum is at most
  four, with at least three spent on the singleton. Keep all slots
  and drop the partner triangle as above.

In every case the selected spokes hit the required cliques and give a
proper deletion. This proves the bounds.

| $W$ | Deficits | Repeated pairs | Upper (2) | Link lower |
| ---: | --- | --- | ---: | ---: |
| 6 | 0002 | none | 11 | 24 |
| 6 | 0011 | none | 16 | 24 |
| 7 | 0001 | one pair doubled | 13 | 18 |
| 8 | 0000 | one pair tripled | 10 | 12 |
| 8 | 0000 | two incident pairs doubled | 10 | 12 |
| 8 | 0000 | two disjoint pairs doubled | 10 | 12 |

All rows contradict (2). [The local checks](check_pairs53.py) enumerate
the low-cost links and verify the bounds by integer arithmetic.
