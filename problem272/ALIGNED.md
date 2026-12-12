# Avoiders on several lattices through a point

**Proposition.** Let $n\ge14$. Let $F$ consist of distinct subsets of
$[n]$ with empty total intersection, every two distinct members having
nonempty arithmetic-progression (AP) intersection. One and two terms
are allowed. Suppose some point $c$ satisfies both conditions below.

1. Every member missing $c$ is an AP on its own step grid through $c$.
   This means its step divides the difference between $c$ and its first
   term. Different steps are allowed. There is no common-point
   requirement on these APs.
2. In every non-AP member $S$ there are two distinct points $x,y$
   different from $c$ with the following properties. The shortest AP
   containing $c,x,y$ is not contained in $S$, and $\{x,y\}$ meets
   every member missing $c$.

Then
$$
 |F|\le 1+\binom n2.
$$

In particular the second condition holds automatically if all non-AP
members are triples through $c$. The argument below addresses the
collision between charges for these members and charges for APs.
The proof is computer-assisted, using [aligned.cpp](aligned.cpp)
only for integer inequalities.

## Splitting by step and gcd

Assume at least two members, so there are no empty sets or singletons.
Translate $c$ to zero. Call members containing zero rooted and the
others avoiders. There is at least one avoider. By condition 1 an
avoider lies entirely on one side of zero. They all lie on the same
side by pairwise intersection. Reflect so they are positive, and
write the ground set as $[-A,B]$. Let $P$ be the greatest avoider
step, so $2P\le B$. The number of rooted pair members is at most
$\lfloor B/P\rfloor$, since each meets a fixed step-$P$ avoider.

Choose a pair in each non-AP as in condition 2. Call these selected
pairs. The shortest AP in that condition has step $\gcd(|x|,|y|)$
and endpoints the extremes of $0,x,y$. Every AP containing $0,x,y$
contains it, so no other rooted member contains the selected pair.
In particular the pairs are distinct and none makes an AP with zero.

For every $d\ge1$ put
$$
 a=\lfloor A/d\rfloor,\quad b=\lfloor B/d\rfloor,\quad N=a+b,
$$
and scale the multiples of $d$ by $1/d$. Let $K$ count pairs of
distinct nonzero integers in $[-a,b]$ of coprime absolute values.
These are the primitive pairs at $d$. Their counts over all $d$
sum to $\binom{A+B}2$. At step $d$ count the following three classes.

* Selected pairs of gcd $d$ in original coordinates.
* Rooted APs of step $d$ with at least three terms.
* Avoiders of step $d$.

Write the local excess as the sum of these counts minus $K$. If
the sum of positive local excesses plus $\lfloor B/P\rfloor$ is at
most $A+B+1$, the desired result follows.

A step with no avoider has nonpositive excess. Indeed in scaled
coordinates the [starred count](STAR.md) charges rooted APs with
at least four terms to covered primitive pairs not making an AP
with zero, with a possible surplus of one only if $a,b\ge2$.
Those covered pairs cannot be selected. A rooted three-term AP
uses its own primitive pair, also distinct from the selected pairs.
When $a,b\ge2$ the good pair $\{-2,-1\}$ cannot be so used since
the corresponding rooted triple misses every avoider. This spare
pair pays for any surplus.

If $P=1$, all avoiders are intervals with a common point, so the
[interval result](INTERVAL.md) applies. Henceforth $P\ge2$.

## Local estimate for a step with avoiders

Put $p=P/\gcd(P,d)$. On this scaled line the step-$d$ avoiders are
intervals $[u,v]$ in $[1,b]$. Let $L$ be their greatest left endpoint
and $R$ their least right endpoint. They meet one another and meet
the chosen step-$P$ avoider, so
$$
 1\le L<b,\qquad \max(L,p)\le R\le b .
$$
Indeed, a positive multiple of $d$ in the step-$P$ avoider becomes
a positive multiple of $p$. Set $h=\max(L,p)$.

The rooted APs at this step have the form $[-i,j]$ with $j\ge h$,
since they meet all avoiders. Let $t$ be the largest such $j$ among
the rooted APs of size at least three, setting $t=h-1$ if none occur.
Thus $h-1\le t\le b$.

The following local bound uses two rectangles of interval endpoints.
The first has $1\le u\le L,\ R\le v\le b$. The second has
$0\le i\le a,\ h\le j\le t$ with $[0,1]$ excluded. They contain
the avoider and rooted AP members of this step, respectively.

Consider a selected primitive pair $x<y$ in scaled coordinates.
At least one endpoint is a **positive multiple** of $p$. In particular
$y\ge h$, by the step-$P$ avoider and an avoider starting at $L$.

* If the pair misses $[L,R]$, it must have $1\le x<L$ and $y>R$,
  by meeting avoiders starting at $L$ and ending at $R$.
  Assign it to the cell $[x+1,y-1]$ in the first rectangle. This
  interval cannot be an avoider since the selected pair misses it.
  The rectangle permits a singleton cell even though this is not
  an actual member.
* If the pair touches $[L,R]$ and $y\le t$, then $x<0$, since
  otherwise the rooted AP attaining $t$ would contain both points.
  Assign it to $[x,y]$ in the second rectangle. That rooted AP cannot
  be present by privacy of the pair.
* All remaining pairs touch $[L,R]$ and have $y>t$.

Each of the first two assignments is injective. For the last group let
$Q$ count all primitive pairs touching $[L,R]$ with $y>t$, with at
least one positive endpoint divisible by $p$ and not making an AP
with zero. Our local excess is at most
$$
 D=L(b-R+1)+(a+1)(t-h+1)-[h=1,\ t\ge1]+Q-K. \tag{1}
$$
This avoids double counting even when a selected pair is itself
contained in an avoider.

## Bounds used to truncate (1)

For a union of three blocks
$$
 [-a,-1]\ \cup\ [1,t]\ \cup\ [R+1,b],\qquad 0\le t\le R,
$$
write $m=a+t+b-R$ for its size. Each prime $\ell$ divides at most
$\lceil m/\ell\rceil$ elements, by adding two floors and one ceiling.
A prime dividing two elements is at most $m$, since it divides
either a point of magnitude at most $m$ or the difference of two
points of the last block. Thus the number of primitive pairs is at least
$$
 C(m)=\binom m2-\sum_{\ell\le m\ {\rm prime}}
                 \binom{\lceil m/\ell\rceil}2.
$$
This also applies to the whole nonzero support, taking $t=R=b$.

Put $g(m)=\lfloor m^2/4\rfloor+m+1-C(m)$. The needed estimates are
$$
 g(m)\le m+2,\qquad
 g(m)>0\ \Longrightarrow\ m\le61,\quad m+2g(m)-1\le80. \tag{2}
$$
For $m\ge500$, use $\sum_\ell\ell^{-2}<23/50$ from
[the coprime estimate](STAR.md#counting-coprime-pairs),
$\sum_{\ell\le m}1/\ell\le\log m$ and
$\binom{\lceil x\rceil}2\le(x^2+x)/2$ for $x\ge0$. This gives
$C(m)\ge27m^2/100-m(1+\log m)/2>m^2/4+m+1$.
The last inequality holds at 500 and its margin increases thereafter.
The verifier checks (2) at every smaller integer including zero.

**Case $t<R$.** Take the three blocks above and put $v=t-L+1$
and $r=b-R$, so $m=a+t+r$. A pair $x<y$ in their union counted by
$Q$ must have $L\le x\le t$ and $R<y\le b$, since $y>t$ and one
point belongs to $[L,R]$. Hence $K-Q\ge C(m)-vr$. The two rectangle
counts in (1) together with this overlap allowance $vr$ sum to at most
$$
 (L-1)r+av+vr+m+1-a\le \lfloor m^2/4\rfloor+m+1-a
$$
since $(L-1)r+av+vr=tr+av\le t(r+a)$. Thus $D\le g(m)-a\le b+1$ using
$t<R$. If $p>1$ then $t\ge1$. In addition to the three-block
pairs, every pair $\{1,y\}$ with $t<y\le R$ and $p\nmid y$
counts towards $K-Q$. There are at least $\lfloor(R-t)/2\rfloor$
of them. Hence positive $D$ for $p>1$ forces
$$
 N=m+R-t\le m+2g(m)-1\le80.
$$

**Case $t\ge R$.** Put $z=R-L+1$, $e=t-R$, $r=b-R$ and $l=a+L-1$.
We have $Q\le z(r-e)$ and $N=l+r+z$. The total before subtracting $K$
in (1) is at most
$$
 L(r+1)+(a+1)(z+e)+z(r-e)
 = N+1+(L-1)r+a(z+e)+z(r-e)+e-a .
$$
The final terms after $N+1$ are at most $\lfloor N^2/4\rfloor$.
Indeed the expression is affine in $0\le e\le r$. At $e=0$ those
terms equal $r(l+z)+a(z-r)-a$, at most
$\max(r(l+z),z(l+r))$ since $a\le l$. At $e=r$ they are
$l(r+z)+r-l+(L-1)(1-z)$, at most
$l(r+z)+(r+z-l)-1=(l+1)(r+z-1)$.
Therefore $D\le g(N)$, and positive $D$ requires $N\le61$.

Consequently at $d=P$ the bound $D\le b+1$ is automatic apart
from the finite range $N\le61$, which the verifier checks directly.
For $d<P$ every positive bound is covered by $N\le80$.

## Summing the local bounds

For $a+b\le80$ the program computes the maximum of zero and (1)
over every allowed $L,R,t$ for each $a,b,p$. It counts $Q$ by a
two-dimensional prefix sum, splitting it into $t<y\le R$ with $y\ge L$
and $y>\max(R,t)$ with $L\le x\le R$. Denote the resulting bound
by $U(a,b,p)$ and the maximum over $a$ by $U(b,p)$.

For $p>1$ all positive bounds have $b\le22$ and $p\le13$. The
respective maxima over $b$ for $p=2,\ldots,13$ are
$$
 5,5,5,7,4,8,2,4,0,4,0,2.
$$
For fixed $p>1$, every contributing $d<P$ has the form $d=kP/p$
with $1\le k<p$ and $\gcd(k,p)=1$. Thus there are at most
$\varphi(p)$ such steps. Multiplying the displayed bounds by these
counts and summing gives 205.

The largest step contributes at most $\lfloor B/P\rfloor+1$.
Including the rooted pair members, it is enough that
$$
 2\lfloor B/P\rfloor+1+
 \sum_{d<P} U(\lfloor B/d\rfloor,P/\gcd(P,d))
 \le A+B+1. \tag{3}
$$
Use zero in the sum for $p>b$ or $b>22$ or $p>13$.
The sum vanishes if $B\ge23(P-1)$. Also
$B-2\lfloor B/P\rfloor\ge2P-4$ for $B\ge2P$, so (3) follows
when $2P-4\ge205$.

The code checks the remaining $P,B$ and every $A\ge\max(0,13-B)$
for which (3) does not already suffice. In these cases it first
checks $A+B\le80$, then uses $U(\lfloor A/d\rfloor,\lfloor B/d\rfloor,
P/\gcd(P,d))$ at each $d\le P$, including the largest. All tests pass.

## Reproduction

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra aligned.cpp -o aligned
./aligned
~~~

The run checked 1,687,493,088 local parameter tuples, 112,270 global
comparisons and 25 refined cases. It uses no external data, floating
point, or assertions disabled by compiler flags. These calculations
verify the numerical inequalities only. The proof does not cover
arbitrary avoiders or guarantee the defective pairs in condition 2.
