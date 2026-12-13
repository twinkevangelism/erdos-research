# A second-moment bound for repeated exterior marks

This note gives a restriction for the [bounded-depth argument](MARKS.md).
It does not depend on the conjectured formula for Erdős #272.

## Why this matrix

Applying the usual Ray-Chaudhuri–Wilson bound directly would require a
small set of permitted intersection *sizes* in a uniform family. This
problem permits every positive length. The alternative of estimating
the row nullity of the pair-incidence matrix only by missing pairs
already has a [quadratic obstruction](../../circuit-obstruction.md).

Instead use the Gram matrix of **mark** incidence, retaining an allowance
for pairs that meet only through cores. This is related in spirit to
fractional matching bounds for intersecting hypergraphs, but here the
mark sets themselves need not intersect. Standard reference for that
background: Z. Füredi, J. Kahn, P. Seymour,
[On the fractional matching polytope of a hypergraph](https://www.researchwithrutgers.org/en/publications/on-the-fractional-matching-polytope-of-a-hypergraph/).
The inequality below is proved directly. There is no priority claim.

## Integer recurrence

There are $q$ indexed rows, each with at most $k$ marks. A given site
is marked in at most $w$ rows. Assume at most $Pq$ ordered pairs
of distinct rows have disjoint mark sets. Take $k,w\ge1$, $P\ge0$
integers. Put $Q=P+1+k(w-1)$. Then $q\le Q$. Starting with $b=Q$,
repeat the following step for $k\ge2$:

1. Set $D=kb-w$. Stop if $D\le0$, $3w>2kb$ or $kD<4(k-1)^2w$.
2. Set $b'=Q+k-1-\lceil(k-1)^2w^2/D\rceil$. Stop if $b'\ge b$.
3. Replace $b$ by $b'$.

Every $b$ thus obtained bounds $q$ from above. In particular, one
iteration suffices for a valid bound. Keep $Q$ fixed throughout.

## Proof

Assume $q>0$ and pad each mark set to size $k$ with globally fresh
sites. This preserves disjointness between rows and the frequency
cap. Write $f_i$ for site frequencies and $f_{ij}$ for the number
of rows marking both $i$ and $j$. For $r$ marks shared by two rows,

$$
 [r>0]\le r-r(r-1)/k.
$$

Summing the cruder bound $[r>0]\le r$ gives $q\le Q$. With
$x=\sum_i f_i(w-f_i)/(qk)$, summing the sharper bound over distinct
ordered rows gives

$$
 q(q-1)\le Pq+qk(w-1-x)
      -\frac1k\left(\sum_{i\ne j}f_{ij}^2-qk(k-1)\right).
$$

Write $p_i=f_i/w$, $H=\sum_i p_i=qk/w$,
$\theta=1-x/w=\sum_i p_i^2/H$. Since $0\le p_i\le1$,
$p_ip_j\ge p_i+p_j-1$. Thus
$$
 \sum_{i\ne j}p_ip_j f_{ij}
 \ge qk(k-1)(1-2x/w).
$$
Hölder gives $\sum_i p_i^4\ge(\sum_i p_i^2)^3/H^2$.
For any current upper bound $q\le b$ put $\tau=w/(bk)$.
When $3w\le 2kb$,
$$
 \sum_{i\ne j}p_i^2p_j^2
 \le H^2\theta^2(1-\theta/H)
 \le H^2\theta^2(1-\tau\theta)
 \le H^2(1-\tau).
$$
The last inequality follows by differentiating $z^2(1-\tau z)$
on $[0,1]$. Cauchy–Schwarz now gives
$$
 \sum_{i\ne j}f_{ij}^2\ge
 \frac{(k-1)^2(w-2x)_+^2}{1-\tau}.
$$
Substituting and using $q\le b$ yields
$$
 q\le Q+k-1-kx-\frac{(k-1)^2(w-2x)_+^2}{kb-w}.
$$
For $k(kb-w)\ge4(k-1)^2w$ the right side is nonincreasing
on $x\ge0$. Taking $x=0$ and rounding proves the recurrence.

## Use in the mark bound

In (4) of MARKS.md, $P=2((j+1)p-1)$ by the endpoint and
mark-against-core counts. Apply the recurrence to the bound on the
*number of members* before multiplying by $k$. The same replacement
works for $2kh'+k(w-1)-1$ with $P=2kh'-2$, and for
$(2k-1)X\ell+k(w-1)$ with $P=(2k-1)X\ell-1$ in the outside
population from [the fringe restriction](FRINGE.md). If $X=0$, the
outside population vanishes directly.

For the example at the end of FRINGE.md, $w=57$, $o=2$, $s'=9$.
At the shallow depth $p=18$ with $j=k=3$, $P=142$. The successive
bounds are 311, 298, 297 members. The marks bound on this branch
therefore falls from 933 to 891. The outside-line estimate with
$X=6$, $\ell=2$ and $P=59$ falls from 228 to 206 members.
These are local inequalities, without any inference about the
combined numerical cutoff.

### Reproducible arithmetic controls

The following bounded test uses only the Python standard library. The
calculation was independently evaluated in JavaScript. It checks all
52,359 nonempty multisets of up to four nonempty mark sets on five sites.
Of these, 4,850 improve over $Q$. An overlapping control takes the
seven lines of the Fano plane each repeated 50 times. Each of the
seven sites has degree 150 and every pair of rows meets. The bound
falls from 448 to 350, attained by the repeated lines.

~~~python
from itertools import combinations_with_replacement

def refine(k, w, P):
    b = Q = P + 1 + k*(w-1)
    while k >= 2:
        D = k*b-w
        if D <= 0 or 3*w > 2*k*b or k*D < 4*(k-1)**2*w:
            break
        c = Q+k-1 - ((k-1)**2*w*w+D-1)//D
        if c >= b:
            break
        b = c
    return Q, b

examples = improved = 0
for q in range(1,5):
    for rows in combinations_with_replacement(range(1,32),q):
        w = max(sum((x >> i) & 1 for x in rows) for i in range(5))
        k = max(x.bit_count() for x in rows)
        P = (sum(not x & y for x in rows for y in rows)+q-1)//q
        Q, b = refine(k,w,P)
        if b < q:
            raise ValueError(rows)
        examples += 1
        improved += b < Q
print(examples, improved, refine(3,150,0))
~~~
