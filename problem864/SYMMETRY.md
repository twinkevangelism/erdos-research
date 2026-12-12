# Two restrictions on highly symmetric candidates

Both arguments are written deductions. Neither rules out all large
symmetric sets.

## An obstruction to modular constructions

Suppose an admissible sequence satisfies $k\sim\sqrt{2N}$.
By (2) in [the weighted proof](DIFFERENCES.md), $r\sim k$.
Take $M=\lceil N/2\rceil$ and
$B=\{a-s/2:a\in R,\ a>s/2\}$. Then $B\subset(0,M]$ consists entirely
of integers or entirely of strict half-integers and $m=|B|\sim\sqrt M$.
The positive side is Sidon since its pair sums cannot equal the exceptional
sum after translation. There is no equality $X+Y+Z=W$ in $B$, including
repetitions, since it would identify the two distinct centered pairs
$\{X,Y\}$ and $\{W,-Z\}$ at a positive sum.

**Claim.** For any such $B$ with these properties, at least
$(1/13662-o(1))M$ nonzero difference residues modulo $M$ have **two**
ordered representations. Thus a construction based on a cyclic Sidon
arm, even allowing $o(M)$ doubled difference residues, cannot reach this
ceiling. This does not exclude it at the smaller conjectured constant.

**Proof.** Write $D(j),S(j)$ for ordered difference and sum counts mod
$M$ on $B$. Both take integer arguments even for a half-integer arm.
$D(0)=m$, and $D(j)\le2$ otherwise, since each nonzero residue has at
most two lifts in $(-M,M)$ and ordinary positive differences are unique.
Likewise $S(j)\le4$. Write $a$ for the number of doubled nonzero
difference residues and $b$ for the missing nonzero residues. Then
$b=M-1-m(m-1)+a=a+o(M)$.
Rearranging the four terms in a congruence of two sums gives

$$
 \sum_j S(j)^2=\sum_jD(j)^2=2m^2-m+2a.
$$

If $J(j)$ counts the diagonal pairs in $S(j)$ then
$S(j)^2-2S(j)+J(j)\ge4(S(j)-2)_+$ by considering $0,\ldots,4$,
using $J(j)\ge1$ for odd $S(j)$. Summation gives
$\sum_j(S(j)-2)_+\le a/2$.

The empirical distribution of $X/M$ for $X\in B$ tends to uniform.
For a short proof, subtract the common fractional part and take shifted
counts of length $h=\lceil M^{3/4}\rceil$. Their mass is $mh$ and squared
norm is at most $mh+h(h-1)$ by ordinary Sidonicity. On $M+h$ sites this
upper bound is asymptotic to the minimum $(mh)^2/(M+h)$, hence the
normalized counts tend in total variation to the discrete uniform law
by Cauchy. Shifts of $o(M)$ do not change the weak limit on rescaling.

Sum over $X+Y+Z\equiv W\bmod M$ in $B$, writing lowercase letters
for coordinates divided by $M$. Write $\mathcal T$ for this sum divided
by $m^2$, without normalizing by the number of solutions.
Since $x+y+z-w$ is an integer greater than $-1$ and cannot be zero,
$1+w\le x+y+z$. For any bounded test $\phi$,

$$
 \left|\mathcal T\phi(x,y)-m^{-2}\sum_{X,Y\in B}\phi(x,y)\right|
 \le 4\|\phi\|_\infty(a+b+m)/m^2.
$$

Each $(X,Y)$ has $D(X+Y)$ completions, and at most four ordered pairs
give each residue. For a nonnegative test and an upper bound the missing
residues can be omitted from this error.

For fixed $0<t<1/6$ put $H=\mathcal T(t-w)_+$.
Given $W,Z$ there are $S(W-Z)$ completions. Their excess over two
sums to at most $a+2m$, since $D(j)\le2$ off zero. Hence

$$
 H\le\frac2m\sum_{W\in B}(t-w)_++\frac{t(a+2m)}{m^2}
 =t^2+t a/m^2+o(1).
$$

On the other hand, using the symmetry in $y,z$,

$$
 \mathcal T[1_{x<t}(t-w)_+]\ge
 \mathcal T[1_{x<t}(1+t-x-2y)]
 \ge t^2/2-4(1+t)(a+b+m)/m^2+o(1).
$$

The uniform two-coordinate integral in the last line is
$\int_0^t(t-x)\,dx$. The same argument applies to the other two inputs.
For pairwise overlaps use
$\mathcal T[1_{x<t,y<t}]\le t^2+4(a+m)/m^2+o(1)$.
Subtract these three overlaps, each charged at most $t$, from the sum of
the three lower estimates. Combining with the upper estimate yields

$$
 t^2/2-3t^3\le(24+37t)a/m^2+o(1).
$$

Substitution of $t=1/9$ gives the claim.

## Near equality at the secondary scale forces a single dominant class

Use the original weights on $A$ and write $B$ now for its **diameter**.
Let $c=2\sqrt2/3$. As $k\to\infty$ we have

$$
 B\le W^2-2cW\sqrt Q+o(W\sqrt Q)
 \quad\Longrightarrow\quad \min(r,d)=o(\sqrt k).
$$

If the error on the left is $O(Q)$, then $\min(r,d)=O(1)$.
There is no assertion that examples realize these hypotheses.

**Proof.** Here $W,Q\asymp k$ and $B\sim W^2$ by the rectangular
bound. Use the finite triangle and table of [the diameter proof](SECONDARY.md)
with $H=m+1/2$ nearest $\sqrt{2B(Q-1)}$. Thus $m\asymp k^{3/2}$.
The product expansion in section 2 there uses only these orders of
magnitude. It gives

$$
 1+(Q-1)\|f\|_2^2-W^2/\|Z\|_2^2
 =o(k^{-1/2})
$$

or $O(k^{-1})$ in the second case. This bounds both the projection
error and the slack of (S3), in either orientation of the marks.
At every $1\le j\le m/2$ the kernel autocorrelation is at least a
constant times $1/m$ by using the first quarter of its support.
Every mixed pair contributes a different distance, with unused
weight $1-1/\sqrt2$. Hence the number of mixed pairs at distance
at most $m/2$ is $o(k)$ or $O(\sqrt k)$ respectively.

Partition the integer interval into consecutive blocks of lengths between
$m/6$ and $m/4$, possible for all large $k$ by using nearly equal lengths
around $m/5$. Each contains $\gg\sqrt k$ marks, uniformly.
To see this orient the interval so the block lies in the first three
quarters. In it $Z=1+o(1)$ uniformly by exponential decay.
Since $\lambda=W/\|Z\|_2^2\asymp1/k$ and the residual is
$o(m\lambda^2)$, one can pick sites $x,y$ in the first and last
quarters of the block with $S_x,S_y=(1+o(1))\lambda$.
A triangle that receives no new mark decreases by at least the fraction
$1/m$ of its current value. Thus

$$
 S_y\le(1-1/m)^{y-x} S_x+\frac2{m+1}\sum_{x<a\le y}w_a.
$$

Since $y-x\gg m$, the block mass is $\gg m\lambda\gg\sqrt k$.
Neighboring blocks with different majority classes would give
$\gg k$ mixed pairs at distance at most $m/2$. So all blocks have the
same majority, choosing either class at a tie. Every minority point
then has $\gg\sqrt k$ opposite-class partners in its own block.
Dividing the mixed-pair bound by this quantity proves both assertions.
