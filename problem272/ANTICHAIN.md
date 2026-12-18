# An interval excludes most assignments through a fixed pair

Let $V$ be a finite set of integers and $\mathcal F$ a family of distinct
subsets of $V$ in which every two distinct members intersect in a nonempty
arithmetic progression (AP). Singletons and pairs count as APs.
Let $Q=[L,U]\cap\mathbb Z\subseteq V$ be an interval such that every
member has empty or AP trace on $Q$. This holds, in particular, if some
member contains $Q$. For any other member its trace is the intersection
of $Q$ with an AP. The covering member itself has trace $Q$.

Fix $x<y$ in $Q$. Write $m=y-x$, $X=V\setminus Q$, and
$g_z=\gcd(m,|z-x|)$ for $z\in X$. Write $w(t)$ for the maximum size
of a set of pairwise incomparable positive divisors of $t$ under
divisibility. Thus $w(1)=1$ and $w(p^a)=1$ for every prime power.

**Proposition.** Each non-AP member containing $x,y$ can be assigned a
point $z$ of that member outside $Q$, with at most $w(g_z)$ members
assigned to each $z$. Consequently

$$
\#\{A\in\mathcal F:x,y\in A,\ A\text{ is not an AP}\}
\le \sum_{z\in X}w(g_z).
$$

For gaps $m=1$ or $m$ a prime power this gives $|X|$ with an actual
injection. More generally the same holds whenever every $g_z$ is one
or a prime power. The [pair bound](pair-degree.md) still gives
$|V|-2$ even when the displayed sum is larger. Neither result requires
a bound on the lengths of intersections.

## Proof

Restrict to the members containing $x,y$. One may adjoin $Q$ to this
subfamily as a virtual AP row if it is absent. Each trace contains $x,y$,
so is a nonempty AP by hypothesis. This operation is local to the fixed
pair. Adding $Q$ to the entire family could introduce empty intersections.

For each non-AP row $A$ having a point lying in no other row of this
enlarged subfamily, assign such a point. It must lie outside $Q$,
and no other row can use it.

For each remaining non-AP row $A$ let $d_A$ be the step of its AP
trace on $Q$. This trace has at least two points and $d_A\mid m$.
Every point $t\in A$ lies on the same step-$d_A$ grid as $x$.
This is immediate for $t\in Q$. Otherwise there is a second row
through $x,y,t$. Its intersection with $A$ is an AP of step $e$
dividing $m$ and $|t-x|$. It contains $x+e\in [x,y]\subseteq Q$.
Hence $d_A\mid e$ and in particular $d_A\mid(t-x)$.

The row is not an AP. A step-$d_A$ grid point is therefore missing
between its extremes. No such gap lies between the extremes of its trace
on $Q$. Choose an extreme $z$ beyond a gap on that side of $[x,y]$
and assign $A$ to $z$. Necessarily $z\in X$ and $d_A\mid g_z$.

Suppose two remaining rows $A,B$ assigned to the same $z$ have
$d_A\mid d_B$. Both contain $x$, $x+d_B$ and $z$. Their AP
intersection has step dividing $d_B$ and contains $y$ as well.
It therefore fills the step-$d_B$ grid between the extremes of
$\{x,y,z\}$, contradicting the chosen gap in $B$. Exchanging the
rows excludes the reverse divisibility too. The assigned steps at
$z$ are thus pairwise incomparable divisors of $g_z$. This proves
the assertion, including the case $X=\varnothing$.

## Sharpness and the limits of the method

**One exterior point.** Let $m\ge2$ and let $\omega(m)$ count the
distinct prime divisors of $m$. Put $Q=[0,m]\cap\mathbb Z$, take
$x=0,y=m$, and let $V=Q\cup\{2m\}$. In this case the exact maximum
number of non-AP members through $0,m$ is $\omega(m)$.

Indeed any such member is
$A_d=\{0,d,2d,\ldots,m\}\cup\{2m\}$ for a proper divisor $d$ of $m$.
Two of them meet in an AP exactly when $\operatorname{lcm}(d,e)=m$,
since the last gap in their intersection is $m$. Equivalently $m/d$
and $m/e$ are coprime. There are at most $\omega(m)$ pairwise coprime
divisors greater than one. Take $d=m/p$ for each prime $p\mid m$
to attain the bound. Include $Q$ as a member and, if an empty total
intersection is desired, include the two pairs $\{0,2m\},\{m,2m\}$.
Their intersections with $Q$ are singletons and their mutual
intersection is $\{2m\}$. They leave the count unchanged.

This is sharp for the width bound whenever $w(m)=\omega(m)$,
including $m$ prime or a product of two distinct primes. For $m=6$
the two rows $\{0,3,6,12\}$ and $\{0,2,4,6,12\}$ require the same
sole exterior point. Thus a universal injection to $X$ is false.
For other $m$ the sum of widths need not be optimal. For example
$w(210)\ge6>4=\omega(210)$.

**Local multiplicity with more exterior points.** For any $m$
with $w(m)\ge2$, take an antichain $D$ of size $w(m)$ and
$V=[0,2m]\cap\mathbb Z$. Use the same $Q,x,y$ as above. Write
$[a,b]_d$ for the points $a,a+d,\ldots,b$ with $d\mid b-a$.
For each $d\in D$ include

$$
A_d=[0,m]_d\ \cup\
\bigcup_{e\in D\setminus\{d\}}[m,2m]_{\operatorname{lcm}(d,e)}.
$$

Also include $Q$. Each $A_d$ is missing $m+d$ since every indicated
least common multiple exceeds $d$, whereas $2m$ is present.
For $d\ne e$ the intersection is exactly
$[0,2m]_{\operatorname{lcm}(d,e)}$. Containment in that grid follows
from the individual steps, and the formula supplies all its points.
All points of $A_d$ are shared, its two parts being covered by $Q$
and the other rows. The extreme beyond the gap in the proof is $2m$
for every $A_d$. Thus all $w(m)$ step labels can occur at one point
under the extreme-point rule. This is a local sharpness statement,
not a lower bound for all possible assignment rules when there are
several exterior points.

## Combining with a single hitting set

For $c\in Q$ and $B\subseteq Q\setminus\{c\}$, let $\mathcal N$
consist of the non-AP members containing $c$ and meeting $B$.
Partition these members by the first point $b$ of $B$ they contain,
in any fixed order. The proposition gives

$$
|\mathcal N|\le
\sum_{b\in B}\sum_{z\in X}
w\bigl(\gcd(|b-c|,|z-c|)\bigr).
$$

When all gaps $|b-c|$ are one or prime powers the bound is
$|B||X|$. In this case the assignments are distinct unordered pairs
$\{b,z\}$ meeting both $Q$ and its complement. They are disjoint from
any pair resources wholly inside $Q$ or wholly outside it. A singleton
$B=\{b\}$ gives the fixed-pair claim, and the count applies to all
non-AP members through $c$ when $B$ is a member avoiding $c$.
The argument does not automatically separate the assigned pairs
from pairs used by APs crossing the boundary of $Q$.

## A second count for consecutive points

For each sign $\sigma=\pm1$ write
$B_\sigma=\{j>0:c+\sigma j\in B\}$ and
$\widehat B_\sigma=\{d>0:d\mid j\text{ for some }j\in B_\sigma\}$.
Then also

$$
|\mathcal N|\le
|X|\,\bigl(|\widehat B_+|+|\widehat B_-|\bigr).
$$

To see this, choose a hit $c+\sigma j$ in a row $A$ and put
$d=\operatorname{step}(A\cap Q)$. Then $d\mid j$, and $c,c+\sigma d$
are consecutive in $A$, since $Q$ is an interval. This pair admits
a private third point $z\in X$, as in the
[private-triple argument](LONG.md#private-triples).
Indeed if for every third point the smallest AP spanning the three
points were contained in $A$, each such AP would have step $d$.
A proper divisor would fill a point between the consecutive pair.
The union of the filled grids through the pair would make $A$ an AP.
Thus some spanning AP is missing a point. Such a failure cannot
occur inside the trace $A\cap Q$. No second member can contain the
three points, since its AP intersection with $A$ would have to contain
that smallest spanning AP. Charge $A$ to $\{c+\sigma d,z\}$.

In particular the bound is $|B||X|$ when the two offset sets are
closed under taking divisors, for example $B=[c+1,c+t]\cap\mathbb Z$.
In this version the emitted pair cannot occur in any other row
through $c$, including a rooted AP. This last privacy assertion
does not follow from the antichain assignment alone.
