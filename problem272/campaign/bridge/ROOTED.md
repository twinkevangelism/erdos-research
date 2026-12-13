# Short rooted rows constrain all rows

Suppose distinct subsets of $[n]$ intersect pairwise in nonempty
arithmetic progressions (APs). Let $m$ be the first size at which the
non-AP rows of size at most $m$ have empty total intersection.
Choose $c$ common to every non-AP row of size $<m$, choosing an
arbitrary $c\in[n]$ if there are no such rows. Thus some non-AP row
of size $m$ misses $c$. Let $V$ be a member of size $v\le m$.
If $V$ is non-AP and $v<m$, then $c\in V$. A shortest member of
the original family could instead be an AP missing $c$.

Write $H_s$ for the number of non-AP rows of size at most $s<m$.
Let $e(S)$ be the size of $S$ minus the maximum size of an AP inside
it and put $U_k=\sum_S\min(k,e(S))$ for positive integers $k$.
The estimates below require only $m\ge3$ and $n\ge 3m$, which keep
the ordered buckets large enough even when extra size conditions are
imposed. The numerical checks in [bonus.py](bonus.py) use $n\le805$
and $1\le k\le12$.

## Ordered buckets

Use the [fixed-pair estimate](BONUS.md) with its default size floor
of two. For $0\le q\le m$ let $P_k(q)$ sum the largest $q$ entries
of two copies of the list of bonuses for gaps $1,\ldots,n-1$, and put

$$
 R_k(q)=qn-\binom q2+P_k(q),\qquad
 A_k(p,q)=p(R_k(q)-q)-q\binom p2.
$$

For a fixed point and a transversal of at most $q$ other points,
the rows containing the fixed point have total cost at most $R_k(q)$.
Order the partners and partition the rows by the first one hit.
Each earlier partner is forbidden in that bucket. Each gap from the
fixed point occurs at most twice.

For rows missing $c$, suppose a transversal of at most $p$ points
is given, and for each first hit $x$ a second transversal of at most
$q$ points avoiding $x,c$ is available. The cost of this subfamily is
at most $A_k(p,q)$. For first hit number $i$ (starting at 1), remove
$c$ and $i-1$ earlier first hits. Discard these points from the
second transversal before ordering the second hits. This contributes
at most $R_k(q)-iq$. Summing gives the formula. Padding a length in
these bounds is valid since each added term is nonnegative, by
$\beta\ge-2$ and $n\ge3m$. Equivalently, one can pad the transversals
to size before ordering. For $A_k$ the bonus table can also use size
floor $m$ if counting only non-AP rows, since those missing $c$ all
have size at least $m$. In this case the bonus is at least $-m$,
still sufficient for padding since $n\ge3m$.

## The feedback bound

Let $D=n-2$. If $H_s>D$, then **for every $x\ne c$ some one of
these short rows misses $x$**. Otherwise they would all pass through
$c,x$, contradicting the [pair-degree bound](../../pair-degree.md).
Remove $c$ from such a witness. This supplies a second transversal
of at most $s-1$ points for the rows that miss $c$ and contain $x$.

Rows through $c$ have cost at most $R_k(m)$ using a size-$m$ member
missing $c$. If $c\in V$, take $V\setminus\{c\}$ as first transversal
of the rows missing $c$. Thus

$$
 H_s>D\quad\Longrightarrow\quad
 U_k\le C_s^{\rm in}= R_k(m)+A_k(v-1,s-1).
$$

If $c\notin V$, one may use $V$ for the first transversal or remove
$c$ from any one of the $H_s$ short rows. Also the rows through
$c$ must meet $V$. Thus

$$
 H_s>D\quad\Longrightarrow\quad
 U_k\le C_s^{\rm out}=R_k(v)+A_k(\min(v,s-1),s-1).
$$

If the status of $V$ is unknown take the larger bound. In the
outside case $H_{m-1}\le R_1(v)$ as well.

For example, at $n=805,m=21,v=16$, having 16,000 short non-AP rows
forces $c\in V$, since $R_1(16)=12,728$. The unrooted pair counts
are then at most $225,240,255,270,285$ respectively if at least
804 short rows have size at most $16,17,18,19,20$. The costs of
these pairs include the ordering discounts and bonuses above.
These are conditional inequalities, not exclusions of the sizes
on their own.

## A saving from an additional shared point

Assume $H_s>D$ and $V$ is one of these short non-AP rows. Suppose
some other row $B$ among them meets $V$ away from $c$. Write
$j=|V\cap B|$. Then $2\le j<v$, since $V\subseteq B$ would make
their intersection non-AP.

For rows missing $c$, first handle those meeting
$J=(V\cap B)\setminus\{c\}$, using second transversals of size at most
$s-1$ as before. Each remaining row avoids $J$ and meets both
$V\setminus B$ and $B\setminus V$. Ordering the two differences
as before gives the following cost bound for all rows, with
$A_k$ extended by its same expression when either argument is zero.

$$
 U_k\le R_k(m)+A_k(j-1,s-1)+A_k(v-j,s-j)
       -(j-1)(v-j)(s-j).
$$

The final subtraction removes the points in $J$ from the ground
of each bucket on the differences. The number of pairs used for
unrooted rows is at most
$(v-1)(s-1)-(j-1)(v-j)$, saving at least $v-2$.

Such a $B$ exists if

$$
 H_s>1+(m-1)(n-v-1)-\binom{m-1}2.
$$

Otherwise, if there were no such $B$, all short non-APs of size
at most $s$ except $V$ would avoid $V\setminus\{c\}$. They would
still have to hit a size-$m$ member $T$ avoiding $c$. Since
$T\cap V\ne\varnothing$, at most $m-1$ partners remain. Apply the
ordered pair-degree bound on the $n-v+1$ remaining points to get
the displayed threshold. At $n=805,m=21,v=16$ this threshold is
15,571. Alternatively, if the size of $V$ can vary, some such
pair of rows of sizes at most $s$ always exists when $H_s>D$,
since the sets left after deleting $c$ each have at least two points
and cannot all be disjoint.

## Linear inequalities without a case split

Suppose $U_k\le U_0$ is any independent bound for the fixed cap $k$.
Let $C_s$ be the applicable feedback bound above and
$L_s=\min(U_0,C_s)$, $L_m=U_0$. These $L_s$ are nondecreasing.
Write $H_{\max}=R_1(m)$ and suppose $H_{\max}>D$. For any starting
index $a<m$ in the range of these bounds,

$$
 (H_{\max}-D)U_k+
 \sum_{s=a}^{m-1}(L_{s+1}-L_s)H_s
 \le (H_{\max}-D)U_0+D(U_0-L_a).
$$

Indeed $H_s\le H_{\max}$ for every $s$. Subtract
$D(U_0-L_a)$ from the sum and discard all nonpositive terms.
If any positive term remains, let $s_*$ be the first index at or
above $a$ with $H_{s_*}>D$. The remaining sum is at most
$(H_{\max}-D)(U_0-L_{s_*})$ by telescoping, and $U_k\le L_{s_*}$.
If no positive term remains use $U_k\le U_0$. In a linear program
the sum on the left adds coefficient $U_0-L_{\max(a,t)}$ to each
non-AP row of size $t<m$, and zero to all larger rows.

For a box $n\le n_+$, $m_-\le m\le m_+$, $v\le v_+$ with
$n_+\ge3m_+$, evaluate the ordered bounds, $D$ and $H_{\max}$
at upper endpoints. One may embed the original family in $[n_+]$.
The costs are still upper bounds by padding, and $H_s>n_+-2$
still suffices to find all the required witnesses. Use an independent
$U_0$ valid on the whole box. Apply the same telescoping argument
only through $s=m_--1$ and put $L_{m_-}=U_0$, since precisely these
earlier indices are known to be short throughout the box.

## Additional weighted triple inequalities

The following option requires a lower bound $H_s\ge h$ and accounts
separately for rows missing $c$. Choose exactly $h$ such short rooted
non-AP rows. For $x\ne c$ put $w_x$ equal to the number of chosen
rows containing $x$ divided by $D$. Then $0\le w_x\le1$ by the
pair-degree theorem. Write $Q=h/D$. We have

$$
 \sum_{x\ne c}w_x\le W=Q(s-1),\qquad
 \sum_{x\in S}w_x\ge Q\quad(c\notin S).
$$

The second inequality follows by counting hits of the $h$ chosen rows.
In particular $|S|\ge Q$. For each $S$ missing $c$, let $L(S)$ lower
bound its number of triples whose smallest containing AP is not
contained in $S$. These pools are pairwise disjoint since an AP
containing a triple must contain the smallest AP spanning it.
Write $t=|S|$. For $j=1,2,3$ one has

$$
 \sum_{S:\ c\notin S}
 \max\left(0,\binom3j L(S)
  -\binom2{j-1}\binom{t-1}2(t-Q)\right)
 \le \binom{n-1-j}{3-j}\frac{W^j}{j!}.
$$

To see this, give each triple the sum of all products of $j$ distinct
weights in it. Each product is at least one minus the sum of its
weight deficits $1-w_x$. Each point in $S$ is in at most
$\binom{t-1}2$ of its triples and appears in $\binom2{j-1}$ products
per triple. This proves the left side. For the right side sum over
all triples outside $c$, then bound the elementary symmetric sum of
order $j$ by $W^j/j!$. The weights are used only for the proof.
They need not be recovered from a certificate.

If a model does not distinguish rooted rows, truncate each coefficient
on the left at $\lambda\min(k,e(S))$ for some $\lambda\ge0$. The
truncated inequality holds for all rows after adding
$\lambda R_k(m)$ to the right, since this pays for all rows through
$c$.
