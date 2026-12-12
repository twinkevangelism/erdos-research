# Erdős #1206(ii) · Simultaneous prefix bounds

There are two distinct conclusions here.

* Part (ii) is equivalent to a positive lower bound on $D(1,N)$ independent
  of $N$. The optimum for any fixed start has an infinite witness.
* The argument below gives a single infinite set of roots with Sidon cubes
  and at least $m^{8/9-o(1)}$ roots through every sufficiently large $m$.
  The [refinement](SHARPENING.md) gives $m^{8/9}/(\log m)^C$ for some
  absolute $C>0$. Both arguments use two published bounds on conics and
  leave the positive lower density question open.

These are mathematical arguments. The analytic estimates and probabilistic
construction are independent of the finite computations and are not Lean proofs.

## 1. Definitions and density conventions

Write $[m]=\{1,\ldots,m\}$ and $A(m)=|A\cap[m]|$. Call a set of positive
integers *admissible* when the values $x^3+y^3$ for $x,y\in A$, $x\le y$,
are distinct. Repeated summands are allowed. The cube map is injective on
the natural numbers, so this is precisely the Sidon property of its image.

The [question](https://www.erdosproblems.com/latex/1206) is interpreted here
as in the [pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/1206.lean),
declaration `Erdos1206.erdos_1206.parts.ii`. See the definitions of
[`IsSidon`](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjecturesForMathlib/Combinatorics/Basic.lean)
and [`Set.lowerDensity`](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjecturesForMathlib/Data/Set/Density.lean).
For a Lean set $S\subseteq\mathbb N$, let $A=S\setminus\{0\}$. At $b=m+1$,
the partial density counts elements below $b$, giving

$$
\frac{|S\cap[0,m]|}{m+1}
=\frac{A(m)+\mathbf 1_{0\in S}}{m+1}.
$$

Its difference from $A(m)/m$ has absolute value at most $1/(m+1)$ for
$m\ge1$. Hence the two lower densities agree. Deleting zero preserves
admissibility. Any positive lower density already implies infinitude.

## 2. Compactness, sharp thresholds and the start at 1

For $1\le M\le N$ put

$$
D(M,N)=\max_{\substack{B\subseteq[N]\\ B\ \mathrm{admissible}}}
     \ \min_{M\le m\le N}\frac{B(m)}m,\qquad
L_M=\inf_{N\ge M}D(M,N).
$$

Restriction to a shorter prefix preserves admissibility and every ratio
tested there. Thus $D(M,N)$ decreases weakly in $N$, with limit $L_M$.

**Fixed threshold.** For any real $d$, every $N\ge M$ has $D(M,N)\ge d$
if and only if a single admissible $A$ satisfies $A(m)\ge dm$ for all
$m\ge M$. The reverse direction follows by restriction. For the forward
direction form the tree of binary strings of length $n\ge0$ whose 1s mark
admissible subsets of $[n]$ meeting all tests $M\le m\le n$. Every initial
segment of such a string is again a node. The empty string has arbitrarily
long extensions. At each step choose a child with arbitrarily long
extensions, which exists because there are only two possible children.
The resulting branch gives all the inequalities. Any collision would
already occur in a finite prefix of this branch, a contradiction.

Taking $d=L_M$ gives the maximum in the first identity below. The second
follows by commuting two suprema and using the definition of a liminf.

$$
L_M=\max_{A\ \mathrm{admissible}}\inf_{m\ge M}\frac{A(m)}m,\qquad
\sup_A\liminf_{m\to\infty}\frac{A(m)}m
=\sup_{M\ge1} L_M=\lim_{M\to\infty}L_M .
$$

Here and below the supremum over $A$ ranges over admissible sets. The last
equality uses monotonicity in $M$. The second identity does not assert
attainment of the supremum over lower densities.

Consequently part (ii) holds exactly when

$$
\exists M\ge1\ \exists d\in\mathbb Q_{>0}\ \forall N\ge M,\quad D(M,N)\ge d.
$$

Indeed, any rational strictly between zero and a positive liminf is an
eventual lower bound. Conversely the branch just constructed has lower
density at least $d$.

**Pinning the start.** For admissible $A$ use $B=\{1\}\cup\{2a:a\in A\}$.
Modulo 8 each sum of two cubes from $B$ reveals how many copies of 1 the
pair contains. With no copies, divide by 8 and use admissibility of $A$.
With one copy, cancellation identifies the other root. The remaining
case is the pair $(1,1)$. Thus $B$ is admissible. If $A(m)\ge dm$ from
$M$ onward, $0\le d\le1$, then

$$
\frac{B(n)}n=\frac{1+A(\lfloor n/2\rfloor)}n
\ \ge\ \min\left\{\frac1{2M-1},\frac d2\right\}\qquad(n\ge1).
$$

Use the single root 1 for $n<2M$ and $1+d\lfloor n/2\rfloor\ge dn/2$
afterwards. This also applies to a finite witness through $N$, producing
the bound through $2N+1$. In particular

$$
L_1\ge\min\left\{\frac1{2M-1},\frac{L_M}2\right\},\qquad
\text{part (ii)}\iff L_1>0
\iff \exists k\in\mathbb N_{>0}\ \forall N\ge1,\ D(1,N)\ge1/k .
$$

The exact negative criterion is $\forall k\ge1\ \exists N\ge1,\ D(1,N)<1/k$.
A single small value only excludes the corresponding thresholds.

## 3. A simultaneous lower bound of exponent 8/9

**Claim.** There is an admissible $A$ such that for every $\epsilon>0$,
$A(m)\ge m^{8/9-\epsilon}$ for every sufficiently large $m$.
The same $A$ works for all $\epsilon$. In particular, applying the
preceding dilation to include 1 gives
$D(1,N)\ge N^{-1/9-o(1)}$. Indeed for fixed $\epsilon$ the eventual ratios
are at least $m^{-1/9-\epsilon}$ after absorbing constants into $\epsilon$,
and finitely many earlier ratios have a positive minimum.

Here is the strategy. A nontrivial equality of two positive cube sums
must, after ordering, have the form

$$
x^3+w^3=y^3+z^3,\qquad x>y\ge z>w.
\tag{1}
$$

The two unequal pairs cannot share a root by cancellation. The largest
root must pair with the smallest, with equality of the two middle roots
allowed. We have $y\ge 2^{-1/3}x$ and $z^3>x^3-y^3\ge x^2$. We first
bound collisions by the size of the third root. Next we retain many
roots on each scale while ruling out collisions with a very small fourth
root. Only then do we sample with size-dependent probabilities. Whenever a
collision survives we delete its largest root, so a later scale can never
spoil a prefix already counted.

### 3.1 Counting unequal scales by three conics

Let $E(X,Z)$ count (1) with $x\le X$ and $z\le Z$, where $1\le Z\le X$.
We prove the bound

$$
E(X,Z)\ll_\eta X^\eta\bigl(Z^{4/3}+X^{5/4}\bigr)
\qquad(\eta>0).
\tag{2}
$$

We use Theorems 2 and 3 of D. R. Heath-Brown,
[*The density of rational points on cubic surfaces*](https://matwbn.icm.edu.pl/ksiazki/aa/aa79/aa7913.pdf),
Acta Arith. 79 (1997), 17–30, pp. 20–21.
The proof specializes the conic method there, tracking $Z$ as well as $X$.
In these applications $X^\eta$ can absorb fixed powers of $\log(2X)$
and divisor functions at positive integers of size $X^{O(1)}$, by using
a smaller positive exponent in intermediate estimates.

First take primitive solutions, meaning $\gcd(x,y,z,w)=1$. Set
$d=y+z-x-w$. We have $x-y<z-w$ since the same increase of the cubic
function takes a smaller step at a larger argument. Thus $0<d\le Z$.
Consider the three pairs of positive numbers

$$
(h_i,k_i)=(x-y,z-w),\quad (x-z,y-w),\quad (x+w,y+z).
$$

In each case $k_i=h_i+d$. On reducing (1) modulo $d$ and substituting
$w\equiv y+z-x$, we get $d\mid 3h_1h_2h_3$ by the identity
$x^3+(y+z-x)^3-y^3-z^3=3(y+z)(x-y)(x-z)$.
Set $g_i=\gcd(h_i,d)$, $a_i=h_i/g_i$, $r_i=d/g_i$.
Prime by prime $d\mid 3g_1g_2g_3$. Also
$h_1\le Z^3/x^2$, $h_2\le x$, $h_3\le 2x$. Hence

$$
\prod_{i=1}^3 a_i r_i
=\frac{h_1h_2h_3d^3}{(g_1g_2g_3)^2}
\le 9h_1h_2h_3d\le18 Z^4.
$$

Some pairing therefore has $ar\ll Z^{4/3}$, where we drop the index
and write $b=a+r$. In that pairing take respectively

$$
(u,v;s,t)=(x,-y;z,-w),\quad (x,-z;y,-w),\quad (x,w;y,z).
$$

Then $u+v=ga$, $s+t=gb$, $u^3+v^3=s^3+t^3$. Write $U=u-v$ and $V=s-t$.
Expanding the two sums yields

$$
(a^3-b^3)g^2+3aU^2-3bV^2=0.
\tag{3}
$$

For fixed pairing, $a,b,g,U,V$ determine the four roots. A common divisor
of $g,U,V$ divides twice each root, so is at most 2. We may count
primitive triples with the same bounds and multiply by two.
The diagonal ternary form is nonsingular and so is its restriction at
$g=0$. Its absolute determinant is
$\Delta=9ab(b^3-a^3)\gg arb^3$.
The gcd $\Delta_0$ of its two-rowed minors divides 9. Indeed
$\gcd(a,b)=1$ makes $ab$ coprime to $b^3-a^3$, and the nonzero minors
up to sign are $9ab,3a(b^3-a^3),3b(b^3-a^3)$.

For clarity, Heath-Brown's Theorem 2 bounds primitive zeros of a
nonsingular ternary form in a box of radii $R_i$ by a constant times
$(1+(R_1R_2R_3\Delta_0^2/\Delta)^{1/2})d_3(\Delta)$,
where $d_3$ counts ordered factorizations into three positive factors.
Here the radii can be taken as $2X/b,2X,2X$. Theorem 3 bounds the number
at a fixed first coordinate by $O_\eta(X^\eta)$ since the coefficients
and radii are polynomially bounded in $X$ and the binary restriction is
nonsingular. Summing that bound over $1\le g\le 2X/b$ gives the second
of these two estimates for each fixed $a,r$.

$$
\ll_\eta X^\eta\left(1+\frac{X^{3/2}}{b^2\sqrt{ar}}\right),
\qquad
\ll_\eta X^\eta\frac Xb.
$$

Group $a,r$ into dyadic ranges $[P,2P),[Q,2Q)$, with $T=\max(P,Q)$.
Here $b\asymp T$ and $PQ\ll Z^{4/3}$. Summing first over the $O(PQ)$
choices in the box gives, apart from the factor $O_\eta(X^\eta)$,

$$
PQ+\min\left\{\frac{X^{3/2}\sqrt{PQ}}{T^2},\frac{XPQ}T\right\}
\ \le\ PQ+\min\left\{\frac{X^{3/2}}T,XT\right\}
\ \le\ PQ+X^{5/4}.
$$

This proves (2) for primitive solutions after summing the three pairings
and the dyadic ranges. For common divisor $l$ divide every root by $l$,
and sum the primitive bound at $(X/l,Z/l)$ for $l\le Z$. Both powers
$4/3$ and $5/4$ exceed one, so (2) follows.

### 3.2 Keeping many roots while excluding very small fourth roots

There is a set $S$ containing at least $N^{1-o(1)}$ integers in every
dyadic interval $[N,2N)$ such that every collision (1) inside $S$ has
$w\ge z^{1-o(1)}$ as $z\to\infty$.

To prove this, put $B_j=2^{j^3}$ for integers $j\ge1$. Choose independent
real numbers $\theta_i$ uniformly from $[0,1/(10B_i^3)]$ for $i\ge2$.
Retain $n$ in $S$ if it passes every test

$$
\{\theta_i n^3\}\in (2/5,3/5)
\qquad\text{for all }i\text{ with } B_{i+1}\le n<B_{2i},
\tag{4}
$$

where braces take fractional parts. If $B_j\le z<B_{j+1}$ and $j$ is
large, then $x\le z^{3/2}< B_{2(j-1)}$. Thus $x,y,z$ all pass test
$i=j-1$. The sum of the fractional parts for $y,z$ minus that for $x$
is in $(1/5,4/5)$. By (1) it equals the fractional part for $w$.
If $w\le B_{j-1}$ the latter is at most $1/10$, a contradiction.
Hence $w>B_{j-1}\ge z^{((j-1)/(j+1))^3}$.

We now verify that the tests leave enough roots simultaneously on every
large dyadic interval. For large $m$ put $N=2^m$, $j=\lfloor m^{1/3}\rfloor$, so
$[N,2N)\subseteq[B_j,B_{j+1})$. The same set $I$ of tests applies to every
integer of that interval, because every test boundary is a power of two.
We have $|I|\le j$ and $i\le j-1$ for $i\in I$.

Let $R=j^2$, $f(t)=\sin^{2R}(\pi t)$, and
$F_n=\prod_{i\in I}f(\theta_i n^3)$. By the binomial theorem the sum of
the absolute Fourier coefficients of $f$ is 1 and its constant coefficient
is $c_R=4^{-R}\binom{2R}{R}\ge(2R+1)^{-1}$. In the product the analogous
quantities are 1 and $c=c_R^{|I|}\ge (2j^2+1)^{-j}$. Since $0\le f\le1$,
failure of any test implies $F_n\le \rho^R$ for
$\rho=\sin^2(2\pi/5)<1$.

Write $e(t)=\exp(2\pi\mathrm i t)$. For any nonzero vector of integer
frequencies $(h_i)_{i\in I}$ and $\xi=\sum_i h_i\theta_i$, independence
and integration in one coordinate with $h_i\ne0$ give

$$
\begin{aligned}
\mathbb E\left|\frac1N\sum_{N\le n<2N}e(\xi n^3)\right|^2
&\ll \frac1N+
\frac{B_{j-1}^3}{N^2}
\sum_{\substack{N\le n,n'<2N\\n\ne n'}}\frac1{|n^3-n'^3|}\\
&\ll \frac1N+\frac{B_{j-1}^3\log(2N)}{N^3}.
\end{aligned}
$$

Indeed the normalized integral at a nonzero frequency $k$ over an interval
of length $L$ is at most $1/(\pi L|k|)$ in absolute value, and
$|n^3-n'^3|\ge N^2|n-n'|$. By the triangle inequality in $L^2$ and the
coefficient sum 1, the same bound holds for
$\mathbb E|N^{-1}\sum_{N\le n<2N} F_n-c|^2$.
This bound is at most $2^{-\Omega(j^2)}$ since
$B_{j-1}/N\le 2^{(j-1)^3-j^3}$. The probability that the average is
less than $c/2$ is at most four times this bound divided by $c^2$.
It is summable over $m$, since $c^{-2}\le (2j^2+1)^{2j}$ and only
$O(j^2)$ exponents $m$ give the same $j$.

By the first Borel–Cantelli lemma, almost surely all sufficiently large
dyadic intervals have average at least $c/2$. Fix such a realization.
Since $\rho^{j^2}=o(c)$, the fraction of roots passing every test on that
interval is at least $c/2-\rho^{j^2}\ge c/4=N^{-o(1)}$, as claimed.

### 3.3 Sampling and deleting maxima

For $N=2^m$ write $J_m=[N,2N)\cap\mathbb N$. First assign base probabilities
$p_n=n^{-1/9}$ on $S$ and zero elsewhere. Their sum $\mu_m$ on $J_m$ is
$N^{8/9-o(1)}$ by Section 3.2. Let $C_m$ be the sum over collisions (1)
with $x\in J_m$ of the products of the base probabilities of their
**distinct** roots. We claim

$$
C_m\le N^{8/9+o(1)} .
\tag{5}
$$

For four distinct roots group $z$ into dyadic intervals $[Z,2Z)$.
Here $N^{2/3}/2\le Z\le N$, and $x,y\asymp N$. For collisions in $S$,
Section 3.2 gives $w\ge Z^{1-o(1)}$ uniformly in this range. Using (2)
at $(2N,2Z)$, the contribution of the interval is at most

$$
\begin{aligned}
N^{o(1)}(Z^{4/3}+N^{5/4})N^{-2/9}Z^{-2/9}
&\ll N^{o(1)}\bigl(N^{8/9}+N^{5/4-2/9-4/27}\bigr)\\
&=N^{8/9+o(1)} ,
\end{aligned}
$$

since $5/4-2/9-4/27=95/108<8/9$. The $O(\log N)$ intervals cost
$N^{o(1)}$. For $y=z$ there are at most $N^{1+o(1)}$ possibilities.
Indeed $x+w$ divides $2y^3$, and specifying its value fixes $xw$ via
$x^3+w^3=(x+w)^3-3xw(x+w)$, hence determines the ordered roots $x>w$.
The two distinct large roots $x,y$ give a probability factor
$O(N^{-2/9})$, sufficient for (5).

To get **one set** for all exponents below $8/9$, use a scale-dependent
extra thinning. Define $T_m=C_m/\mu_m$ if $\mu_m>0$ and $T_m=0$ otherwise.
For $m\ge0$ let

$$
\lambda_m=\frac1{(m+1)^2\max(1,T_m,T_{m+1})}.
$$

Since $T_m\le N^{o(1)}$, we have $\lambda_m=N^{-o(1)}$.
Independently sample each integer $n\in J_m$ with probability
$\lambda_m p_n$. The expected number chosen in $J_m$ is
$\nu_m=\lambda_m\mu_m=N^{8/9-o(1)}$. Its variance is at most $\nu_m$,
so the probability of choosing fewer than $\nu_m/2$ is at most $4/\nu_m$.

For $m\ge1$ a collision with $x\in J_m$ has its distinct second root $y$
in $J_{m-1}$ or $J_m$, since $y\ge2^{-1/3}x$. Thus the expected number
of sampled collisions with largest root in $J_m$ is at most

$$
\lambda_m\max(\lambda_{m-1},\lambda_m) C_m
\le \frac{\lambda_m\mu_m}{m^2}=\frac{\nu_m}{m^2}.
$$

By Markov's inequality, for large $m$ the probability of more than
$\nu_m/4$ such collisions is at most $4/m^2$. Both failure probabilities
are summable. Almost surely all sufficiently large dyadic intervals
simultaneously have at least $\nu_m/2$ chosen roots and at most
$\nu_m/4$ collisions with maximum in that interval.

Delete the maximum of every sampled collision. This destroys all
collisions and removes at most $\nu_m/4$ roots in each sufficiently large
$J_m$. The resulting set $A$ has at least $N^{8/9-o(1)}$ roots on every
such interval. For any large cutoff $t$, use the last full dyadic interval
below $t$, whose length is at least $t/4$. This proves the claimed
simultaneous prefix bound. The probabilities tend to zero, and this
argument supplies no fixed positive lower bound for $A(t)/t$.

## 4. What endpoint bounds alone give by gluing

Let $g(N)=ND(N,N)$ be the maximum size at a single endpoint, and
$L=\limsup_N g(N)/N$. There exists an admissible set of upper density
at least $L/3$. Conversely, every admissible set has upper density at most
$L$ by restriction. In particular, positive upper density is equivalent
to positivity of this limsup. Part (i) asks for a positive **liminf** of
the separate endpoint optima.

Here is the gluing argument. Let the old admissible set be contained in
$[H]$, $H\ge1$. From an admissible subset of $[N]$ of size $g(N)$,
discard roots $x\le R$ where $R\ge2H^{3/2}$. Choose $\theta$ uniformly
in $[0,\delta/H^3]$, with $0<\delta<1/6$, and keep roots with

$$
\{\theta x^3\}\in (1/3+\delta,2/3-\delta).
$$

For each remaining candidate the probability of retention is at least
$1/3-2\delta-H^3/(\delta R^3)$, by integrating over whole periods.
Some choice of $\theta$ retains at least the expected number.

Old pair sums are strictly smaller than any sum involving a new root.
Two mixed sums cannot coincide nontrivially since distinct new cubes
differ by more than $H^3$. For two new roots $x,y$ and another new root
$z$, the fractional part of $\theta(x^3+y^3-z^3)$ lies in
$(3\delta,1-3\delta)$, whereas the old cubes have fractional parts after
scaling in $[0,\delta]$. Thus a new pair sum cannot equal a mixed sum.
This verifies that the union is admissible, including repeated summands.

If $L>0$, start with the root 1, let $\delta$ decrease to zero by stages,
and choose $R$ at each stage so that $H^3/(\delta R^3)\le\delta$.
Choose a still larger $N$ with $R/N\le\delta$ and $g(N)/N\ge L-\delta$.
Adjoin a block as above and update $H$ to $N$. The increasing union
is admissible because every collision is finite. Along these endpoints
the proportions have limsup at least $L/3$. If $L=0$, Section 3 already
gives an infinite admissible set.

This construction leaves gaps. Immediately before a new block the
proportion of old roots is at most $H/\lfloor R\rfloor$, tending to zero.
Thus the gluing argument alone supplies no positive lower density.
