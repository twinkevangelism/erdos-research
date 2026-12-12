# A diameter estimate from a discrete triangular window

**Written proof for review.** This section is independent of the sparse-relation
hypothesis. It concerns a lower-order term. The dominant upper constant in
problem 864 remains $\sqrt2$. The renewal idea and the coefficient
$c=2\sqrt2/3$ come from prior work, especially
[Cintioli, sections 3–4 and 7](https://arxiv.org/pdf/2612.00687).
Here we keep the squared error of the projection and bound it using
short differences and the two ends of the interval. We make no priority claim.

**Claim.** Fix an integer $\gamma\ge1$. Suppose $0=a_1<\cdots<a_n=B$
are integers and each positive difference has at most $\gamma$
representations. As $n\to\infty$,

$$
 \gamma B\ \ge\ n^2-2c n^{3/2}
       +\left(\frac{16}{9}-o(1)\right)n. \tag{S1}
$$

In particular for problem 864, apply the reflection lemma with $\gamma=2$,
translate to minimum zero, and use $B\le N-1$. Then

$$
 k\le\sqrt{2(N-1)}+c[2(N-1)]^{1/4}+o(1). \tag{S2}
$$

The inversion uses that the cubic correction in $\sqrt n$ in (S1) gives
a coefficient $2b-2c^2+16/9$ of $X$ on substitution
$n=X+c\sqrt X+b$, $X=\sqrt{\gamma B}$. This vanishes for $b=0$.
For rigor, any fixed larger $b$ violates (S1) for large $X$, by eventual
monotonicity of the polynomial in $\sqrt n$ with its linear term reduced
by a sufficiently small fixed multiple of $n$. Bounded $n$ causes no issue.

## 1. A finite projection, also valid with other weights

For this section only, $B$ denotes diameter. Take any nonnegative weights
$w_i$ with $\sum_{a_i-a_j=t}w_iw_j\le1$ for every nonzero $t$.
Put $W=\sum w_i$, $Q=\sum w_i^2$. Both the core weights in
[the finite inequality](DIFFERENCES.md) and $w_i=1/\sqrt\gamma$ in (S1)
satisfy this condition.

For an integer $m\ge1$ put $T=B+m$. On $0\le j<m$ define
$f_j=2(m-j)/(m(m+1))$ and put it zero elsewhere. Write
$S_x=\sum_i w_i f_{x-a_i}$, supported on $0\le x<T$.
Since $\sum f=1$ and all autocorrelations are nonnegative, the off-diagonal
difference bound yields

$$
 \|S\|_2^2\le 1+(Q-1)\|f\|_2^2,\qquad
 \|f\|_2^2=\frac{2(2m+1)}{3m(m+1)}. \tag{S3}
$$

Define $U_t=0$ for $t<0$ and for $t\ge0$ put
$U_t=1+m^{-1}\sum_{i=1}^m U_{t-i}$. Let $r_t=U_t-U_{t-1}$,
$z_t=(m+1)r_{t+1}-1$ for $t\ge0$, and $Z_x=z_{T-1-x}$ on the support.
For $s\ge0$, telescoping gives $\sum_{i=1}^m i r_{s+i}=m$. Hence for
$0\le a\le B$,

$$
 \sum_{j=0}^{m-1}f_j Z_{a+j}
 =\frac{2}{m(m+1)}\sum_{i=1}^m i\big((m+1)r_{B-a+i}-1\big)=1.
$$

Put $\lambda=W/\|Z\|_2^2$ and $\mathcal E=\sum_x(S_x-\lambda Z_x)^2$.
The resulting **exact** projection identity and upper estimate are

$$
 W^2=\|Z\|_2^2(\|S\|_2^2-\mathcal E)
 \le\|Z\|_2^2\left(1+(Q-1)\|f\|_2^2-\mathcal E\right). \tag{S4}
$$

### Norm and decay

For $t\ge0$, $m r_{t+1}=U_t-U_{t-m}$. Squaring and expanding gives
$m(m+1)r_{t+1}^2=m(U_{t+1}^2-U_t^2)-U_t^2+U_{t-m}^2$.
Sum this identity from $0$ to $T-1$, use $U_0=1$, and expand $z_t^2$.
Since the mean of $U_B,\ldots,U_{T-1}$ is $U_T-1$, the result is

$$
 \|Z\|_2^2=T-(m+1)\operatorname{Var}(U_B,\ldots,U_{T-1}), \tag{S5}
$$

where variance uses divisor $m$.

The identity $\sum_{i=1}^m iU_{s+i-1}=m(s+m)$ holds for $s\ge0$.
At zero use $U_t=(1+1/m)^t$ for $0\le t<m$ and the finite geometric
sum. Increasing $s$ adds $m$ by the telescoping formula.
The line $\ell_t=2(t+(m+2)/3)/(m+1)$ has the same weighted moment.
Consequently $R_t=U_t-\ell_t$ has zero weighted moment and for $t\ge m$,

$$
 R_t=\frac1m\sum_{i=1}^m(1-i/m)R_{t-m+i-1}.
$$

The coefficients sum to less than $1/2$. Induct through successive
blocks of length $m$, starting with $|R_t|\le3$ on the first block.
This gives $|R_t|\le3\cdot2^{-\lfloor t/m\rfloor}$ and
$|z_t-1|\le6(m+1)2^{-\lfloor t/m\rfloor}$.
On $m$ consecutive indices the variance of $\ell$ is
$(m-1)/(3(m+1))$. Its centered absolute value is at most one.
The cross term in the variance therefore yields

$$
 \|Z\|_2^2\le B+(2m+1)/3+6(m+1)2^{-\lfloor B/m\rfloor}. \tag{S6}
$$

Equations (S3)–(S6) are finite. The next estimates concern an asymptotic
sequence with fixed $\gamma$.

## 2. Reduction to nearly uniform spacing on average

Take $w_i=1/\sqrt\gamma$, so $W=n/\sqrt\gamma$, $Q=n/\gamma$.
It suffices to consider sequences with
$\gamma B\le n^2-2c n^{3/2}+2n$ since $2>16/9$.
The ordinary rectangular moment bound gives
$W^2\le(\sqrt B+\sqrt{Q-1})^2+1$ for $n\ge\gamma$ by the same integer
optimization as in (2) of [the finite proof](DIFFERENCES.md).
Hence $B\sim n^2/\gamma$. Choose $H=m+1/2$ nearest to
$H_0=\sqrt{2B(Q-1)}$. In particular $m\asymp n^{3/2}$.
By (S5) and the decay bound, $\|Z\|_2^2=B+2H/3+o(1)$.
Also $\|f\|_2^2=4H/[3(H^2-1/4)]$. Thus

$$
 \|Z\|_2^2(1+(Q-1)\|f\|_2^2)
 =(\sqrt B+c\sqrt{Q-1})^2+o(1).
$$

Indeed replacing $H/(H^2-1/4)$ by $1/H$ costs $O(BQ/H^3)$,
and rounding the minimum costs $2(H-H_0)^2/(3H)$.
Our imposed upper bound on $B$ now gives $\mathcal E=O(1/n)$ from (S4),
by expansion. We have $\lambda\sim n/(\sqrt\gamma B)$ and
$\lambda^2 B\to1$. Write $b=B/n$. The aim is to prove $\liminf n\mathcal E\ge 8/9$.


## 3. Short differences and increments of the residual

Extend $S,Z$ by zero to $\mathbb Z$ and define
$e_x=S_x-\lambda Z_x$, $J=(m+1)\sqrt\gamma/2$ and $\rho=\sqrt{n/2}$.
For sequences put $|v|_B^2=B^{-1}\sum_{x\in\mathbb Z}|v_x|^2$.
Use $I=1_{[0,B)}$, $C_x^l=\#\{i:x<a_i\le x+l\}$ and
$\Delta_l v_x=v_{x+l}-v_x$. All errors in this section are uniform for
$0\le t\le T_0$, with $T_0$ an arbitrary fixed constant, and $l=\lfloor tb\rfloor$.
The key identity with an error tending to zero in $|\cdot|_B$ is

$$
 J\Delta_l e=C^l-tI-\rho\eta_l+o_{L^2}(1),\qquad
 \eta_l=1_{[-l,0)}+1_{[B-l,B)}. \tag{S7}
$$

**The triangle.** Direct differencing gives
$J\Delta_1 S_x=1_A(x+1)-C^m_{x-m}/m$, writing $A$ for the translated marks.
The second term includes the final drop of each triangle.
$Y_x=b C^m_{x-m}/m$ has sum $B$ and
$|Y|_B^2\le(B/n^2)(n/m+\gamma)=1+o(1)$ by the rectangular
second moment. Only $O(m)$ sites of its support lie outside $[0,B)$,
so there its sum is $o(B)$ by Cauchy. It follows that $|Y-I|_B=o(1)$.
Sum the first differences over $l$ steps. The total error in replacing
the $l$ translates of $Y/b$ by $I/b$ is bounded in this norm by
$(l/b)(|Y-I|_B+\sqrt{2l/B})=o(1)$. This gives the first two terms of (S7).

**The table.** We have $r_0=1$, $0\le r_j\le e^{1}/m$ for $j\ge1$
by the initial geometric progression and the averaging recurrence for the
increments. For $j\ge1$,

$$
 z_j-z_{j-1}=(1+1/m)(r_j-r_{j-m}).
$$

Thus these differences are $O(1/m)$ except at $j=m$, where the difference
is $-1+O(1/m)$. At the ends $z_0=1/m$ and $z_{T-1}$ differs from one
by an exponentially small quantity. Reversing the table gives upward
jumps of size one up to small errors at sites $0,B$.
More precisely, for $V_x=Z_x-1_{\{x\ge0\}}-1_{\{x\ge B\}}$,
$\sum_x(\Delta_1 V_x)^2=O(\log n/m)$. To see this, the last
$m\lceil10\log_2 n\rceil$ sites of the table and the exit have differences
$O(1/m)$ after the jumps are removed. On the other sites use the decay
after (S5), including the entry error. By telescoping,
$\sum_x(\Delta_l V_x)^2\le l^2\sum_x(\Delta_1V_x)^2$.
Now $J\lambda\sim\rho$, $|\rho\eta_l|_B^2=2l\rho^2/B=O(1)$, and
$n l^2\log n/(Bm)=o(1)$, giving the last term of (S7).

**The number of holes.** The slack in (S3) is at most
$1+(Q-1)\|f\|_2^2-W^2/\|Z\|_2^2=O(1/n)$ by section 2.
Write $p_j$ for the number of ordered differences equal to $j>0$.
This slack equals
$2\sum_{j\ge1}(1-p_j/\gamma)\sum_i f_i f_{i+j}$.
For $j\le T_0b=o(m)$ the autocorrelation is $\gg1/m$ by taking the
first quarter of the indices. Thus
$\sum_{1\le j\le T_0b}(\gamma-p_j)=O(m/n)=O(\sqrt n)$.
Consequently

$$
 \sum_x(C_x^l)^2
 =nl+\gamma l(l-1)-2\sum_{j=1}^{l-1}(l-j)(\gamma-p_j)
 =B(t+t^2+o(1)).
$$

This also holds for $l=0$. Since $\sum_x C_x^l=nl$ and only $O(l)$
possible sites lie outside $[0,B)$, Cauchy gives
$|C^l-tI|_B^2=t+o(1)$. We also have $|\rho\eta_l|_B^2=t+o(1)$.
For the cross term observe the exact endpoint identity

$$
 \sum_x C_x^l\eta_l(x)
 =\sum_{a\in A}\big((l-a)_++(l-B+a)_+\big).
$$

The term involving $tI$ paired with $\rho\eta_l$ is $o(1)$ after division
by $B$. Therefore (S7) yields

$$
 |J\Delta_l e|_B^2=F_n(t)+o(1),\qquad
 F_n(t)=2t-\frac1\rho\sum_{a\in A}
 \left((t-a/b)_++(t-(B-a)/b)_+\right). \tag{S8}
$$

Replacing $l/b$ by $t$ in the sum costs at most $2n/(b\rho)=o(1)$.
The jump terms in (S7) are essential for this formula.

## 4. A single endpoint test and averaging

Each $F_n$ is concave, and (S8) shows it is bounded below by $-o(1)$
on every fixed compact subinterval of $[0,\infty)$. We first bound
$F_n(t_*)$ at $t_*=4/3$. Keep the marks within distance $t_*b$ of either
end. There are $O(\sqrt n)$ by counting differences separately at each end.
Let $G$ be their unweighted boxcar counts divided by width
$h=\lceil n^{3/4}\rceil$, using shifts $0,\ldots,h-1$.
By the joint difference bound, $\sum G^2\le\gamma+O(\sqrt n/h)=\gamma+o(1)$.
Take the test function
$w(x)=\sum_{u\in\{0,B\}}(t_*-|x-u|/b)_+$ on $[0,B+h-1]$.
Summing the two triangles gives
$\sum w^2=2bt_*^3/3+O(h+1)$.
As each kept mark moves by less than $h=o(b)$ under smoothing,

$$
 \frac1\rho\sum_{a\in A}w(a)
 \le\frac1\rho\sum_xG(x)w(x)+o(1)
 \le 2\sqrt{t_*^3/3}+o(1).
$$

Here $\gamma b/n\to1$. Hence
$F_n(t_*)\ge 2t_*-2\sqrt{t_*^3/3}-o(1)=8/9-o(1)$.
For any fixed $T_0>t_*$ this lower bound holds in the liminf uniformly
on $[t_*,T_0]$. Indeed use the chord from $t_*$ to a farther fixed
$T_1>T_0$ with $F_n(T_1)\ge-o(1)$, take the liminf, then let
$T_1\to\infty$.

Choose $i,j$ independently uniformly from $0,\ldots,\lfloor T_0 b\rfloor$.
The average of $|J\Delta_{|i-j|} e|_B^2$ is at most
$2J^2\mathcal E/B$ by the variance identity for translates on
$\mathbb Z$. The fraction with $|i-j|\ge t_* b$ tends to
$(1-t_*/T_0)^2$. Equations (S7)–(S8) thus imply

$$
 \liminf n\mathcal E\ge(1-t_*/T_0)^2\,8/9,
$$

since $2J^2/B\sim n$. Letting $T_0$ tend to infinity proves the desired
residual bound.

## 5. Conclusion and boundary of the claim

Substitute in (S4). We obtain
$(\sqrt B+c\sqrt{Q-1})^2\ge W^2+(8/9-o(1))n/\gamma$.
Subtracting squares and using $\sqrt B\sim W$ gives
$B\ge(W-c\sqrt{Q-1})^2+(8/9-o(1))n/\gamma$.
Expand with $Q=n/\gamma$. The linear coefficient in $\gamma B$ is
$c^2+8/9=16/9$, proving (S1).

The [renewal checks](renewal.py) and [increment checks](increments.py)
exercise the finite identities. The asymptotic argument is a written
deduction awaiting external review. It uses no numerical kernel certificate
or assumed open conclusion.

## 6. Retaining the exceptional endpoint weights

For the specific weights $w_i\in\{1/\sqrt2,1\}$ of problem 864 the same
proof gives the stronger weighted statement

$$
 B\ge W^2-2cW\sqrt Q+(16/9-o(1))Q. \tag{S9}
$$

Here is a precise change of variables to avoid an integrality assumption
in this extension. Write $n=W^2/Q$, $\gamma=W^2/Q^2$ and
$p_i=\sqrt\gamma\,w_i$. Now $n$ is an effective mass and $1\le\gamma\le2$.
We have $\sum p_i=\sum p_i^2=n$ and
$\sum_{a_i-a_j=t}p_i p_j\le\gamma$ for $t\ne0$.
All the sums over actual marks in sections 2–5 can now be read with
masses $p_i$. In particular the counts $C_x^l$ sum these masses,
the arrival in (S7) is the mass at $x+1$, and the diagonal term in the box
identity remains $nl$. Replace $p_j$ in the hole calculation there by
the sum of the mass products at distance $j$. The endpoint identity
and the sum in (S8) acquire a factor equal to each mark's mass. The
mass $M$ in either end block of length $t_*b+1$ satisfies
$M^2\le\sqrt2 M+2\gamma(t_* b+1)$ by counting ordered differences,
so the smoothing error is still $o(\sqrt n)$. The diagonal term for
the restricted boxcar is at most $\sqrt2$ times the retained mass
divided by $h$. No other use of unit marks occurs.
The bounds are uniform over $1\le\gamma\le2$. Dividing the resulting
(S1) by $\gamma$ proves (S9).

**Endpoint stability.** If (S9) is tight up to $o(Q)$, the weighted
mass on each end has a specified limiting shape. With $u$ equal to
zero or $B$ and $\rho=\sqrt{n/2}$,

$$
 \frac1\rho\sum_i p_i\,\delta_{|a_i-u|/Q}
 \quad\longrightarrow\quad
 \frac98(4/3-t)_+\,dt\quad(t\ge0)
$$

against continuous compactly supported tests. Indeed (S4) gives
$\limsup n\mathcal E\le8/9$, so the chord and averaging argument forces
$F_n(4/3)\to8/9$. Otherwise a subsequence with a fixed excess there would
contradict this limsup. In the endpoint Cauchy test retain marks within
$Kb$ of either end for any fixed $K>4/3$. The norm bound is unchanged
and the inner product tends to its maximum after normalization, so
$\|G-\sqrt\gamma\,w/\|w\|_2\|_2=o(1)$, with $w$ the triangular test
from section 4. For a test supported strictly inside $[0,K)$ on the
chosen end, replacing the marks by their smoothed counts costs $o(1)$
after division by $\rho$ by uniform continuity. Cauchy then permits
replacement by that multiple of $w$ at cost $o(1)$.
Finally $b/Q\to1$ and
$\sqrt\gamma\,b/(\rho\|w\|_2)\to9/8$, giving the displayed density.
