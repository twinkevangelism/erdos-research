# Weighted differences and a second moment using outsider sums

All deductions here are written proofs. For the scope of the Lean proof see
[the audit](AUDIT.md). The reflection and weighted inequalities through (3)
are reconstructions of prior work. See [sources](SOURCES.md).

## Hypotheses and reflection

Take integers $N,h\ge1$ and $A\subseteq[1,N]$. Count each unordered pair
once, including $(a,a)$. At most one total $s$ has multiple pairs. Put
$R=A\cap(s-A)$ if it exists and $R=\varnothing$ otherwise. Write
$D=A\setminus R$, $r=|R|$, $d=|D|$, $k=r+d$, $W=d+r/\sqrt2$,
$Q=d+r/2$, and $L=N+h-1$.

Two distinct starts $a<b$ of a positive difference $j$ give the representations
$\{a,b+j\}$ and $\{a+j,b\}$ of $a+b+j$. The first contains $a$ and the
second does not. This remains true for $b=a+j$, when the second pair is a
double. Hence $s=a+b+j$, the other start is uniquely $s-a-j$, and both
pairs lie in $R$. In particular no positive difference has three starts.
Conversely a pair inside $R$ reflects to a second pair unless its endpoints
sum to $s$. In that fixed case there is no other start. The $j=0$ terms
must be counted separately.

Reflection on $R$ has $\lfloor r/2\rfloor$ two-element orbits and possibly
one fixed element at $s/2$. Exactly $\lfloor r/2\rfloor$ positive pairs
are fixed as unordered pairs. Thus the number of doubled positive distances is
$(\binom r2-\lfloor r/2\rfloor)/2$. The midpoint contributes to $r$ once,
even though it occurs twice in the corresponding representation.

## Exact deficit and ties

Give weight $1/\sqrt2$ on $R$, one on $D$, and zero elsewhere.
Let $P(j)=\sum_a w_aw_{a+j}$. Then $P(0)=Q$. For $j>0$, doubled pairs
give $P(j)=1$, as do single pairs from $D$. A mixed pair gives $1/\sqrt2$,
a fixed pair $1/2$, an unused distance zero. Put $Y(t)=\sum_{i=0}^{h-1} w_{t-i}$
on $I=[1,L]$ and $V=\sum_{t\in I}(Y(t)-hW/L)^2$. For the unused, mixed
and fixed distances let $U,M,F$ respectively denote the sums of
$(h-j)_+$ over those positive distances. Distances beyond $N-1$ count as
unused. Each pair at distance $j$ has $(h-j)_+$ common translates. Hence

$$
\sum_t Y(t)=hW,\qquad
\sum_t Y(t)^2=hQ+h(h-1)-2U-(2-\sqrt2)M-F.
$$

Subtract the squared mean contribution to obtain

$$
 W^2=L\left(1+\frac{Q-1}{h}
 -\frac{2U+(2-\sqrt2)M+F+V}{h^2}\right). \tag{1}
$$

This proves the proposed bound for every positive $h$, including $h>N$.
More generally any nonempty finite set of shifts with size $h$ works for
the inequality if $L$ is the size of any set containing all translates.
This follows by bounding the inner product of distinct translates by one.

Equality requires $Y$ constant and every distance below $h$ fully charged.
For $A=\varnothing$ it holds exactly for $h=1$. Otherwise constancy at
$t=1$ forces $1\in A$. Since $Y(t)-Y(t-1)=w_t-w_{t-h}$, the marks up to
$N$ must be exactly $1,1+h,\ldots$ with equal weights. If $h>1$ then
distance one is missing. For $h=1$ all of $[1,N]$ is required, and $N\ge4$
already repeats both 4 and 5. Precisely $N=1,2,3$ give nonempty equality.
This explains the 19 ties in the finite audit.

## Optimizing the shift length

For $k>0$, $Q\ge1$ and $Q\le W$. If $B,C\ge0$, the infimum over
positive integer $h$ of $(B+h)(1+C/h)$ lies between
$(\sqrt B+\sqrt C)^2$ and this number plus one. For the upper estimate take
$h=\max(1,\lceil\sqrt{BC}\rceil)$ and use $(h-\sqrt{BC})^2/h\le1$.
Apply this with $B=N-1$, $C=Q-1$. Thus
$W^2\le(\sqrt{N-1}+\sqrt{Q-1})^2+1$.
An explicit bound also follows without knowing $Q$. Set $X=N^{1/4}$,
$h=\lceil X^3\rceil$. Then
$W^2\le X^4+X^3+(X+1)(W-1)$. The quadratic moved to the left is increasing
for $W\ge X^2+X+1/2$ and positive there. Consequently

$$
 W\le\sqrt N+N^{1/4}+1/2,\qquad k\le\sqrt2\, W. \tag{2}
$$

The empty case is immediate. The optimum scale is $N^{3/4}$ when
$k\asymp\sqrt N$. Since $W=k(1-(1-1/\sqrt2)r/k)$, the exact leading
threshold **from this scalar estimate alone** is

$$
 \rho_0=\frac{1-\sqrt3/2}{1-1/\sqrt2}=0.4574178834\ldots. \tag{3}
$$

For $r/k\le\rho_0$ one has $k\le(2/\sqrt3)(\sqrt N+N^{1/4}+1/2)$.
A limsup at most $\rho_0$ suffices asymptotically. Above it the coefficient
from (2) exceeds $2/\sqrt3$. This is a limitation of that inference.

An additional concentration test follows from (1). If all core marks lie in
an interval of diameter $b<N-1$, its $m=b+h$ possible shifted sites carry
at least $hr/\sqrt2$ mass. Write $\eta=m/L$. Cauchy on the two parts of
$I$ gives $V\ge h^2(r/\sqrt2-\eta W)_+^2/[L\eta(1-\eta)]$.
When the positive part is active this yields
$r^2/(2m)+d^2/(L-m)\le1+(Q-1)/h$. For example, with $r/k\to0.9$ and
$b\le0.54N$, use a containing interval of diameter $\lfloor0.54N\rfloor$.
The limiting coefficient of $k^2/N$ on the left is
$0.81/1.08+0.01/0.46>3/4$, so the target holds. The same test applies to
any covering set of shifted core sites.

## A bound with a count of four-term relations

Now suppose $s$ exists. Define
$\Delta=|s-(N+1)|$, $\alpha=(5-\sqrt{17})/2$,
$\beta=\sqrt{1+\alpha/2}=\sqrt2(1-\alpha/2)$.
Count the tuples $x,y,z,w\in D$ with $x\le y$ and $x+y+z=s+w$.
Let $P$ denote their number and $P_h$ their total weight
$(1-|x+y-s|/h)_+$. These symbols are distinct from the function $P(j)$.
Indices may coincide. We obtain

$$
 \boxed{(r/\sqrt2+\beta d)^2\le
 (L+\alpha\Delta/2)\left(1+\frac{Q-1+\alpha P_h}{h}\right).} \tag{4}
$$

**Proof.** Write $c(t),u(t)$ for the shifted counts on $R,D$ respectively,
zero off $I$. Let $Tt=s+h-1-t$ and $J=I\cap T(I)$ of size $L-\Delta$.
Write $Tu=u\circ T$. We have $Tc=c$ and $c$ vanishes outside $J$.

The usual mixed moment, charging both orientations of each mixed pair, is

$$
 M_0=\sum_t(c^2/2+u^2+2cu)\le h(h-1+Q).
$$

Each signed nonzero difference receives weight $1/2$ per core pair and one
per other pair. A different choice of terms gives

$$
 M_1=\sum_t(c^2/2+u^2+cu+u\,Tu/2)\le h(h-1+Q)+hP_h. \tag{5}
$$

Here $cu$ counts only the $D-R$ orientation. The last term counts ordered
$x,y\in D$ with weight $(h-|x+y-s|)_+/2$, since the two shifts must sum
to $s+h-1-x-y$. The signed value $x+y-s$ cannot be zero and has a unique
unordered pair. Its ordered weight is at most the full triangular weight,
also for $x=y$. It cannot occur in $R-R$ or $D-R$, because replacing the
subtracted $b\in R$ by $s-b$ produces another unordered representation of
$x+y$ using a core element. An overlap with $D-D$ has a unique ordered
pair $w,z$ and is precisely a tuple counted by $P_h$. This proves (5).

On $J$ write $v=(u+Tu)/2$, $a=(u-Tu)/2$. The symmetric and antisymmetric
parts are orthogonal. Since $\alpha^2=5\alpha-2$, one has

$$
 (1-\alpha)M_0+\alpha M_1=
 \sum_J(c/\sqrt2+\beta v)^2+(1-\alpha/2)\sum_J a^2
 +\sum_{I\setminus J}u^2.
$$

Pair the first and last components with the vector equal to one on $J$
and $\beta$ elsewhere in $I$. Its squared norm is $L+\alpha\Delta/2$ and
the inner product is $h(r/\sqrt2+\beta d)$. Cauchy proves (4), retaining
an optional nonnegative deficit $(1-\alpha/2)\sum_J a^2$ before projection.

**Restricted consequence.** For $\Delta=o(N)$, assume some sequence
$\sqrt N\ll h\ll N$ with **both ratios diverging** and $P_h=o(h)$.
By (2), $Q=O(\sqrt N)$. Then (4) proves the target throughout

$$
 \limsup r/k\le
 \frac{\beta-\sqrt3/2}{\beta-1/\sqrt2}
 =0.5997796355\ldots. \tag{6}
$$

It suffices that $P=o(N)$, by taking $h=\lceil\sqrt{N(Q+P)}\rceil$ in
the range $k\asymp\sqrt N$ (smaller sets already meet the target).
For $\Delta/N\to\delta$, replace $\sqrt3/2$ in (6) by
$\sqrt{3(1+\alpha\delta/2)/4}$. Use (3) whenever stronger.
There is no assertion of sparsity for arbitrary admissible sets.

**Converse.** Put $B=N-1+\alpha\Delta/2$, $V_\beta=r/\sqrt2+\beta d$.
Using $P_h\le P$ and the integer optimization above yields

$$
 \alpha P\ge
 \left(\sqrt{(V_\beta^2-1)_+}-\sqrt B\right)_+^2-Q+1.
$$

A fixed leading excess therefore forces order $N$ such relations.
See [stability](STABILITY.md) for a more precise count near weighted equality.

### A failed shortcut

The form $c^2/2+2cu+u^2$ has negative determinant. Replacing both window
counts by their means to infer $k^2-r^2/2\le N+o(N)$ is unjustified.
Plasma's [obstructions](https://erdosproblems.ai/wiki/research/erdos_864/obstructions)
give a continuum example. That example alone does not disprove an integer
inequality. Formula (4) pays for a different, positive quadratic form using
the actual overlaps in (5).
