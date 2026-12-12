# An elementary bound for families with a common point

Let `[N] = {1,…,N}`. An arithmetic progression (AP) may have one or two terms.
Suppose that a family $\mathcal F$ of distinct subsets of $[N]$ has pairwise
nonempty AP intersections and every member contains $m$. Then

$$
|\mathcal F| \le \binom{N}{2}+1+
\left\lfloor\frac{\min(m-1,N-m)}{2}\right\rfloor.
$$

This is the fixed-centre form of Zhanfu Yang's starred bound
([arXiv:2607.23004](https://arxiv.org/abs/2607.23004), Theorem 1.4 and its proof).
We follow Yang's counting framework. The argument below proves the private-pair
step using the nearest point to the centre and reduces the staircase count to a
single rectangle, followed by an elementary estimate for pairs of coprime integers.
Compare also [Bie’s alternative proof](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/NearStar.md).
See also [Albayrak v3, Lemma 4.1 and Theorem 1.1](https://zenodo.org/records/24899950)
for the nearest-point proof and the starred equality analysis.
No dynamic program is required. This argument assumes a common point throughout.

## Private pairs and the counting reduction

Translate $m$ to $0$. Call a pair of distinct nonzero coordinates $u,v$ bad if
$\{0,u,v\}$ is not an AP. A pair is covered if both points belong to some
member of size at least four. Write $K$ for the number of covered bad pairs
and $Z$ for the subfamily of members of size at least four. A covered bad pair
rules out the corresponding triple by taking the intersection with its covering
member. Thus

$$
|\mathcal F|\le N+\binom{N-1}{2}-K+|Z|
=\binom N2+1+|Z|-K .
$$

Each non-AP $S\in Z$ contains a bad pair that occurs in no other member.
Take $a\in S\setminus\{0\}$ of least absolute value, reflecting if necessary
so $a>0$. If some $b\in S$ is not divisible by $a$, an AP in $S$ containing
$0,a,b$ would have positive difference $\delta\mid\gcd(a,|b|)$, so
$0<\delta<a$. It would contain $\delta$ between $0$ and $a$, a contradiction.
Otherwise every element of $S$ is divisible by $a$. Since $S$ is not an AP,
some multiple of $a$ between its extremes is missing. Choose an extreme $b$
so that this missing multiple lies between $0$ and $b$. Every AP through
$0,a,b$ has difference dividing $a$ and must include the missing multiple.
In either case no AP in $S$ contains $0,a,b$. This makes $\{a,b\}$ bad.
A second member containing it would give such an AP by intersection with $S$.

It remains to charge APs in $Z$ to other covered bad pairs. For each positive
difference $d$, write such an AP as $d[-l,r]$, an integer interval scaled
by $d$, with $l,r\ge0$ and $l+r\ge3$. Let $S_d$ be the set of its possible
endpoint pairs in $Z$. In scaled coordinates let $P_d$ count the covered bad
pairs $\{a,b\}$ inside these intervals with $\gcd(|a|,|b|)=1$.
In the original translated coordinates such pairs have gcd exactly $d$.
Hence different differences use disjoint pairs, all distinct from those
already assigned to non-APs. We obtain

$$
|Z|-K\le\sum_{d:S_d\ne\varnothing}(|S_d|-P_d).
$$

## Completing the rectangle

Fix a nonempty $S_d$ and let $L$ be the largest attained $l$ and $R$ the
largest attained $r$. When $\min(L,R)\le1$, reflect so $L\le1$. Assign
$(0,r)$ to $\{1,r\}$ for $r\ge3$ and $(1,r)$ to $\{-1,r\}$ for
$r\ge2$. These are distinct covered coprime bad pairs, so $|S_d|\le P_d$.

Let $L,R\ge2$. Add every missing cell $(l,r)$ of
$[0,L]\times[0,R]$ with $l+r\ge3$. This can only increase or preserve
the difference between the number of cells and the number of covered
coprime bad pairs. Indeed, pairs on either side of zero are already covered
because each endpoint maximum is attained. For a newly covered mixed pair
$\{-a,b\}$ with $a,b>0$, the cell $(a,b)$ was missing and is now added.
The pair is bad, so $a+b\ge3$, and distinct pairs give distinct cells.

The completed rectangle has $(L+1)(R+1)-6$ cells. Write $C(L,R)$ for
the number of unordered coprime pairs of distinct integers in
$[-L,R]\setminus\{0\}$. Exactly three are good, namely
$\{-2,-1\},\{-1,1\},\{1,2\}$. Every coprime bad pair is now covered,
since the cell $(L,R)$ is present. With $n=L+R$, it follows that

$$
|S_d|-P_d\le LR+n-2-C(L,R).
$$

We prove below that $C(L,R)\ge LR+n-3$. Consequently each difference
contributes at most one, and can contribute positively only if both
$2d\le m-1$ and $2d\le N-m$. Counting these differences proves the bound.

## Counting coprime pairs

For each prime $p$, at most $\lfloor L/p\rfloor+\lfloor R/p\rfloor
\le\lfloor n/p\rfloor$ of the $n$ nonzero coordinates are divisible by $p$.
Counting pairs sharing a prime divisor gives

$$
C(L,R)\ge \binom n2-\sum_{p\le n}\binom{\lfloor n/p\rfloor}{2},
$$

where sums over $p$ are over primes. Subtract
$\lfloor n^2/4\rfloor+n-3$ from the right side and call the result $D(n)$.
Since $LR\le\lfloor n^2/4\rfloor$, nonnegative $D(n)$ suffices.

For $4\le n\le32$, only $p=2,3,5,7,11,13$ can contribute. Direct substitution
gives the following values in order of increasing $n$.

| Range | $D(n)$ |
| --- | --- |
| 4–12 | 0, 1, −1, 1, 0, 1, −1, 3, −1 |
| 13–22 | 4, 2, 2, 1, 8, 2, 10, 6, 7, 5 |
| 23–32 | 15, 7, 14, 12, 16, 12, 25, 10, 24, 23 |

For $n=6,10,12$ the deficit of one matters only when $L=R$, since
these $n$ are even. If $L=R=3$ or $5$, there is one fewer multiple of
$2$ than the bound $\lfloor n/2\rfloor$, improving the pair count by
at least one. If $L=R=6$, the pair $\{-6,6\}$ was counted twice, for
$2$ and $3$. This also improves the bound by one.

For $n\ge33$, primes beyond $7$ are of the form $6k\pm1$ with $k\ge2$.
For $x=6k$,

$$
\frac1{(x-1)^2}+\frac1{(x+1)^2}
=\frac{2(x^2+1)}{(x^2-1)^2}
\le\frac{2}{(x-3)(x+3)}
=\frac13\left(\frac1{x-3}-\frac1{x+3}\right).
$$

The inequality follows from $(x^2-1)^2-(x^2+1)(x^2-9)=6x^2+10>0$.
Summing the last expression over $k\ge2$ gives $1/27$. Hence

$$
\sum_p p^{-2}\le \frac14+\frac19+\frac1{25}+\frac1{49}+\frac1{27}
=\frac{60667}{132300}<\frac{23}{50}.
$$

Also $\sum_{p\le n}p^{-1}\ge\sum_{p\le29}p^{-1}>3/2$ by adding the
first ten terms. Since $n/p\ge1$ throughout the finite sum,

$$
\sum_{p\le n}\binom{\lfloor n/p\rfloor}{2}
\le\frac{n^2}{2}\sum_{p\le n} p^{-2}-\frac n2\sum_{p\le n}p^{-1}
<\frac{23n^2}{100}-\frac{3n}4.
$$

Therefore $D(n)>n^2/50-3n/4+3$, which is $3/100$ at $n=33$ and
increases thereafter. This proves the claimed coprime-pair estimate and
completes the argument.

For $N=13$ only the row $4$–$12$ is needed, since $L+R\le N-1$.
The bound is $82$ at $m=7$ and at most $81$ at every other centre.

At order 14, the corresponding bound is 95, attainable only with a common centre at 7 or 8 among starred families. The first table row and $D(13)=4$ suffice.
