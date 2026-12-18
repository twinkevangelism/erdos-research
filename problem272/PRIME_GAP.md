# Two transversal pairs with a prime gap

**Claim for review.** Let $n\ge12$ and let $\mathcal F$ consist of distinct
subsets of $[n]$ with empty total intersection. Every two distinct members
must meet in a nonempty arithmetic progression (AP), allowing one or two
terms. Suppose $\{c,x\}$ and $\{c,y\}$ meet every member, where $y-x=p$
is prime. Then

$$
|\mathcal F|\le H(n)=1+\binom n2.
$$

In particular two two-element members with this gap suffice. The same
conclusion holds if the gcd of the differences of **all** transversal
leaves through $c$ is prime. Indeed, with at least two members missing
$c$, any two of them meet in step one or $p$. Their intersection contains
the least leaf and that leaf plus $p$, so these too are transversal leaves.
With just one such member use [INTERVAL.md](INTERVAL.md).

This extends [INTERVAL.md](INTERVAL.md) and [LATTICE.md](LATTICE.md) to
mixed steps $1,p$. We count all pairs of the ground set. In particular
we do not claim a pair-shadow bound in the mixed case.

## Members avoiding the centre

Translate $c$ to zero on $[-A,B]$. We can assume at least two members,
so no member is a singleton. Call the members through zero rooted and
the others avoiders. Every avoider contains $x,y$. Call it dense if
it contains $[x,y]$, sparse otherwise. A dense-dense intersection is
an interval. Every intersection involving a sparse avoider and any
different avoider has step $p$. Thus if there are fewer than two dense
avoiders, use the lattice theorem. Otherwise reflect if necessary and
rename the endpoints to have $0<x<y$.

Let $I$ be the interval avoiders and $J$ the step-$p$ AP avoiders.
Each other dense avoider has a point beyond a gap on one side of
$[x,y]$. This point belongs to no other dense avoider. Each other
sparse avoider has a point off the lattice $x+p\mathbb Z$ or beyond
a gap on that lattice. This point belongs to no other avoider at all.
Select one such point per remaining avoider to form $X$. All selections
are distinct, since a sparse selection is private even against the dense
rows. All are omitted by some avoider, as there are at least two dense
rows. In particular their central pairs cannot be members.

Use the fringe $S$ and reserved pairs $Q$ of [INTERVAL.md](INTERVAL.md)
for $I$ alone. If $I$ is empty take $S=Q=\varnothing$. Otherwise let
$a,L$ be the least and greatest left endpoints and $R,b$ the least
and greatest right endpoints. Thus $a\le L\le x<y\le R\le b$. Put

$$
S=[a,L-1]\cup[R+1,b].
$$

Let $Q$ consist of all pairs $a\le u<L$, $R<v\le b$ with an interval
avoider strictly inside $(u,v)$, meaning that all its points are there.
Every point of $S$ occurs in a dense interval and is missed by another,
so $S$ and $X$ are disjoint and their central pairs are free.
Each pair in $Q$ forbids the corresponding rooted triple by disjointness.

## Reserving one more class of pairs

Use $E=\varnothing$ if $J$ is empty. Otherwise take all pairs of
distinct points from the following set $W$.

* If $p\nmid x$, take all **nonzero multiples of $p$** in the ground set.
* If $p\mid x$, take all **positive points congruent to $1$ modulo $p$**.

In the case $J\ne\varnothing$ and $p\nmid x$, put $r=\min_{D\in J}\max D$.
If also $I\ne\varnothing$, take $U$ to be all consecutive pairs strictly above $r$ in the ground set,
plus $\{r+2,r+4\}$ if $p=2$ and $r+4\le B$. In all other cases let
$U=\varnothing$. Every pair in $U$ has gcd one, since $r$ is odd when
$p=2$ in this case. Thus $U$ misses $E$, and it misses $Q$ since
$r\ge y$. A member of $J$ ending at $r$ misses both endpoints.

All pairs in $E\cup U$ forbid their rooted triples by disjointness.
Every rooted non-AP $T$ of size at least four has a defective pair
outside $E\cup U$. When $U$ is nonempty we can further require the pair
to contain a nearest nonzero point $t$ of $T$, taking the negative
point in a tie. Here a pair of nonzero points in $T$ is
defective if the smallest AP spanning the pair and zero is not contained
in $T$. Such a pair is private among rooted members by the AP intersection
condition, and cannot form an AP with zero.

For $p\nmid x$ with $J$ nonempty, first suppose $t$ is a multiple of
$p$ or $t>r$. Choose $z$ in the intersection with a member of $J$
ending at $r$. Then $z\le r$ and $p\nmid z$, so the pair $t,z$ is
outside $E\cup U$. If its hull is filled then its step is $|t|$ by
minimality, hence $t\mid z$. This rules out $p\mid t$. If $t>r$,
we must have $z<0$ and the hull includes $-t$, contrary to the tie rule.
In every other case here no pair incident to $t$ is in $E\cup U$, so
use [the nearest-point argument](STAR.md) directly. This also covers
$J=\varnothing$.

If $p\mid x$ with $J$ nonempty, it suffices to obtain **some** defect
outside $E$, without requiring incidence to $t$. Suppose all defects
are in $E$. Necessarily $t\in W$ by the nearest-point argument.
Choose $z$ in the intersection of $T$ with any member of $J$. Then
$z\notin W$, so the hull of $0,t,z$ is filled, forcing $t\mid z$.
Here $z$ is a positive
multiple of $p$, as the step-$p$ row avoids zero and contains $x>0$.
Since $p\nmid t$, we get $pt\in T$. For every $v\in T\cap W$ the
hull of $0,pt,v$ is filled, and its step is
$\gcd(pt,v)=\gcd(t,v)$ since $p$ is prime. This hull contains the
hull of $0,t,v$. Thus all hulls with $t$ are again filled, impossible.

For each rooted non-AP of size at least four use a defective pair outside
$Q\cup E\cup U$ if possible. Count the exceptions by $z_0$. In each
exception, take a shortest-gap defect $u<v$ outside $E\cup U$, requiring
incidence to $t$ only when $U$ is nonempty. It belongs to $Q$.
The rooted member has an interior point between $u,v$ because it meets
the interval strictly inside. If $[u,v]$ were itself an interval avoider,
the trace on it would be an AP with at least three terms. Neither its
first nor last adjacent pair could be in $E$, since this would force
the entire positive trace into the same residue class, giving
$\{u,v\}\in E$. If $U$ is nonempty then $u=t$, since both endpoints
are positive. The first adjacent pair is outside $U$ as $u<x\le r$,
so is nondefective by minimality among defects incident to $t$. Its
hull starts at zero with step $t$ by minimality of $|t|$. Its second
endpoint must therefore be $2t$, since the trace includes all points
of $T$ between its endpoints. This makes the whole trace a step-$t$
AP, contradicting the defect. If $U$ is empty, both adjacent end pairs
are nondefective by
minimality. If the trace step is $s$, the two hulls with zero have
the same step $\gcd(u,s)$ dividing $\gcd(u,v)$. Together they contain
the entire hull of $0,u,v$, impossible.

Consequently $[u,v]$ is a missing interval. These assignments are
injective by privacy. The endpoint-sum argument of the interval theorem
now gives

$$
|I|+z_0\le |S|+|Q|+1. \tag{1}
$$

Indeed within each sum, all actual or assigned intervals except possibly
the smallest actual one have endpoints in $Q$. For larger actual
intervals the smallest actual one lies strictly inside. Assigned
intervals have this property of their endpoints by construction. There
are at most $|S|+1$ sums.

## Counting the sparse APs

If $J$ is nonempty and $p\mid x$, write $w=\lfloor B/p\rfloor\ge2$.
Each member of $J$ is an interval on the $w$ positive multiples of $p$
containing two consecutive positions. Thus $|J|\le\lfloor w^2/4\rfloor$
by multiplying the numbers of choices for each endpoint. At least $w$
points belong to $W$, including $x+1$. Choose $w$ of them including
that point. The pairs in $Q$ on this selection go between disjoint
left and right parts excluding $x+1$. Hence

$$
|E\setminus Q|\ge\binom w2-\lfloor(w-1)^2/4\rfloor
=\lfloor w^2/4\rfloor\ge |J|.
$$

If $J$ is nonempty and $p\nmid x$, put

$$
a'=\lfloor A/p\rfloor,\quad k=\lfloor x/p\rfloor,\quad
m=a'+k,\quad N=a'+\lfloor B/p\rfloor,\quad q=\lfloor(B-r)/p\rfloor .
$$

We may assume $\{x,y\}$ absent, by the
[three-transversal theorem](overlap/TRIANGLE.md) if it is present.
Each of the $p-1$ points strictly between $x,y$ belongs to every
dense row and no sparse AP. They are outside $X\cup S$ and their
central pairs are free.
When $I$ is empty, the sparse lattice has at most $N+2$ points, so
$|J|\le\lfloor(N+2)^2/4\rfloor-1\le\binom N2+p-1$.
The second inequality holds for $p\ge3$ by completing the square
and for $p=2$ since $n\ge12$ implies $N\ge5$. Here $Q$ is empty,
so this suffices.

Now let $I$ be nonempty.
There are at most $m+2$ possible left endpoints on the sparse lattice
through $x$ and $q+1$ right endpoints from $r$ onwards. Hence
$|J|\le(m+2)(q+1)-[r=y]$, with brackets denoting indicators.
There are $k$ positive multiples of $p$ below $x$ and $N-m-1$ above
$y$, giving

$$
|E\setminus Q|\ge\binom N2-k(N-m-1)
\ge\binom{m+1}2+a'q+\binom{q+1}2+[r>y].
$$

Indeed $N\ge m+1+q$ with at least one more when $r>y$. The last bound
substitutes this minimum, and every further unit adds at least $a'+q+1$.
Subtracting,

$$
|J|-|E\setminus Q|\le
2q+1-\frac{(m-q)(m-q-1)}2-a'q.
$$

The $p-1$ central pairs suffice for $q=0$. Otherwise $U$ supplies at least $pq-1$
consecutive pairs. This suffices together with the central pairs if
$p\ge3$. When $p=2$ and $q\ge2$ the extra gap-two pair supplies the
last unit. For $p=2$ and $q=1$, a shortfall requires $m=1$ or $2$,
$a'=0$ and $N=m+2$, since increasing $N$ even once adds at least
two before the indicator correction. Then $N\le4$ and $n\le2N+3\le11$,
excluded.

## Rooted APs of size at least four

We use the step accounting of [INTERVAL.md](INTERVAL.md). At step $d$
write $d[-i,j]$ as a cell $(i,j)$, with $i,j\ge0$, $i+j\ge3$.
Let $l,M$ be the attained maxima of $i,j$. In units of $d$ a primitive
pair has coprime absolute coordinates, so its original gcd is $d$.
Every covered primitive pair can pay for a cell except for reservations
and possibly the three good pairs
$\{-2,-1\},\{-1,1\},\{1,2\}$ that form APs with zero. Indeed covered
bad pairs forbid their rooted triples, and no pair covered by a rooted
AP can be a defect in another rooted member. We only count resources,
without requiring an assignment inside each individual cell.

If $J$ is nonempty and $p\nmid x$, no active step is divisible by $p$,
since every rooted AP must meet a member of $J$. Thus $E$ never costs
a primitive pair in this case.

First suppose $I$ is empty and either $J$ is empty or $p\nmid x$.
Here $Q=U=\varnothing$. The [starred count](STAR.md) bounds cells by
covered primitive bad pairs up to a deficit of one at each step with
$l,M\ge2$. Use the negative good pair $\{-2d,-d\}$ whenever some
dense avoider misses it. Every negative point belongs to at most one
dense avoider. Thus this works unless there are just two dense rows
and each contains a different endpoint. For such remaining steps draw
the edges $\{-2d,-d\}$, which form a forest of doubling paths.
If there are $k>0$ edges, there are at least $k+1$ vertices. Their
central pairs are free, as each vertex is missed by one dense row.
No sparse selection in $X$ can be such a vertex, since it occurs in
a dense row. At most two central pairs are already assigned to dense
selections. Thus at worst one cell remains unpaid, and in this case
$I$ is empty and $z_0=0$, leaving the full unit in (1) unused.

### Rectangles when there is a positive AP avoider

In all remaining cases there is a positive AP avoider, so every cell
has $j\ge1$ and the negative good pair is available whenever $l\ge2$.
Let $h=\lfloor(L-1)/d\rfloor$ if $I$ is nonempty, and $h=0$ otherwise.
Every cell has $j\ge h+1$ by meeting an interval starting at $L$
when present.

* **Case E.** If $J$ is nonempty, $p\mid x$ and $p\nmid d$, each cell
  has $j\ge p$ to hit a positive multiple of $p$ in a member of $J$.
  Increase $h$ to $\max(h,1)$. The opposite good pair $\{-d,d\}$
  also misses that avoider. Thus only $\{1,2\}$ must be excluded from
  the primitive pairs before reservations.
* **Case U.** In all other cases $E$ costs no primitive pair. This
  includes $p\mid d$ in the aligned case, since all coordinates are
  then multiples of $p$. Before reservations exclude $\{-1,1\}$ if
  $l\ge1$ and $\{1,2\}$ if $M\ge2$.

Complete the rectangle $0\le i\le l$, $h+1\le j\le M$, $i+j\ge3$.
This only increases or preserves the deficit. The attained maxima
already cover the one-sided pairs. A cell attaining $l$ covers every
mixed pair with positive endpoint at most $h+1$. Thus each newly
covered mixed pair $-i,j$ has $j>h+1$ and maps injectively to the
added cell $(i,j)$.

Put $y'=M-h$, $t=l+M$ and let $C$ be the number of primitive pairs
on $[-l,M]\setminus\{0\}$. In the completed rectangle all are covered.
Let $D$ be its cell count. For $Q$ count all primitive pairs
$1\le i\le h<j\le M$ with $j-i\ge2$, writing $Q'$ for their number.
This suffices since a rooted AP covering a pair in $Q$ must meet an
interval avoider strictly between the two endpoints.

In case E the scaled points of $W$ lie in a single nonzero residue
modulo $p$. Crossing pairs from $E$ are included in $Q'$ since their
gap is at least two. Within the two blocks of lengths $h,y'$ use
the following upper bounds $E'$ for the remaining pairs.

* For $p=2$ count all pairs of odds separately inside each block.
* For $p\ge3$ each block of length $s$ gives at most
  $\binom{\lceil s/3\rceil}2$ pairs.

In case U only $d=1$ can incur a cost for $U$. Then $r\ge y\ge h+3$
when $U$ is nonempty. The number of covered consecutive pairs strictly
above $r$ is at most $\max(0,y'-4)$. An extra gap-two pair requires
$y'\ge7$. Thus put $U'=\max(0,y'-4)+[y'\ge7]$.

For $3\le t\le100$, [check_prime_gap.py](check_prime_gap.py) enumerates
all $l,M,h$ with $M\ge1$ and $0\le h<M$, testing case E when $h\ge1$.
It verifies

$$
\begin{aligned}
 D+Q'+E'&\le C-1 &&\text{in case E},\\
 D+Q'+U'&\le C-[l\ge1]-[M\ge2] &&\text{in case U}.
\end{aligned}
$$

### Larger rectangles

Both $E'$ and $U'$ are at most $(h^2+y'^2)/8$. For $E'$ this follows
by bounding each block's count by $\binom{\lceil s/2\rceil}2\le s^2/8$.
For $Q'$ remove at least the even-even pairs. Thus

$$
Q'\le hy'-\lfloor h/2\rfloor\lfloor y'/2\rfloor
\le 3hy'/4+(h+y')/4.
$$

With $X'=l+h$ and $t=X'+y'$, use $D\le(l+1)y'$ to bound either
left side by

$$
X'y'+y'^2/8+(h^2-2hy')/8+5t/4
\le 2t^2/7+5t/4.
$$

The quadratic in $h$ is convex on $[0,X']$. At zero its quadratic
contribution together with the first two terms is
$ty'-7y'^2/8\le2t^2/7$. At $X'$ it is
$t^2/8+X'y'/2\le t^2/4$.

For the lower bound on $C$, subtract nonprimitive pairs using prime
divisors as in [STAR.md](STAR.md). For each odd prime $s$ add back
pairs divisible by $2s$, since the prime two and $s$ both counted
them. Even when several odd primes divide both points, the original
subtractions still leave at least one subtraction for such a pair.
There are at least $\max(0,\lfloor t/(2s)\rfloor-1)$ nonzero multiples
of $2s$. Hence

$$
C\ge\binom t2-\sum_{s\le t}\binom{\lfloor t/s\rfloor}2
+\sum_{2<s\le t}\binom{\max(0,\lfloor t/(2s)\rfloor-1)}2 ,
$$

where both sums are over primes. The checker verifies this lower bound
is at least $2t^2/7+5t/4+2$ for $101\le t\le400$.

For $t>400$ the first two terms are at least
$0.27t^2+0.25t$ by the bounds $\sum_s s^{-2}<0.46$ and
$\sum_{s\le29}s^{-1}>1.5$ in the starred proof. Keep only the addbacks
for $3,5,7$, each at least $t^2/(8s^2)-5t/(4s)$. This gives

$$
C\ge 0.291t^2-0.60t>2t^2/7+5t/4+2,
$$

the last margin positive at $400$ and increasing thereafter.

## Conclusion and reproduction

Rooted pairs use themselves, and rooted triples use their two nonzero
points. All other rooted members have now been counted outside the
reserved resources, except for $z_0$ missing-interval assignments and
the possible unit loss when $I$ is empty. The central omissions for
$X$ pay its rows, (1) pays for $I$ and $z_0$ with at most one unit
of excess, and the sparse count pays for $J$ using $E\setminus Q$,
$U$ and the stated interior central pairs. When $I$ is empty the
possible unit loss replaces the excess in (1). Thus all members cost
at most $\binom n2+1$.

Run **python3 -OB problem272/check_prime_gap.py** from the repository
root. The run checked 338,345 cuts across the two cases, with 17 tight
inequalities, followed by the sieve for 101 through 400. This written
argument also uses the interval, lattice and three-transversal results
linked above. The finite inequalities alone do not prove the theorem.

The deterministic Python check took about 3 seconds on one thread.
See also the [chain extension](ALIGNED_CHAIN.md) and its
[one unaligned step supplement](ONE_UNALIGNED.md).
