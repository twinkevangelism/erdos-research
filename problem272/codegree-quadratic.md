# A quadratic threshold for an intersection length cap

Suppose a family $\mathcal F$ of distinct subsets of $[n]$ has every
distinct intersection an arithmetic progression (AP) of length between
one and $L$. This places no direct restriction on the progressions
inside an individual member. Take $L\ge8$ an integer.

**Theorem.** For $n\ge8L^2$ the exact maximum is

$$
B(n)=1+\binom n2+\left\lfloor\frac{n-1}{4}\right\rfloor.
$$

A family with no common point satisfies $|\mathcal F|\le1+\binom n2$.
This improves the [cubic threshold](codegree-cubic.md) by counting
progression members globally. We use its shared-point label argument
and its treatment of a single avoider.

For the lower bound, take all singletons, pairs and triples through a
median $c$ of $[n]$. For each $1\le d\le\lfloor(n-1)/4\rfloor$ replace
the triples $c+d\{-2,0,1\}$ and $c+d\{-1,0,2\}$ by

$$
c+d[-2,1],\quad c+d[-1,2],\quad c+d[-2,2].
$$

Here intervals have integer points. The removed triples are distinct
by their differences' gcd. They are exactly the nonprogression triples
through $c$ in the corresponding five-term AP. Thus the remaining
short members meet all added members in APs. Two added members meet in
an AP containing $c$. The resulting size is $B(n)$.

## Members that are not progressions

Let $E_s$ be the maximum number of **non-AP** members of size at least
$s$ through a pair. Then

$$
\begin{aligned}
E_2&\le n-2+(L-1)(L-2)\le9n/8,\\
E_s&\le(n-2)/(s-L)+(L-1)(3L-2)/2 \qquad(s>L).
\end{aligned} \tag{1}
$$

Indeed, for each fixed pair consider the shared parts $S(A)$ from
[the label argument](codegree-cubic.md). At most $(L-1)(L-2)$
members have a non-AP shared part. If $S(A)$ is an AP and $A$ is
not, at least one of the $n-2$ possible private points is needed.
This proves the first inequality. For the second, add the bound
$(L-1)(L+2)/2$ on AP shared parts of length above $L$. Any remaining
member of size at least $s$ needs at least $s-L$ private points.

**Divisor refinement without a length cap.** For a pair of distance
$\delta$, every reduced denominator $j$ in the normalized coordinates
divides $\delta$. In the label argument the two labels' denominators
are distinct. Thus the contribution from non-AP shared parts is
at most $\tau(\delta)(\tau(\delta)-1)$, where $\tau$ counts positive
divisors. In particular, even without any cap the number of non-AP
members through this pair is at most

$$
n-2+\tau(\delta)(\tau(\delta)-1).
$$

## Members that are progressions

Suppose the family is nonstarred and has at least two members, so no
member has size zero or one. Let $P$ count its AP members. We claim

$$
P\le n(9L/8+1+\log n)<0.065\binom n2. \tag{2}
$$

For a fixed step $d$, all the AP members of that step lie in the same
residue class, since they pairwise intersect. As intervals in this
class they have a common point, by comparing the largest lower and
smallest upper endpoint. There are at most $L(L+1)/2$ of length at
most $L$, by counting the two extents from that point. The longer
ones have distinct left endpoints by the intersection cap, so number
at most $\lceil n/d\rceil-L\le n/d$ when present.

Take $k=\lfloor n/L\rfloor$. Use these counts for $d\le k$. For
$k<d<n$ use the number of pairs of endpoints in one residue class,
at most $\tfrac12(n/d+1)n/d$. By $\sum_{d>k}d^{-2}\le1/k$,

$$
P\le n(L+1)/2+n^2/(2k)+n(1+\log n).
$$

Here $k\ge63n/(64L)$ since $n\ge8L^2$ and $L\ge8$. Thus
$(L+1)/2+n/(2k)\le9L/8$. The ratio in (2) is bounded by
$2(9\sqrt{n/8}/8+1+\log n)/(n-1)$, decreasing for $n\ge512$
and less than $0.065$ at $512$.

## Counting the whole family

The [starred bound](STAR.md) handles a common
point. Otherwise set $T=n/(3L)\ge8L/3$. Suppose some point $c$ has
smallest avoider size $t\ge T$. Write $G$ for the members avoiding
$c$ and $H$ for the others.

If $t\ge n/6$, selecting $t$ points per avoider and applying
Cauchy-Schwarz to their point degrees yields

$$
|G|\le\frac{n(t-L)}{t^2-Ln}\le\frac6{1-36L/n}<14.
$$

When $|G|\ge2$, at most $L$ pairs through $c$ can be members since
their other point lies in all avoiders. Adding the missing rooted
pairs and singleton to $H$ gives $|H|\le B(n)-(n-L)$. As $n\ge8L^2$
and $L\ge8$ this leaves room for $G$ in the stronger bound.
When $|G|=1$, the single-avoider argument in
[the cubic proof](codegree-cubic.md) gives that stronger bound directly.

If $T\le t<n/6$ count only the non-AP members of $G,H$, denoted
$G',H'$. Every member of $H'$ meets a fixed smallest avoider, so
$|H'|\le tE_2$. Counting pairs in $G'$ gives
$|G'|\binom t2\le\binom n2 E_t$. By (1),

$$
\frac{|H'|}{\binom n2}<\frac{3n}{8(n-1)}<0.376.
$$

Since $n\le3Lt$ and $t\ge8L/3$, we have $n/(t-L)\le24L/5$. Hence

$$
\frac{|G'|}{\binom n2}\le
\frac{24L/5+(L-1)(3L-2)/2}{\binom{8L/3}{2}}<0.533.
$$

Here $\binom u2=u(u-1)/2$ for real $u$. Dividing numerator and
denominator by $L^2$ shows the last ratio decreases from its value
at $L=8$. Together with (2) these estimates sum to less than one.

Finally suppose every point has an avoider smaller than $T$. Choose
a smallest member $A$, of size $r<T$, and for each $x\in A$ an
avoider $B_x$ of size less than $T$. Every non-AP member meets $A$
at some $x$ and $B_x$ at some $y\ne x$. Thus

$$
|\mathcal F|-P\le\sum_{x\in A}|B_x| E_r\le rTE_r.
$$

For $r\le L+1$ we have $rE_r\le(9/8)^2Ln$ by (1). For $r\ge L+2$
use $r/(r-L)\le L/2+1$ to get

$$
rE_r\le (L/2+1)n+\tfrac32L^2 T=(L+1)n\le(9/8)Ln .
$$

In either case $|\mathcal F|-P\le27n^2/64$. Adding (2) gives
$|\mathcal F|<\binom n2$ since $n\ge512$. This proves the theorem.
