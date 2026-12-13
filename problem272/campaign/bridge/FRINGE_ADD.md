# Further restrictions on the eligible end intervals

These are proposals for independent review, separate from the current
checker. Use the notation of [FRINGE.md](FRINGE.md), especially the
eligible count $t$ and the exceptional residue count $E$. Each step
$d$ is fixed. No change in numerical cutoff is claimed.

## Exceptional residues and the position of the mark

Even if $E>0$, set $E=0$ in the fixed-mark and multiplicity bounds if
$$
 2(t-1)<(2a-2k+1)d.
$$
This follows from a position constraint. Suppose two members both
mark $x$ and their cores overlap in $h\ge2$ sites. Then
$$
 \min(x-1,n-x)\ge(a-k+1/2)d.
$$
In fact the AP step is $d/r$, $r\ge2$, and the overlap uses at least
$(r-1)(h-1)$ internal marks in both members. Since $h\le k+1<a+1$,
neither core contains the other. The overlap is flanked left and right
by exclusive core tails of at least $a+1-h$ sites each. The intersection
can extend past either end of the overlap by at most
$k-(r-1)(h-1)$ steps of $d/r$, paid as marks by the member whose core
ends there. For $h\le k$ this gives, in units of $d$, the lower bound
$$
 a+1-h-\frac{k-(r-1)(h-1)}{r}
 =a-\frac{k+h-1}{r}\ge a-k+1/2 .
$$
For $h=k+1$ we must have $r=2$, with all $k$ marks internal.
Then $x$ is at least half a step from the ends of the overlap.
This proves the position constraint. When $2(t-1)<(2a-2k+1)d$,
the eligible sites are two end intervals of total length at most $t$,
so none meets the position constraint.

More generally, if $b<2a+1$, every double occurrence of a mark in a
group of cores through a pivot requires $h\ge2$. The mark must be in
one of at most $E$ exceptional residues relative to the pivot. If $t_2$
is the second eligibility count, cap the second term of $P_d$ by
$$
 \min(t_2,E\lfloor(t_2+2d-2)/d\rfloor).
$$
For example, at $n=805,W=701,M=120,a=17,k=3,d=24$ we have $b=34$,
$t=t_2=104$ and arithmetic $E=5$. The residue test alone caps the
second term by 30. The position constraint reduces it further to zero.

## Other AP steps can force additional congruences

Suppose $t<n$. The complement of the eligible sites is a central
interval of length at least $n-t$. Any member that is itself an AP
of step $f$ lying in this central interval must be met by every
selected step-$d$ member on its core. Hence all step-$d$ cores occupy
the same residue modulo $\gcd(d,f)$. If several such $f$ occur, all
step-$d$ cores occupy one residue modulo the least common multiple $m$
of the corresponding gcds. Thus at most $d/m$ residue lines remain,
and $w$ may also be capped by $(d/m)\ell$. If $m=d$ the single-line
bound $P_d+kR_L$ from FRINGE.md applies.

Here is a sufficient test depending only on the count $I_f$ of AP
members of step $f$ and length at least two. Set
$$
 y=1+\lfloor(n-1)/f\rfloor,\qquad
 T=\min(y,\lfloor(t+2f-2)/f\rfloor)
$$
with $T=0$ when $t=0$. If
$$
 2T\le y+1,\qquad I_f>T(y-T+1),
$$
then at least one of these APs lies in the central interval.

To see this, the step-$f$ APs occupy one common residue line and have
a common point, since they are pairwise intersecting intervals on that
line. Number the line from 1 to $y'\le y$, with the common point at
index $u$. Its exterior segments to the left and right of the central
interval have lengths $L,R$ with $L+R\le T$. If every one of the APs
touches the exterior and $u$ is on the left exterior, there are at most
$u(y-u+1)\le T(y-T+1)$ choices by monotonicity on $1\le u\le T$.
For the right exterior reflect the line. If $u$ is central, the number
of choices is at most
$$
 L(y'-u+1)+Ru-LR
 \le\max\{L(y-L)+R,\ R(y-R)+L\},
$$
using the endpoints of $L+1\le u\le y'-R$ in the affine expression.
For $L<T$, we have $y-T-L\ge0$, so
$$
 T(y-T+1)-[L(y-L)+R]
 \ge (T-L)(y-T-L)+L\ge0.
$$
For $L=T$ the bound follows directly from $R=0$. The reflected
case gives the other term and proves the test.

For $n=805$, $t=104$, and $f=2$, one has $y=403$, $T=53$.
More than $18\,603$ step-2 AP members would therefore restrict every
eligible even step (with that value of $t$) to a single parity.
The test requires a certified lower bound on $I_f$ or a case split
that charges the alternative $I_f\le T(y-T+1)$.

## Implementation boundary

The positional and residue tests cap the actual single-pivot double
occupancy. In a proof that discounts this occupancy jointly with step
$2d$, use the reduced upper bound $v$ both in the pivot sum and in a
discount of the form $\max(0,v-\mathrm{error})$. The net expression
$v-\max(0,v-\mathrm{error})=\min(v,\mathrm{error})$ is nondecreasing.
An independently derived bound on the actual double occupancy does
not by itself reduce the set of possible *single* marks.
