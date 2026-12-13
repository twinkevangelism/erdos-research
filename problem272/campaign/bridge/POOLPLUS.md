# A local lower bound for unfilled triples

**Written argument and finite local calculation for review.** For a set
$S$ of integers let $A$ be a longest AP in $S$, $a=|A|\ge2$,
$e=|S|-a$. The exterior points are $S\setminus A$. A triple is filled
when the shortest AP containing it is a subset of $S$. The shortest AP
has endpoints the extremes and step the greatest common divisor of the
two gaps. Let $U(S)$ count unfilled triples. In a family with AP
intersections, each such triple occurs in only one member, since any AP
containing the triple contains its shortest AP.

The function **better(a,e)** in [poolplus.py](poolplus.py) returns a
lower bound for $U(S)$ on $2\le a\le100$, $1\le e\le15$ and returns
zero outside that range. Take the maximum with any other verified
lower bound. It uses no external table or Lean result. The estimate
adds counts for disjoint triple types and discards the rest.

Scale the core to $A=\{0,\ldots,a-1\}$. This affine change of coordinates
preserves the filled condition. An exterior point is aligned if its new
coordinate is an integer. The other points are called off-grid. Every
aligned point has gap at least two from the nearer endpoint of $A$,
since a gap of one would extend $A$.

## Two bounds for arbitrary core sizes

The following arguments justify the two baseline terms in
[model.py](model.py), independently of the finite local refinement.
They apply to all $s=|S|\ge 2$, $a\ge 2$. They follow the longest-core
and totient counting methods in Li Xiang's development. In particular,
the first formula agrees with
[actual_union_core_source](https://github.com/lixiang90/Erdos272/blob/e73774037872e5668a87099153c070d812d2c9f9/formal/Erdos272/Core/N200000/CoreUnionSource200000.lean).

**Prime classes.** Fix an exterior point $x=P/q$ in lowest terms, $q>0$.
For distinct core points $y,z$, the step of their hull with $x$ is $r/q$,
where $r=\gcd(|P-qy|,|P-qz|)$ is coprime to $q$ and divides $|y-z|$.
If $r>1$ then some prime $p<a$ dividing $r$ forces $y,z$ to lie in
the single residue $qy\equiv qz\equiv P\pmod p$. This accounts for at
most $\binom{\lceil a/p\rceil}{2}$ pairs per such prime.
If $r=1$ and $q=1$ the hull cannot be filled, as the core would extend.
For $r=1$ and $q>1$, all filled hulls of this type form a single AP of
step $1/q$ through $x$, of size at most $a$. It contains at most
$\lceil a/q\rceil$ integers. The corresponding pairs can be charged
to any prime $p$ dividing $q$, unused above. If $p\ge a$ there are
no such pairs. Taking the union bound and summing over exterior
points proves

$$
 U(S)\ge e\max\left(0,\binom a2-
       \sum_{\substack{p<a\\p\ {\rm prime}}}
       \binom{\lceil a/p\rceil}{2}\right).
$$

**Totient count.** For each integer $2\le k<s$, partition the sorted
points of $S$ into $k$ consecutive blocks of sizes differing by at most
one, indexed from zero. For a $(k+1)$-term AP $y_0<\cdots<y_k$ in $S$,
take the least $j$ for which the block of $y_j$ has index less than $j$.
Such a $j$ exists by the last term. The block indices are nondecreasing,
so both $y_{j-1}$ and $y_j$ are in block $j-1$. This adjacent pair
determines the AP because its block gives its index. The number of
these APs is therefore at most the sum of the binomials of block sizes,
which equals

$$
 T(s,k)=s t-k\binom{t+1}{2},\qquad t=\lfloor(s-1)/k\rfloor.
$$

This is attained on $[s]$, by summing $s-kd$ over steps $1\le d\le t$.
Each AP of length $k+1$ is the hull of exactly $\varphi(k)$ triples,
using the endpoints and one intermediate point whose index is coprime
to $k$. On $[s]$ every triple is filled, so
$\sum_{k=2}^{s-1}\varphi(k)T(s,k)=\binom s3$. In $S$, lengths greater
than $a$ are unavailable. Subtracting the bound for all filled triples
gives

$$
 U(S)\ge\sum_{k=a}^{s-1}\varphi(k)T(s,k).
$$

All three bounds concern the same pool of unfilled triples, so the
combination uses a maximum.

## One aligned point and two core points

On each side independently, order the aligned exterior points by increasing
gap $g$ from the nearer endpoint. For a point of rank $i$ (starting at 1)
the distances to core sites are $g,\ldots,g+a-1$. A pair of these distances
has gcd $h\le a-1$. To give a filled triple it must satisfy

* $h\nmid g-1$, since the immediate neighbor beyond the core is missing.
* $\lceil g/h\rceil\le i$, since that many aligned sites on this side are
  needed in the hull, including the point itself.

For each fixed $g$, count pairs with gcd exactly $h$ in descending order
of $h$. Count all pairs of multiples of $h$, then subtract the exact
counts for its larger multiples. Values below $\lceil g/15\rceil$ and
$h=1$ can be skipped. For $h\ge g$ allow all surviving pairs. For $h<g$
the hull also requires the earlier gap $g-h$. Distinct such $h$ require
distinct earlier gaps. Thus we allow only the largest $i-1$ surviving
counts for $h<g$ (or all when fewer).

Maximize the sum of these allowances over increasing sequences of gaps.
The array in the function **_aligned** processes each candidate gap once
and updates ranks in descending order. An entry for rank $i$ is the
maximum over skipping this gap and appending it to the previous rank.
Entries start at zero, a safe relaxation. The last gap to inspect is
$15(a-1)$ because larger gaps have no eligible step. Any trailing gaps
beyond that limit can be dropped, so the code takes the running
maximum of the final entries across ranks.

## One off-grid point and two core points

Suppose there are $R$ off-grid points. Fix one of them $x=p/q$ in
lowest terms. Every filled triple through $x$ and two core sites has
hull step $h=r/q$, with $\gcd(r,q)=1$, since the integer numerator of
the step divides $|p-qy|$ for a core point $y$ in the triple.
For each such $h$ the union of all the hulls is one step-$h$ AP in
$S$ through $x$. Integer sites in this AP occur every $q$ steps.

If $q=2$, there are at most $\lfloor a/2\rfloor$ pairs with midpoint
$x$. Every remaining step class has another off-grid site, the closest
at distance $2h$ from $x$. If the union AP has $L$ off-grid sites besides
$x$, it has at most $L+2$ integer sites. Equality requires integer sites
at both ends, so the pair $x-h,x+h$ consists of integers. If all $L+2$
integer sites are in the core, this midpoint pair was already counted.
Thus each class contributes at most $\binom{L+2}{2}-1$ nonmidpoint pairs.
There is at most one class for each nearest off-grid distance.

For $q\ge3$ each union AP with two core sites contains another off-grid
site at nearest distance $h$ or $2h$ from $x$. Indeed between consecutive
integer sites there are at least two off-grid sites, and the AP has at
least four terms. Thus at most two classes have a given nearest distance.
With at most $L$ other off-grid sites in either class, the two together
contribute at most

$$
 2\binom{\lfloor(L+1)/2\rfloor+1}{2}
 \le\binom{L+2}{2}-1\qquad (L\ge1)
$$

by considering the two parities. The same bound is valid for a single
class. Order the distinct nearest distances increasingly. At the $i$-th,
each class can use at most $R-i$ other off-grid sites, because at least
$i-1$ distinct ones are closer. Allowing midpoint pairs as well, the
number of filled pairs for each off-grid $x$ is at most

$$
 \lfloor a/2\rfloor+
 \sum_{L=1}^{R-1}\left(\binom{L+2}{2}-1\right)
 =\lfloor a/2\rfloor+\binom{R+2}{3}-R .
$$

The unfilled count for this point is at least the positive part of
$\binom a2$ minus this allowance.

## Two aligned exterior points and one core point

For points on the same side, count only pairs whose ranks differ by one
or two. Write $\Delta$ for their distance. A filled triple containing
both and a core site has integer step $h\ge2$ (step one would fill the
missing neighbor of the core), and $\Delta/h$ is at most the difference
of ranks. Thus $h$ is either $\Delta$ or $\Delta/2$. When both are
possible, the candidate core sites for the first are contained in the
residue class for the second. In every case there are at most
$\lceil a/2\rceil$ possible core sites. Charge at least $\lfloor a/2\rfloor$
unfilled triples for each of these exterior pairs.

For points on opposite sides, let $i,j$ be their ranks and $r=i+j$.
Their distance $\Delta$ is at least $a+3$. A filled triple using a core
site has step $h\ge2$ and $q=\Delta/h\ge2$. The progression between
the two exterior points contains at most $r$ aligned exterior sites and
at most $1+\lfloor(a-1)/h\rfloor$ core sites. Thus

$$
 q\le r+\lfloor(a-1)/h\rfloor .
$$

Among the interior positions $t=1,\ldots,q-1$ on this progression only
ones with $\gcd(t,q)=1$ produce the specified hull step. This bounds
the number of core sites for this $h$ by
$\min(\varphi(q),1+\lfloor(a-1)/h\rfloor)$. Sum over eligible divisors.
If $\Delta\ge(r+1)a$ then $h\ge a$ by the displayed inequality, so
$q\le r$ and there are at most $r-1$ candidates. The function
**_opposite** maximizes this allowance over all smaller distances and
the last bound, then subtracts it from $a$ with a lower limit of zero.

## Combining the counts and checking

For each total number of aligned points take the least sum over all
splits between left and right, using reflection to omit duplicates.
Add the contribution from off-grid points and minimize over the number
of aligned points. The resulting integer depends only on $a,e$.

Run **python -OB poolplus.py** with one process. It evaluates all 1,485
cells and independently checks the inequality on every non-AP subset of
$\{0,\ldots,11\}$ up to translation. The control explicitly enumerates
contained APs and the hull of each triple. This checks 2,018 sets.
These controls test the implementation and do not replace the argument.
The extended control **python -OB -c "import poolplus as p; p._check(14)"**
checked 8,154 sets. The sum of the 1,485 table entries was 12,976,128.
