# A cubic threshold for short intersections

Let $\mathcal F$ consist of distinct subsets of $[n]$. Suppose any
two distinct members intersect in an arithmetic progression (AP) of
length between one and $L$ inclusive. Individual members can contain
arbitrarily long progressions. Take $L\ge8$ an integer.

**Theorem.** If $n\ge L^3$ then

$$
|\mathcal F|\le B(n)=1+\binom n2+\left\lfloor\frac{n-1}{4}\right\rfloor.
$$

If there is no common point then $|\mathcal F|\le1+\binom n2$.
The usual starred construction attains $B(n)$ with members of size
at most five. In particular the restricted extremum is exact for
intersections of length at most eight and $n\ge512$.

The proof uses the [starred count](STAR.md)
at one point and elementary pair degree estimates. The latter are
independent of the starred count. They also work on arbitrary finite
integer supports.

## Shared points through a fixed pair

Write $D_s$ for the maximum number of members of size at least $s$
through a fixed pair. We claim

$$
\begin{aligned}
D_2&\le n-2+\binom{L+1}{3}+\tfrac32L(L-1)
  \le n+\tfrac5{12}L^3,\\
D_s&\le\frac{n-2}{s-L}+\tfrac32L(L-1)\qquad(s>L).
\end{aligned} \tag{1}
$$

Fix a pair and use affine coordinates taking it to $0,1$. For each
member $A$ through the pair, form $S(A)$ from $0,1$ together with
the other points of $A$ occurring in at least one more member through
this pair. Points of $A$ outside $S(A)$ are private among these members.
There are at most $n-2$ such private points in total.

Every progression through $0,1$ has step $1/d$ for an integer $d>0$.
Thus any $z=i/j\in S(A)$, reduced with $j>0$, has $j\le L-1$.
More precisely $S(A)$ contains the entire step-$1/j$ progression
spanned by $0,1,z$. For $z$ outside the pair this follows by taking
another member through $0,1,z$. Its intersection with $A$ has step
$1/d$ with $j\mid d$, and the whole intersection belongs to $S(A)$.
The assertion is trivial at $0,1$. Write

$$
C_j=\{0,1/j,\ldots,1\}.
$$

**Nonprogressions.** At most $(L-1)(L-2)$ members through this pair
have $S(A)$ that is not an AP. To see this, choose the largest
denominator $j$ in $S(A)$, so $C_j\subseteq S(A)$.

* If a denominator $k$ does not divide $j$, label $A$ by $(j,k)$,
  choosing one such $k$. No other member with that label exists.
  Their intersection would contain $C_j,C_k$, forcing it to have
  step $1/d$ for a common multiple $d>j$. Then $1/d\in S(A)$
  contradicts maximality.
* Otherwise $S(A)$ lies on the step-$1/j$ grid. Since it contains
  $C_j$ and is not an AP, one of its extreme points $z$ lies beyond
  a gap in that grid on the left or right. Take this side and the
  reduced denominator $k$ of $z$. We have $k\mid j$ and $k<j$ by
  the progression property for $z$ above. Label $A$ by $(j,k)$
  and the side. If two members use this label, the nearer of the two
  extreme points occurs in both. Indeed both points are on the
  step-$1/k$ grid, and the farther one forces the entire grid up to
  it. The intersection contains $C_j$ and the nearer extreme, so
  fills every step-$1/j$ position up to that extreme. This contradicts
  the gap for the member with nearer extreme.

For each $1\le k<j\le L-1$ there are at most two labels, because
the two cases are disjoint according as $k\mid j$ or not. This proves
the count even when the shared parts of different members can repeat.

**Progressions.** If $S(A)$ is an AP its step is $1/j$ with
$1\le j\le L-1$, as its first positive point is $1/j$. When it has
more than $L$ points, choose an $(L+1)$-term subprogression of that
step containing $0,1$. No two members can use the same subprogression.
Thus there are at most

$$
\sum_{j=1}^{L-1}(L+1-j)=(L-1)(L+2)/2
$$

such members. In particular their number plus the preceding count is
at most $\tfrac32 L(L-1)$. For $S(A)$ an AP of at most $L$ points
there are at most

$$
\sum_{j=1}^{L-1}\binom{L-j+1}{2}=\binom{L+1}{3}
$$

possible shared parts, obtained by distributing at most $L-j-1$
extra points over the two ends of $C_j$.

For $D_2$, among the last group count members with a private point
by their private points and count the others by their shared parts.
This proves the first line of (1) by $L\ge8$.
For $D_s$ with $s>L$ each member in the last group has at
least $s-L$ private points. This proves (1).

## Large avoiders at some point

Suppose the family is nonstarred and has at least two members, so no
member has size zero or one. Set $T=n/(3L)\ge L^2/3$. For a point $c$
call the members omitting $c$ its avoiders. First suppose some point
$c$ has smallest avoider size $t\ge T$. Write $G$ for its avoiders
and $H$ for the members containing $c$.

If $t\ge n/7$, select $t$ points per avoider. The selected sets meet
in at most $L$ points. Cauchy-Schwarz on the point degrees gives

$$
\frac{t^2|G|^2}{n}\le t|G|+L|G|(|G|-1),\qquad
|G|\le\frac{n(t-L)}{t^2-Ln}\le\frac{7}{1-49L/n}<30.
$$

When $|G|\ge2$, any pair member through $c$ must have its other
point in all avoiders. At most $L$ such pair members occur. Adding
the missing pairs through $c$ and the singleton $\{c\}$ to $H$
preserves its starred property, so $|H|\le B(n)-(n-L)$. This leaves
enough room for $G$ even in the stronger bound, since $n\ge L^3$
and $L\ge8$.

When $|G|=1$, use the following special case of
[Bie's few-avoider bound](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/SharperNearStar.md).
In the starred count on $H$, each step with positive contribution
requires the member $c+d[-2,2]$. In fact both extents are at least
two, and a missing $(2,2)$ cell would strictly increase the
contribution on completing the rectangle, since the corresponding
mixed pair is nonprimitive. This would exceed the upper bound of
one. No three of the four noncentral points form an AP, and neither
do all four. The unique avoider therefore omits at least two of
these points per positive step. Each omitted point occurs for at most
two steps. Its pair member with $c$ is unavailable, so the number
of unavailable pairs cancels the entire positive contribution.
The missing singleton $\{c\}$ pays for the avoider.

For $T\le t<n/7$, every member through $c$ meets one fixed smallest
avoider. Thus $|H|\le tD_2$. Count pairs in the avoiders for
$|G|\binom t2\le\binom n2D_t$. By (1),

$$
\frac{|H|}{\binom n2}
<\frac{17n}{42(n-1)}<0.41 .
$$

Since $n\le3Lt$ and $t\ge L^2/3$ we have $n/(t-L)\le24L/5$.
Consequently

$$
\frac{|G|}{\binom n2}
\le\frac{24L/5+\tfrac32L(L-1)}{\binom{L^2/3}{2}}
=\frac{18(3/2+33/(10L))}{L^2-3}<0.57,
$$

where $\binom u2=u(u-1)/2$ for real $u$. Both numerical bounds
follow on taking $n=512,L=8$ and decrease thereafter. Their sum
is less than one.

## Small avoiders at every point

In the remaining case take a smallest member $A$, of size $r<T$.
For each $x\in A$ choose an avoider $B_x$ of size less than $T$.
Every member meets $A$ at some $x$ and must also meet $B_x$ at
some $y\ne x$. Hence

$$
|\mathcal F|\le\sum_{x\in A}|B_x|D_r<rTD_r.
$$

If $r\le L$, then $rD_r\le 17Ln/12$ by (1). When $r=L+1$,

$$
rD_r\le (L+1)(n+\tfrac32L^2)
\le Ln(1+1/L)(1+3/(2L))<17Ln/12 .
$$

Finally if $r\ge L+2$, then $r/(r-L)\le L/2+1$ and

$$
rD_r\le (L/2+1)n+\tfrac32L(L-1)T
=(L+1/2)n<17Ln/12.
$$

Thus $|\mathcal F|<17n^2/36<\binom n2$. This completes the proof.
