# Aggregate bounds and two checks independent of edge minimality

Use the notation of [the proof](PROOF.md). Write $e=e(Z)$, $x_i=e(Z,B_i)$, $t_i=e(B_i)$, $r_i=z+s_i$. For a lower bound $L_i$ on the edges of the full residual, $L_i\le e+x_i+t_i$ and $x_i+2t_i\le as_i$ by summing degrees on its support. Thus
$$
 2e+x_i\ge g_i=\max(2L_i-as_i,\ z(r_i-U_{a-1}-1)).
$$
The second term sums the minimum degree on $Z$. Deleting a residual vertex and its neighbors leaves free number at most $a-1$. In fact each slot $w\in B_i$ has at least $r_i-1-U_{a-1}$ neighbors **in Z**. Otherwise a free $a$-set in the residual minus $w$ and its zero neighbors accepts $w$ in the ambient graph, since any new clique lies inside $N(i)$. Then adjoin $Q-i$ as before.

For arbitrary $I$ of size $k\ge1$, put $m_w=|I\cap T_w|$ and
$$
 C_I=bz+\sum_{w\notin Q\cup Z}(m_w-1)_+\min(a,b-|T_w|).
$$
Indeed $d_Z(w)$ is bounded by both caps, and the actual zero degree sum counts each crossing once. Where available, decrease the two caps by $d_{B_i}(w)$ for any incident anchor and by the total number of nonzero exterior neighbors, respectively. Then $2e+\sum_I x_i\le C_I$. If $x_i\ge h_i$, summation and substitution yield
$$
 \sum_I g_i+(k-1)\sum_I h_i\le k C_I.
$$
One may replace $C_I-\sum_I h_i$ in the upper bound for $2e$ by the largest even integer below or equal to it. At saturation $h_i=2z-s_i$ because a zero must attach and only one zero can have any specified sole slot. The deficient version and exact density thresholds are in [CENSUS.md](CENSUS.md). The arithmetic form and repetition correction are in [Aggregate.lean](../Aggregate.lean).

## Order 50 with a five-clique

The six-clique exclusion leaves 19 vertices anticomplete to five anchors, enough even by the elementary free-six threshold 19. With five anchors each four must meet at least 23 exterior vertices by the free-seven threshold 23, losing at most one incidence. Two deficits violate an omission, as do a deficit and a repeated pair, two repeated pairs (omit outside their union), or a triple. This leaves precisely the following cases. Use only saturated supports. The [density theorem](DENSITY.md) gives 51,60 for orders 21,22.

| Case | $z$ | $k$ | $h_i$ | $C_I$ | upper $e$ | required $\sum g_i$ | upper $C_I+2(k-1)e$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| all single, full |15|5|24|150|15|330|270|
| one deficit |16|4|26|160|28|336|328|
| one double |16|5|26|166|18|420|310|

The shared vertex adds at most six repetitions by the residual degree cap. The proposed looser correction eight also works.

## Free eight at order 28

A five-clique leaves eleven vertices anticomplete to four anchors, enough for four more. For four anchors each triple must hit at least eleven exterior vertices by the free-five threshold 14. The same unit-loss argument now allows two disjoint doubletons, since no omission leaves both pairs intact. Any three pairs would include two intersecting pairs. The matching gives $z=10$ and a full residual of order 14 with free number at most four, impossible. With $a=4$ use $U_3=8$ in the minimum-degree term above.

| Case | $z$ | $k$ | $h_i$ | $C_I$ | upper $e$ | required $\sum g_i$ | upper $C_I+2(k-1)e$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| all single, full |8|4|12|56|4|96|80|
| one deficit |9|3|14|63|10|108|103|
| one double |9|4|14|67|5|144|97|

For the four-clique-free case apply Palomar with McKay–Zhang, or use Bikov at maximum degree seven and retain the lone edges and one color. Thus the argument at 28 also works without the trace lower bound.
