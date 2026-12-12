# Finite families of cube collisions and the cost of simultaneous prefixes

The four identities below give an unconditional bound for the full cube
problem. Every set $A$ of positive roots with Sidon cubes satisfies

$$
\liminf_{N\to\infty}\frac{|A\cap[1,N]|}{N}
\le \frac{14279}{15600}<\frac{11}{12}.
$$

There is also a distinction between the two optimization problems that
persists at arbitrarily large scales. For the **restricted problem** of
avoiding all dilates of just the first two identities, every sufficiently
large interval $[1,N]$ admits a set of size at least $14N/15$. No single
set can meet that threshold on all sufficiently large prefixes. This
separation concerns a fixed threshold for that restricted problem. It
does not settle either part of Erdős #1206.

## 1. Two optimization formulas

Write $[N]=\{1,\ldots,N\}$. A collision pattern is the support of two
distinct unordered pairs with equal sums of cubes, including the possibility
of a repeated summand. Let $\mathcal F$ be a finite list of such patterns.
A set is *free* here if it contains no $qE$ with $q\ge1$ integral and
$E\in\mathcal F$. Let $g(N)$ be the largest size of a free subset of
$[N]$, and let $L$ be the supremum of lower natural densities of free sets.
For the corresponding simultaneous prefix optimum $D_{\mathcal F}$,
the elementary compactness proof of [the fixed-threshold criterion](THEORY.md)
gives $L=\sup_M\inf_{N\ge M}D_{\mathcal F}(M,N)$.

Take a finite set of primes $P$ containing every prime factor of every
entry in the patterns. Put

$$
S=\{s\ge1:\text{every prime divisor of }s\text{ lies in }P\},\qquad
T=\{t\ge1:\gcd(t,\prod_{p\in P}p)=1\},\qquad
\rho=\prod_{p\in P}(1-1/p).
$$

Write $f(m)$ for the maximum size of a free subset of $S\cap[m]$, with
$f(0)=0$. Then

$$
U:=\lim_{N\to\infty}\frac{g(N)}N
=\rho\sum_{s\in S}\frac{f(s)-f(s-1)}s,\qquad
L=\rho\max_{B\subseteq S\ \mathrm{free}}\sum_{s\in B}\frac1s.
\tag{1}
$$

The second optimum is attained by a free set with a natural density.
The two formulas use established methods. For forbidden quotients see
[Khovanova and Konyagin, §2, especially Lemmas 12–17](https://arxiv.org/pdf/1104.0441#page=7).
For dilates see [Chung, Erdős and Graham](https://cseweb.ucsd.edu/~fan/research/papers/linear.pdf)
and [Veselinov, Corollary 1.2 and the attribution to Graham, Witsenhausen
and Spencer](https://arxiv.org/pdf/2604.15515#page=2).
Here are the arguments for the stated families.

**Proof.** Each integer is uniquely $ts$ for $t\in T$, $s\in S$.
Every copy $qE$ lies in one $tS$, obtained by factoring $q=tu$ with
$u\in S$. Thus choices in distinct $tS$ are independent.
Write $T(x)=|T\cap[1,x]|$. Periodicity gives $T(x)=\rho x+O_P(1)$.
Consequently

$$
g(N)=\sum_{t\in T,\ t\le N}f(\lfloor N/t\rfloor)
=\sum_{s\in S}(f(s)-f(s-1))T(N/s).
$$

The increments are zero or one and vanish off $S$. Divide by $N$ and
pass to the limit by domination by $1/s$, since
$\sum_{s\in S}1/s=1/\rho$.

The maximum reciprocal weight $W$ exists by compactness, or by stabilizing
successive membership bits in a maximizing sequence. A finite forbidden
copy cannot appear in the limit, and the reciprocal tail tends to zero
uniformly. For a maximizer $B$, the free set $\bigcup_{t\in T}tB$ has
count $\sum_{s\in B} T(N/s)$ through $N$. The same domination gives
density $\rho W$. Conversely, for any free $A$, its restriction to each
$tS$ has weight at most $W/t$. Therefore

$$
\sum_{n\in A\cap[N]}\frac1n
\le W\sum_{t\in T\cap[N]}\frac1t
=\rho W\log N+O_P(1).
$$

Here partial summation was used on $T$. Writing $A(m)=|A\cap[m]|$, the
identity

$$
\sum_{n\in A\cap[N]}\frac1n
=\frac{A(N)}N+\sum_{m=1}^{N-1}\frac{A(m)}{m(m+1)}
\tag{2}
$$

shows that any eventual lower bound $d$ for $A(m)/m$ gives a lower
bound $d\log N-O_d(1)$ on the left, with the constant also depending on
the starting point. This proves (1).

**Moving start.** For $1\le M<N$ there is a uniform finite bound

$$
D_{\mathcal F}(M,N)\le L+O_P\left(\frac1{\log(N/M)}\right).
$$

Indeed suppose $A\subseteq[N]$ is free and satisfies $A(m)\ge dm$
for $M\le m\le N$. Subtract (2) at $M$ from (2) at $N$. The harmonic
weight of $A$ in $(M,N]$ is at least $d\log(N/M)-O(1)$, using
$A(M)/M\le1$ and the elementary harmonic sum estimate. The part from
$t>M$ has weight at most
$W\sum_{M<t\le N,\ t\in T}1/t=L\log(N/M)+O_P(1)$.
The part from $t\le M$ costs at most

$$
\sum_{s\in S}\frac1s\sum_{M/s<t\le M}\frac1t
\le\sum_{s\in S}\frac{1+\log s}{s}<\infty.
$$

The last convergence follows by geometric series in the finitely many
prime exponents. This gives the bound. The set attaining natural density
$L$ in (1) gives a matching lower limit as $M\to\infty$, uniformly in
$N\ge M$. Thus $D_{\mathcal F}(M,N)\to L$ whenever both $M$ and $N/M$
tend to infinity. In the same regime the minimum of the separate
optima $g(m)/m$ on $[M,N]$ tends to $U$ by convergence in (1).

**Where the gap comes from.** For a maximizing $B$ in (1), sum the
nonnegative prefix deficits to obtain

$$
U-L=\rho\sum_{m\ge1}\frac{f(m)-|B\cap[m]|}{m(m+1)}.
\tag{3}
$$

Indeed $1/s=\sum_{m\ge s}1/(m(m+1))$ in each of the two convergent
series. Equality $U=L$ is equivalent to the existence of a single free
$B\subseteq S$ maximizing every smooth prefix.

## 2. A forced gap for any finite list containing 1729 and 4104

Use the following patterns. For a sorted row $(a,b,c,d)$ the identity is
$a^3+d^3=b^3+c^3$.

| Pattern | Roots | Common sum |
| --- | --- | ---: |
| $E_1$ | $1,9,10,12$ | 1729 |
| $E_2$ | $2,9,15,16$ | 4104 |
| $E_3$ | $2,15,33,34$ | 39312 |
| $E_4$ | $8,29,50,53$ | 149389 |

Suppose $\mathcal F$ contains at least $E_1,E_2$. Up to root 23 these
are the only two collisions, as can be checked by the 276 pair additions
below. In particular every pattern in the list or any of its dilates
contained in $[23]$ is among these two. Both rows lie in $S$.

* If $9\notin B$, the deficit in (3) is at least one for every
  $9\le m\le11$, since those prefixes are collision-free.
* If $9\in B$, at least two other roots must be missed through 16,
  since the two rows meet only in 9. For every $16\le m\le23$, removing
  9 alone would suffice on $S\cap[m]$. The deficit is at least one
  throughout this range.

Thus every such finite family satisfies

$$
U-L\ge \rho\min\{1/9-1/12,1/16-1/24\}=\rho/48>0.
$$

This bound depends on $P$. It gives no uniform gap as more primes enter.
Also $T$ itself is free, since every row has an entry greater than one,
so any fixed finite list admits positive natural density. In fact (1)–(3)
and the same conclusions hold for arbitrarily many such patterns over a
**fixed finite** $P$, since all forbidden copies still have finite support.

## 3. A numerical separation for the first two rows alone

Write $v_p(n)$ for the exponent of $p$ in $n$. Keep all roots with
$v_3(n)\equiv0,1\pmod3$. This is free for $E_1,E_2$, since each dilate
uses all three classes. The frequencies of the three classes are
$9/13,3/13,1/13$ by the geometric series for $v_3$. Thus $L\ge12/13$.

For a separate finite solution, also keep the discarded $n\in(3N/4,N]$
with $4\nmid n$ and $5\nmid n$. None participates in a complete copy
inside $[N]$. In $E_1$ the only entries above three quarters of its largest
entry are 10 and 12. In $E_2$ they are 15 and 16. Each is divisible by
4 or 5. The extra fraction tends to
$(1/4)(1/13)(3/4)(4/5)=3/260$, so $U\ge243/260$.
Here and below finite conditions on distinct prime valuations have product
frequencies by the Chinese remainder theorem. One may truncate an unbounded
valuation at $h$ with error at most $p^{-h}$.

The upper certificate in §4 gives $L\le531/572$. In particular

$$
L\le531/572 < 14/15 < 243/260\le U,\qquad U-L\ge9/1430.
$$

Hence for some fixed $M$ all separate optima $g(m)/m$ for $m\ge M$
exceed $14/15$. Yet for **every** fixed $M$ there is an $N\ge M$ with
$D_{\{E_1,E_2\}}(M,N)<14/15$, by compactness. This explicitly separates
the quantifiers under homogeneous dilation constraints.

## 4. Explicit upper certificates

Assign a nonnegative integer $w_r(q)$ to the dilate $qE_r$.
For a root $n$, suppose that

$$
\sum_r\sum_{e\in E_r,\ e\mid n} e\,w_r(n/e)\le C.
\tag{4}
$$

Every free $A$ omits a root from each dilate. Give a dilate weight
$w_r(q)/q$ and charge it to an omitted root in it. The total charged to
$n$ is at most $C/n$ by (4). If $K$ bounds the entries of all the rows,

$$
\sum_{q\le N/K}\frac{\sum_r w_r(q)}q
\le C\sum_{n\in[N]\setminus A}\frac1n.
$$

Let $\mu$ be the ordinary mean of $\sum_r w_r(q)$, which exists in the
examples below by the valuation frequencies. By partial summation the
left side is $(\mu+o(1))\log N$. Subtracting the forced omissions from
the harmonic sum and using (2) bounds the lower density by $1-\mu/C$.
The same bound holds for upper logarithmic density.

**Two rows.** Set $k=v_3(q)\bmod3$, $i=v_2(q)$. The weights $(w_1,w_2)$
are $(33,11)$ for $k=0,i<2$, $(20,0)$ for $k=0,i\ge2$, and $(18,0)$
for $k=1,i=0$. All other weights vanish. Their mean is
$(9/13)(3\cdot44/4+20/4)+(3/13)(18/2)=369/13$.
The table gives bounds for the left side of (4), now with
$k=v_3(n)\bmod3$ and $i=v_2(n)$. To upper-bound it one can allow
all odd factors other than 3 to divide $n$, and take $v_3(n)\ge3$
in its prescribed class. This can only add nonnegative terms.

| $k$ | $i=0$ | 1 | 2 | 3 | 4 | 5 | $\ge6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 195 | 385 | 372 | 220 | 396 | 396 | 220 |
| 1 | 183 | 345 | 396 | 396 | 240 | 240 | 240 |
| 2 | 396 | 396 | 396 | 180 | 180 | 180 | 180 |

Thus $C=396$ suffices and $1-\mu/C=531/572$.

**Four rows.** This certificate applies to the full Sidon-cube problem.
Use the column index $c=2\min(2,v_2(q))+\min(1,v_5(q))$ and the same
$k$ as above. Each entry is $(w_1,w_2,w_3,w_4)$, with a dash denoting
the zero vector.

| $k$ | $c=0$ | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 74,26,21,6 | 51,18,0,6 | 74,24,22,0 | 51,18,0,0 | 53,19,0,0 | 51,15,0,0 |
| 1 | 21,16,0,1 | 24,0,0,0 | 0,2,0,1 | — | — | — |
| 2 | 0,9,0,0 | 6,9,0,0 | — | — | — | — |

The column frequencies are $(8,2,4,1,4,1)/20$. Summing within entries
and taking the dot product with the integer numerators gives
$2069,364,102$ respectively. Hence
$\mu=(9\cdot2069+3\cdot364+102)/260$. Here are bounds for (4) after
maximizing over $v_5(n)$, with $i,k$ referring to $n$.

| $k$ | $i=0$ | 1 | 2 | 3 | 4 | 5 | $\ge6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 0 | 899 | 900 | 899 | 659 | 899 | 899 | 851 |
| 1 | 877 | 900 | 897 | 897 | 900 | 897 | 897 |
| 2 | 900 | 900 | 900 | 648 | 792 | 648 | 648 |

The largest valuations of entries at 2, 3, 5 are respectively 4, 2, 2.
Consequently one can cap $v_2(n)$ at 6 and $v_5(n)$ at 3 without
changing any contribution. Choose $v_3(n)=3+k$ and include the remaining
prime factors of the rows to allow every possible contribution. Thus
$C=900$ suffices, giving $1-\mu/C=14279/15600$.
The charging argument uses $q\le N/53$ for these four rows, or $q\le N/16$
for the first two. By restriction to the four rows and the moving-start
bound in §1, even the **full** cube problem satisfies

$$
D(M,N)\le D_{\{E_1,E_2,E_3,E_4\}}(M,N)
\le \frac{14279}{15600}+O\left(\frac1{\log(N/M)}\right)\quad(M<N).
$$

Only the upper bound transfers to the full problem. The constructed
sets for a smaller family could violate other collision constraints.

## 5. Rechecking the arithmetic

This deterministic Python 3 snippet checks all pair sums through root 23,
the four identities, both finite load tables, and the means. The tables
were found by exploratory optimization. Only the displayed integers and
the arguments above enter the proof. No optimality of the weights is
claimed. The code uses integer arithmetic and exact fractions.

```python
from fractions import Fraction
from itertools import combinations_with_replacement

E = [(1,9,10,12), (2,9,15,16), (2,15,33,34), (8,29,50,53)]
def check(cond):
    if not cond:
        raise ValueError("certificate mismatch")

pairs = {}
for x,y in combinations_with_replacement(range(1,24), 2):
    pairs.setdefault(x**3+y**3, []).append((x,y))
check({s:p for s,p in pairs.items() if len(p)>1} ==
      {1729:[(1,12),(9,10)], 4104:[(2,16),(9,15)]})
for (a,b,c,d), s in zip(E, [1729,4104,39312,149389]):
    check(a**3+d**3 == b**3+c**3 == s)

z = (0,0,0,0)
W = [[(74,26,21,6), (51,18,0,6), (74,24,22,0),
      (51,18,0,0), (53,19,0,0), (51,15,0,0)],
     [(21,16,0,1), (24,0,0,0), (0,2,0,1), z,z,z],
     [(0,9,0,0), (6,9,0,0), z,z,z,z]]

def weights(r, k, i, j):
    if r == 4:
        return W[k][2*min(2,i)+min(1,j)]
    if k == 0:
        return (33,11) if i < 2 else (20,0)
    return (18,0) if k == 1 and i == 0 else (0,0)

def v(n,p):
    h = 0
    while n % p == 0:
        n //= p
        h += 1
    return h

def load(r, n):
    total = 0
    for a, row in enumerate(E[:r]):
        for e in row:
            q, rem = divmod(n,e)
            if rem == 0:
                total += e * weights(r, v(q,3)%3, v(q,2), v(q,5))[a]
    return total

for r,C,num in [(2,396,Fraction(531,572)), (4,900,Fraction(14279,15600))]:
    mean = 0
    table = []
    for k,f in enumerate([9,3,1]):
        for i,g in enumerate([2,1,1]):
            for j,h in enumerate([4,1]):
                mean += Fraction(f*g*h,260) * sum(weights(r,k,i,j))
        t = 3**(k+3)*11*17*29*53
        table.append([max(load(r,t*2**i*5**j) for j in range(4))
                      for i in range(7)])
    check(max(map(max,table)) == C and 1-mean/C == num)
    print(r, table, num)
```

## 6. Independent replay of the finite tables

From the repository root run

```bash
python3 -B -O problem1206/replay_differences.py
```

[The second replay](replay_differences.py) reads the archived certificates,
endpoint witnesses and CSV relative to its own directory. It imports no
solver or other checker. A repeated positive difference of two cubes
rearranges to a repeated unordered sum, and conversely. This tests lower
witnesses even if two differences share a middle term.

For an alleged optimum $a/b$, a strict improvement allows at most
$\lfloor((b-a)m-1)/b\rfloor$ omissions through $m$. The replay uses these
capacities directly, checking the recorded next fraction as metadata.
It checks each sorted collision by pairing extremes and minimizes each
weighted sum of prefix constraints minus edge constraints over the binary
assignments left by the branch. It also checks coverage of the plateaus
and both numerical curves. It independently verifies the existing
certificates without repeating the optimization. The [run log](runs/differences.log)
includes nine negative controls
that remain active under Python optimization.
