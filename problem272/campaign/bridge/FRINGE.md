# Restricting the possible sites of exterior marks

This is a written refinement of [the mark bound](MARKS.md) for review.
It is independent of any proposed numerical cutoff. All quantities below
are upper bounds and can be rounded down when integral.

## Rectangle and eligible sites

Choose a nonempty collection of ordinary interval members. They contain
a common point c. Write their maximum left and right extents from c as
$A,B$, their union length as $W=A+B+1$, their number as $I$, and put
$M=(A+1)(B+1)-I$. One can use the larger
$M=\lfloor(W+1)^2/4\rfloor-I$ if the extents are unknown.
Use *only these intervals* to form the zones $Z_x$ in MARKS.md, setting
$Z_x=\{x\}$ off the union. Let $z_x=|Z_x|$.

For an integer threshold $L$, eligible sites are those with $z_x\le L$.
For $L<1$ there are none. For $L\ge W$ all sites are eligible. Otherwise
put $g=W-L$ and define
$$
 R(g,M)=
 \begin{cases}
 2g-\lceil\sqrt{4(g^2-M)}\rceil,& M<g^2,\\
 \lfloor(M+g^2)/g\rfloor,& M\ge g^2 .
 \end{cases}
$$
There are at most $t=\min(n,n-W+R(g,M))$ eligible sites,
forming at most two end intervals of $[n]$. Therefore any residue
class modulo $d$ contains at most
$$
 X=\min\{b,\lfloor(t+2d-2)/d\rfloor\},\qquad
 b=1+\lfloor(n-1)/d\rfloor
$$
eligible sites. Set $X=0$ separately for $t=0$.

Indeed, the zones grow by inclusion towards $c$ on either side, and
$z_c=W$. Let $p,q$ count eligible sites in the union on the left and
right. Each such left site lies in the interval attaining left extent
$A$, so its zone already includes the whole left side through $c$.
Hence the $g$ rightmost possible endpoints are absent from this zone.
In particular $p>0$ implies $g\le B$, and all rectangle cells with
one of those $p$ left sites and any of those $g$ right endpoints
are missing. Interchanging sides gives a second missing rectangle.
They overlap in at most $\min(p,g)\min(q,g)$ cells, so for $r=p+q$,
$$
 M\ge gr-\min(p,g)\min(q,g)\ge gr-\min(g^2,r^2/4).
$$
If $M<g^2$, each of $p,q$ is below $g$ by the individual rectangles,
and the quadratic inequality gives $r\le R(g,M)$. Otherwise the
linear inequality gives the stated result. Summing the ceiling of
length divided by $d$ over the two end intervals gives $X$.

**Optional short-member correction.** If the minimum member size
is at least $v$, and $L+2-R(g,M)\ge v$, one can reevaluate $R$
using $M$ minus the number of cells of length less than $v$.
That number is $\binom v2$ when $A,B\ge v-2$, or use the exact
count of $(i,j)\in[0,A]\times[0,B]$ with $i+j+1<v$. Indeed
the first rectangle has minimum length at least
$(A-p+1)+(B-g+1)+1=L+2-p$. The second has minimum length
at least $L+2-q$. They are disjoint from all missing short cells.

## Using the same restriction throughout the incidence argument

Fix the parameters $a,k,d,u,b,s,o,\ell,w,f$ of MARKS.md.
Take $L=n-(a-k-2)d-2$. Every mark must be eligible by the first
zone test, so the step contributes zero if $t=0$.
With no chosen intervals use $t=n$ and $X=b$.
Otherwise make all of the following substitutions together:

* $s'=\min(s,k+X)$ in the depth threshold $C_0\ge s'o$,
  shallow estimate $A_d$ and unrestricted residual $L_d$.
* Replace $J$ by
  $J'=\min(2,X)f(b-3)+\max(0,X-2)f(b-4)$.
* Use
  $h'=\min(Xo,\lfloor(s'-1)o(C_0+1)/(C_0+1-s'o)\rfloor)$
  and replace $R_O$ by the minimum of
  $Xw,\ 2kh'+k(w-1)-1,\ (2k-1)X\ell+k(w-1)$.
  For $k=1$ include $\max(X\ell,w)$ and for $d=1$ use zero.
  Keep the original $b$ for the geometric quantities, including
  $\ell$, $f$ arguments and the test $b<2a+2$.
* For the pivot estimate $P_d$, take $t$ plus, if $o=2$, the
  eligible-site upper bound at $L_2=n-(2a-2k-2)d-2$.

For justification, any member has at most $s'$ eligible sites, since
its core is on one residue and at most $k$ sites are exterior. Its
core has at most $s'-1$ eligible sites, since at least one mark is
present. Whenever groups with disjoint cores are compared, only
eligible sites can be charged by marks of the opposite group. This
gives the new $s'$ for both the high-depth and unrestricted pivot
arguments. At most two of the $X$ eligible positions on a line are
endpoints, giving $J'$. When one line has a pivot of depth $C>C_0$,
every member on a different line must mark one of at most $X$ eligible
sites of the first line. There are at most $Xw$ such members, at most
$X\ell$ on one other line, and at most $Xo$ through any common
outside core point. A group of $q$ such members with a common core
point satisfies $q(C-s'o)\le C(s'-1)o$ by counting meetings as
in MARKS.md. These observations give all the substitutions.

For example, at $n=805$, $W=701$, $M=120$, $a=17$, $k=3$, $d=25$,
$u=45$, the first threshold is $503$, $g=198$ and $R=0$,
so at most $104$ sites and $X=6$ per line are available. The
depth argument may use $s'=9$ instead of $s=36$.

## Occupancy of one mark across residue lines

A separate improvement applies to $w$, the number of occurrences of one
fixed mark at a given step. Put
$$
 E=\sum_{2\le r\le k+1,\ r\mid d}\varphi(r),\quad
 C(B)=\lfloor (B-1)/a\rfloor,\quad z=n-(b-1)d.
$$
One may further cap $w$ by
$$
 zC(b)+(d-z)C(b-1)+E\big(\ell-C(b-1)\big).
$$
Indeed, there are $z$ lines of length $b$ and $d-z$ of length $b-1$.
For a fixed mark $x$, two cores marked $x$ on one line that overlap in
at least two sites force their intersection AP to have step $d/r$,
where $r\mid d$ and $2\le r\le k+1$ by the intermediate marks.
The mark cannot be on that line by maximality, and the difference
between $x$ and the line, divided by $d$ modulo one, has reduced
denominator dividing $r$ and larger than one. This permits at most $E$
exceptional lines. On each other line the cores overlap in at most one
site, so starts are separated by at least $a$ steps and the count on
a length-$B$ line is at most $C(B)$. The exceptional lines instead use
the cap $\ell$. This proves the claimed formula. For example, at
$n=805$, $d=26$, $a=17$, $k=3$, this reduces $w$ from 44 to 26.

When $E=0$, one may also replace $o$ by $1+[b\ge 2a+1]$ in all
stepwise bounds. Two cores through the same point carrying the same
mark then require at least $2a+1$ sites in their union.

## Occupied residues from missing short intervals

Suppose all members have size at least $v\ge2$ and $d>v$.
Suppose also that $A,B\ge d-2$ and **no possible mark** of
the selected step-$d$ members lies in $[c-d+2,c+d-2]$. It suffices
that $g>0$ and $\min(A,B)\ge d-2+R(g,M)$, or that no sites are
eligible at all. For unknown extents one can use
$$
 \min(A,B)\ge
 \left\lceil\frac{W+1-\sqrt{(W+1)^2-4I}}{2}\right\rceil-1
$$
by $I\le(A+1)(B+1)$.

Let $j$ be the number of residue lines *other than* the one through
$c$ which contain a selected core of step $d$. Then
$$
 \sum_{l=v}^{d-1}\min(j,l)\le M-\binom v2.
$$
Indeed, order these lines as $c-i_t\bmod d$ with
$1\le i_1<\cdots<i_j\le d-1$. Given $v\le l<d$, every cell
$[c-x,c+l-1-x]$ with $0\le x<l$ lies in the central segment and
cannot meet the member through a mark. It misses line $t$ if
$i_t-(d-l)\le x\le i_t-1$. For $1\le t\le\min(j,l)$ choose
$x_t=\max(t-1,i_t-(d-l))$. These values are strictly increasing,
belong to $[0,l-1]$ and satisfy the required inequalities. Their
cells must be missing. Shorter lengths $l<v$ contribute the separate
$\binom v2$ inevitable missing cells.

Thus one may cap $w$ by $(j_*+1)\ell$, where $j_*$ is the
greatest $0\le j\le d-1$ satisfying the displayed test. When
$M-\binom v2<d-v$, only the line through $c$ is possible.
In that case use $P_d+kR_L$ directly: the on-line argument in MARKS.md
does not require the depth to be large. For example, with $W=701$,
$v=16$, $M=120$, $n=805$, $d=25$, $a=17$ and $k=3$, one line
is forced, $b=33<2a+2$ and $R_L=0$. Consequently the entire
step costs at most $P_d$, even if the core depth is small.
