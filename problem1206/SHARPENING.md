# A polylogarithmic loss in the simultaneous bound

**Claim.** There is an absolute constant $C>0$ and a single set $A$ of
positive integers with Sidon cubes such that, for every sufficiently
large integer $m$,

$$
|A\cap[1,m]|\ge \frac{m^{8/9}}{(\log m)^C}.
$$

Consequently $D(1,N)\gg N^{-1/9}(\log N)^{-C}$ for $N\ge2$ by the
dilation with 1 in [Section 2](THEORY.md). The bound still allows zero
lower density. No effort is made to minimize $C$.

This is a mathematical refinement of [Sections 3.1–3.3](THEORY.md).
It uses the conic setup and the cited Theorems 2 and 3 of
[Heath-Brown (1997)](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf).
The two changes are an average over the determinant divisor factor, and
tests on intervals whose lengths are measured in logarithms of the roots.
All occurrences of $(\log(2X))^{O(1)}$ below denote upper bounds by a
fixed nonnegative power times an absolute constant. Write $\tau(n)$ for
the number of positive divisors and $d_k(n)$ for the number of ordered
factorizations into $k$ positive factors.

## 1. Averaging the conic bound

Recall that $E(X,Z)$ counts

$$
x^3+w^3=y^3+z^3,\qquad x>y\ge z>w\ge1,\qquad
x\le X,\quad z\le Z,\quad 1\le Z\le X .
$$

We prove

$$
E(X,Z)\ll Z^{4/3}(\log(2X))^{O(1)}+X^{5/4+1/1000}.
\tag{A}
$$

The exponent $1/1000$ is fixed to keep a small power saving later.

### An elementary divisor average

For any fixed positive integer $q$ we have

$$
\tau(n)^q\le d_{2^q}(n),\qquad
\sum_{n\le H}\frac{d_k(n)}n\le(1+\log H)^k,\qquad
\sum_{n\le H}d_k(n)\le H(1+\log H)^{k-1}\quad(H\ge1).
$$

For the first inequality, at each prime power $p^e$, a list of $q$
exponents in $[0,e]$ determines $e$ binary vectors of length $q$.
In vector number $i$, coordinate $j$ indicates whether the $j$th
exponent is at least $i$. The multiplicities of the $2^q$ vectors sum to
$e$ and recover the list. This gives the inequality on prime powers and
hence by multiplication. The two sums follow by summing over the factors,
bounding the last one by the available quotient in the final estimate.

For positive integers $a,r$ with $\gcd(a,r)=1$ put
$\Delta=9ar(a+r)(3a^2+3ar+r^2)$. We need the bound

$$
\sum_{\substack{P\le a<2P,\ Q\le r<2Q\\(a,r)=1}}d_3(\Delta)
\ll PQ(\log(2T))^{O(1)},\qquad T=\max(P,Q),
\tag{B}
$$

where $P,Q$ are positive integer powers of two, including 1.
Since $d_3(n)\le\tau(n)^2$ and $\tau$ is submultiplicative,
Hölder's inequality reduces this to bounding the sum of $\tau(f)^8$
on the same box for each of $f=a,r,a+r,3a^2+3ar+r^2$.
For $a,r$ the estimates above suffice. For $a+r$ fix the variable with
shorter range and sum over integers through $4T$.

For the quadratic factor fix the shorter-range variable $v$ and write
$u$ for the variable in $[T,2T)$. Put $n=3a^2+3ar+r^2$. We can assume
$T\ge28$ since smaller boxes are bounded. Then $n\le28T^2\le T^3$.
We have

$$
\tau(n)^8\le 2^{48}\sum_{\substack{l\mid n\\l\le T}}\tau(l)^{48}.
\tag{C}
$$

Indeed remove all prime factors exceeding $\sqrt T$, counting repetitions.
There are at most six. Form groups of the remaining primes by multiplying
until the product first exceeds $\sqrt T$, then starting a fresh group.
Each group has product at most $T$. At most five groups can exceed
$\sqrt T$ and there may be one final group. By submultiplicativity,
$\tau(n)$ is at most $2^6$ times the sixth power of the largest divisor
count among these group products, also allowing 1. This proves (C).

For $(a,r)=1$ we have $9\nmid n$. Indeed $3\mid n$ forces $3\mid r$,
in which case $n\equiv3a^2\equiv3\pmod9$. For $l\mid n$ put
$l_0=l/\gcd(3,l)$. Then $3\nmid l_0$ and $\gcd(l_0,v)=1$, because
any prime other than 3 dividing either $a$ or $r$ cannot divide $n$.
The residue $t=u/v\bmod l_0$ satisfies $3t^2+3t+1\equiv0$ if $u=a$,
or $t^2+3t+3\equiv0$ if $u=r$, modulo $l_0$. Both discriminants are
$-3$. At each prime dividing $l_0$ the roots are simple and lift
uniquely to each prime power, giving at most two choices. The Chinese
remainder theorem therefore gives at most $\tau(l_0)$ residue classes,
including the trivial case $l_0=1$. Thus for $l\le T$ at most
$2T\tau(l_0)/l_0\le 6T\tau(l)/l$ eligible integers $u$ occur. Summing (C) gives

$$
\sum_{\substack{T\le u<2T\\(u,v)=1}}\tau(n)^8
\ll T\sum_{l\le T}\frac{\tau(l)^{49}}l
\ll T(\log(2T))^{O(1)}.
$$

This proves (B) with an absolute, possibly large, logarithmic exponent.

### Back to the conics

Use the primitive reduction of Section 3.1 of [the main proof](THEORY.md).
In each of the three pairings, $b=a+r$ and $ar\ll Z^{4/3}$ for the
chosen pairing. The determinant of its ternary form is exactly $\Delta$
in absolute value. Theorem 2 gives the estimate

$$
\ll d_3(\Delta)
\left(1+\frac{X^{3/2}}{b^2\sqrt{ar}}\right)
$$

for the number of triples for fixed $a,r$. Summing over the box in (B)
gives

$$
\ll(\log(2X))^{O(1)}
\left(PQ+\frac{X^{3/2}\sqrt{PQ}}{T^2}\right).
$$

Alternatively Theorem 3, summed over the first coordinate and the box,
gives $O_\eta(X^{1+\eta}PQ/T)$ for any fixed $\eta>0$. Keep the $PQ$
term from the first bound and take the smaller of the remaining term
and the alternative bound. Using $PQ\le T^2$, that smaller term is

$$
\ll_\eta(\log(2X))^{O(1)}
\min(X^{3/2}/T,\ X^{1+\eta}T)
\le (\log(2X))^{O(1)}X^{5/4+\eta/2}
$$

up to an $\eta$-dependent constant. Take $\eta=1/1000$. There are
$O((\log(2X))^2)$ boxes, each with $PQ\ll Z^{4/3}$. Absorb the logarithms
on the second term into the remaining $1/2000$ of exponent. Summation
over the common divisor of the four roots converges as in Section 3.1,
proving (A).

## 2. A logarithmic number of tests in the dyadic index

For every dyadic length $L=2^\ell$, $\ell\ge0$, and integer $k\ge0$
with

$$
L\ge 200\log_2\bigl((k+34)L+2\bigr),
\tag{D}
$$

choose an independent uniform $\theta_{L,k}\in[0,2^{-3kL}/10]$.
Retain the root $n$ in $S$ if it passes every applicable test

$$
\{\theta_{L,k}n^3\}\in (2/5,3/5)
\qquad\text{when}\qquad
(k+1)L\le\log_2 n<(k+34)L .
\tag{E}
$$

We need two properties of $S$.

**Separation.** For every collision in $S$ with $x$ sufficiently large,

$$
w\ge z(z/x)^{1/8}(\log_2 x+2)^{-1600}.
\tag{F}
$$

Write $s=\log_2 x$, $v=\log_2 z$, $u=\log_2 w$. Since $z^3\ge x^2$,
we have $v\ge2s/3$. Take the least dyadic $L$ at least

$$
\max\{400\log_2(s+2),\ (s-v)/32\}
$$

and set $k=\lfloor v/L\rfloor-1$. For large $s$ we have $L\le s/8$
and $k\ge0$. Also $(k+34)L\le v+33L\le 6s$, which implies (D)
because $(s+2)^2\ge 6s+2$ for large $s$.
Since $(k+1)L\le v<(k+2)L$ and $s-v\le32L$, the roots $x,y,z$ all
pass this test. If $u\le kL$, the fractional part for $w$ is at most
$1/10$, whereas those for $y,z$ minus that for $x$ sum to a number
in $(1/5,4/5)$. This contradicts the collision, so $u>kL$. Hence

$$
v-u<2L
\le 1600\log_2(s+2)+(s-v)/8,
$$

which gives (F).

**Size.** Almost surely there is a constant $c_0>0$ such that for every
large $m$, with $N=2^m$ and $J_m=[N,2N)\cap\mathbb N$,

$$
|S\cap J_m|\ge c_0 N m^{-136}.
\tag{G}
$$

Every boundary in (E) is a power of two, so $J_m$ has one common set
$I$ of tests. For each dyadic length $L\le m$ at most 34 indices $k$
can occur, hence $|I|\le34(1+\log_2 m)$. At every active index,
$m-kL\ge L\ge200\log_2(m+2)$.

On the unit circle use the triangular function $f$ supported on
$[2/5,3/5]$, with peak 1 at $1/2$ and linear on either side of the peak.
It vanishes at the endpoints. Its mean is $1/10$ and the sum of its
absolute Fourier coefficients is 1. Indeed $f$ is the translate by
$1/2$ of $10\,\mathbf1_B*\mathbf1_B$ with $B=[-1/20,1/20]$ modulo 1,
using normalized circular convolution. The coefficient sum follows by
Parseval, since $B$ is symmetric. The series converges absolutely and
represents $f$ everywhere by continuity.

For $n\in J_m$ put
$F_n=\prod_{(L,k)\in I} f(\theta_{L,k}n^3)$.
Then $0\le F_n\le \mathbf1_{n\in S}$, and the constant coefficient in
the product expansion is
$c=10^{-|I|}\ge 2^{-136}m^{-136}$.
The same second-moment calculation as in Section 3.2 of the main proof
gives

$$
\mathbb E\left|\frac1N\sum_{n\in J_m} F_n-c\right|^2
\ll 2^{-m}+m(m+2)^{-600}.
$$

In detail, for any nonzero vector of integer frequencies choose an
active coordinate with nonzero frequency. Integration in that coordinate
bounds the off-diagonal terms by
$O(2^{3kL}/|n^3-n'^3|)$ each. After averaging they contribute
$O(m\,2^{-3(m-kL)})$. The diagonal contributes $1/N$.
The triangle inequality in $L^2$ applies to the Fourier expansion since
the sum of the absolute coefficients is 1. If there are no active
coordinates the difference is identically zero.

The displayed bound times $4/c^2$ is summable in $m$. Borel–Cantelli
gives an average at least $c/2$ on all sufficiently large $J_m$, which
proves (G). Fix one realization satisfying (G).

## 3. Finishing the simultaneous bound

Use the notation of Section 3.3 of [the main proof](THEORY.md) with
this $S$. The base probabilities are $p_n=n^{-1/9}\mathbf1_{n\in S}$.
Their sum $\mu_m$ on $J_m$ is at least a constant times
$N^{8/9}m^{-136}$ by (G).

For a four-root collision with $x\in J_m$, $Z\le z<2Z$ and $Z$ dyadic,
(F) bounds the probability product by

$$
\ll (\log(2N))^{O(1)}N^{-2/9} Z^{-2/9}(N/Z)^{1/72}.
$$

Multiply by (A) at $(2N,2Z)$. Up to logarithmic factors the first term
is at most $N^{8/9}$ because it increases with $Z\le N$. The second
term is at most a constant times

$$
N^{5/4+1/1000-2/9-4/27+1/216}
=N^{191/216+1/1000}
\le N^{8/9},
$$

using $Z\ge N^{2/3}/2$. Summing over the dyadic ranges costs another
logarithm. The contribution with $y=z$ is at most $N^{7/9+o(1)}$ by the elementary
divisor argument in Section 3.3. Thus the sum $C_m$ of the probability
products over collisions with maximum in $J_m$ is
$O(N^{8/9}(\log(2N))^{O(1)})$.

It follows that $T_m=C_m/\mu_m$ grows at most polynomially in $m$.
Use precisely the independent sampling and maximum deletion of Section 3.3
with $\lambda_m=((m+1)^2\max(1,T_m,T_{m+1}))^{-1}$ and the same convention
for $\mu_m=0$. Now $\nu_m=\lambda_m\mu_m\gg N^{8/9}m^{-O(1)}$.
Both failure probabilities $4/\nu_m$ and $4/m^2$ are still summable.
We obtain one admissible set retaining at least $\nu_m/4$ roots in every
sufficiently large $J_m$. The last full dyadic interval before any large
cutoff has length comparable to that cutoff, giving the claim after
increasing the logarithmic exponent to absorb constants.
