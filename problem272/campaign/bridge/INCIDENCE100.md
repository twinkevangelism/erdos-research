# Incidence bounds for the first cut at order 100

These are separate written estimates for review. They do not by themselves exclude a parameter pair. Throughout, the family consists of distinct subsets of $[n]$ whose distinct members meet in nonempty arithmetic progressions (APs). Let $m$ be as in [BRIDGE.md](BRIDGE.md). Every point is missed by some member of size at most $m$. In particular, at $n=100$ the present branch has $m\le8$.

## Paying more for a fixed pair when a mark is used

Fix a bucket of non-AP members containing $x,y$ on an allowed ground set $U$ of $w$ points. For a row $S$ let $p_S$ count points $z$ of $S$ for which the shortest AP containing $x,y,z$ is not contained in $S$. Use only $z\ne x,y$. Then

$$
 \sum_S\max(1,p_S)\le w-2.
$$

Indeed each such $z$ is private to $S$ within the bucket. Give every row with any private points all of its private points. Apply the [pair-degree theorem](../../pair-degree.md) to the remaining rows after deleting the assigned points, none of which occur in a remaining row. This also proves the same statement with $p_S$ equal to the full number of private points.

Suppose $S=P\cup\{x\}$ with $P$ a longest AP in $S$ of length $a\ge6$ and $y\in P$. Then $p_S\ge2$. Normalize $P$ to $0,\ldots,a-1$ by an affine map. If $x$ is not an integer, a filled triple through $x,y,z$ can use no off-grid point other than $x$. The step of its hull has denominator equal to the reduced denominator of $x$, since the step is the gcd of the integer-scaled differences divided by that denominator, with coprime numerator. Hence a filled triple must have denominator two and $x$ precisely the midpoint of $y,z$. At most one $z$ is possible.

Otherwise reflect to write $x=-g$ with $g\ge2$, since $g=1$ extends the longest AP. Each $z\in P\setminus\{y\}$ with $\gcd(y+g,z+g)<g$ gives an unfilled triple. The hull would otherwise require a point strictly between $-g$ and zero. If $y$ is interior, use its two neighbors. If $y$ is an endpoint and $g\ge3$, use offsets 1 and 2. At the near endpoint with $g=2$, use offsets 1 and 3. At the far endpoint with $g=2$, there are $\varphi(a+1)-1\ge3$ points whose distances to $x$ are coprime to $a+1$. The last inequality follows from the totient product formula since $a+1\ge7$.

Consequently any one-mark row of size at least seven that uses its mark as one of the selected anchors consumes at least **two** units of its ordered pair bucket. It would be unsound to impose this cost on every one-mark row. Both anchors could be in its AP.

## A pair already covered by several APs

Fix $x<y$ and write $g=y-x$. Let $W$ be the union of $\{x,y\}$ and all AP members containing this pair, including APs on different step grids. For the same bucket as above and a positive cap $k$, write $e(S)$ for the difference between $|S|$ and its longest AP length. Define

$$
 L(g)=\#\{d\mid g:\omega(d)\ge2\}
    +2\sum_{d\mid g}\omega(d),
$$

where $\omega$ counts distinct prime factors. Then

$$
 \sum_S \min(k,e(S))\le |U\setminus W|+kL(g).
$$

To see this, declare a point shared if it belongs to $W$ or to at least two rows in the bucket. Every shared point of a row lies in an AP intersection through the fixed pair, apart from the two fixed endpoints that need no witness. Each other point is private and charged once to $U\setminus W$. After removing private points, a row whose shared part is an AP needs no further charge. All other rows can be labeled exactly as in the two-label argument of the [pair theorem](../../pair-degree.md). Missing central labels are divisors of $g$ with at least two distinct prime factors. Extension labels are a divisor $d$, prime factor of $d$ and sign. The uniqueness arguments hold because any AP intersection between bucket rows consists entirely of shared points. Thus at most $L(g)$ rows need the additional charge $k$. A central label $d$ is unavailable whenever some AP member already contains the central grid of denominator $d$. It would complete that grid in the labeled row by an AP intersection.

For one fixed interval union the [interior-pair bound](INTERIOR_PAIR.md) can be sharper. The present estimate allows a union across different step classes. Use the minimum of valid bounds.

## Sharing the expensive double-mark allowance across steps

Select non-AP members with one mark outside their chosen longest core AP and total size at most $u$. Use the [pivot hypotheses](MARKS.md), with core length at least $a+1$, $a\ge3$. At each step $d$, choose any subfamily of selected rows with cores through a fixed pivot $t_d$. It may be empty. Let $F_d$ and $G_d$ be valid first and second slot bounds, respectively, so there are at most $F_d$ distinct labels and at most $G_d$ labels occurring twice at that pivot. The values in [DYADIC.md](DYADIC.md) work, including any interval restrictions in [FRINGE.md](FRINGE.md).

Call a repeated label regular if its two cores meet only at $t_d$. The two cores are then one-sided, one ending and the other beginning at $t_d$. The other repeated labels are at most $e_d=2[d\ \mathrm{even}]$, since a second common site forces a midpoint mark between consecutive core sites, as in DYADIC. Call a step heavy if it has strictly more than $u$ regular repeated labels.

**All heavy steps share one pivot.** Suppose $t_d<t_f$. Consider all left cores of the regular repeats at $d$ and all right cores of those at $f$. Their two unions are disjoint, and each consists of at most $u-1$ sites because the intervals in each union share their endpoint and line. If each group has more than $u$ regular labels, choose distinct labels $x,y$ from the respective groups, each outside the opposite union. There are at least two choices for each. The corresponding left and right rows cannot meet, a contradiction.

The total number of rows through a single point is bounded here for non-AP rows by

$$
 R=m(n-2)-\binom m2.
$$

Order the members of a size-at-most-$m$ witness avoiding that point and use the fixed-pair theorem with earlier partners forbidden. In particular $R\le756$ at order 100. Therefore, for any set of pivot branches, a bound on their combined population is

$$
 \sum_d \left(F_d+\min(G_d,u+e_d)\right)
 +\left\lfloor R/2\right\rfloor.
$$

Indeed the excess above the first sum occurs only on heavy steps and is at most the number of repeated labels there, at most half the number of rows on those steps. The rows use a fixed chosen core apiece, so there is no duplication of rows across steps. A sharper option is to choose a hypothetical subset of heavy steps and pay the minimum of $R$ and the sum of their full slot caps. The remaining steps use their light caps. Take the maximum over the permitted subsets.

This also gives a constraint on which steps can be heavy. Any member of size at most $u$ missing the common pivot must meet both unions of left and right cores at each heavy step. It cannot contain all the repeated labels. Hence for each such step $d$ there are hits at both $t_d-id$ and $t_d+jd$ for some $1\le i,j\le u-2$. In particular if $u\ge m$ the same avoiding witness works for every heavy step.

These bounds need to be applied only to actual pivot branches, keeping the whole-population alternatives and their residuals separate as in DYADIC. A discount on second slots must not be used twice. No numerical sweep or cutoff is asserted here.

## Size-sensitive shared part bound

This provides an alternative to the size-four estimate in **step100.py**. Let $D$ be the population of a bucket of non-AP rows on $U$ through $x,y$, each of size at least $v$. Within this bucket let $E_r$ count rows whose shared part, including $x,y$, contains at least $r$ sites. Here shared refers only to the non-AP bucket. Write $w=|U|$. Then

$$
 (v-2)D \le w-2+\sum_{r=3}^{v-1} E_r.
$$

Indeed each row pays for at least $v-2$ sites by using its private sites and $\min(v-2,|S_{\text{shared}}|-2)$ shared sites beyond the fixed pair. All private sites across the rows are distinct and avoid both endpoints. If a level $E_r$ is positive, the $w-2$ term can be reduced to $w-r$. The same count holds separately with any lower size threshold in place of $v$.

To bound $E_r$ let $C(T)$ be an upper bound on the number of bucket rows containing all of $T$, for example the least known pair cap on pairs inside $T$, and zero if $T$ leaves the ground set. For $r\ge3$ form the collection $\mathcal T_r$ of APs containing $x,y$ of step $g/j$ and length exactly $\max(r,j+1)$ for some $j\mid g$, where $g=y-x$. Then

$$
 E_r\le \sum_{T\in\mathcal T_r} C(T)
 +2\sum_{\substack{j\mid g\\j\le r-2}}\omega(j)
 +\#\{d\mid g:\omega(d)\ge2,\ \text{every proper divisor of }d\text{ is at most }r-2\}.
$$

Any shared part with an AP through the pair of length at least $r$ contains one of the indicated APs, by trimming the ends without crossing $x,y$. The remaining shared parts counted by $E_r$ are non-APs. Every denominator $j$ of a complete central grid in such a shared part has $j\le r-2$. Apply the same two-label uniqueness proof to the shared parts. The missing central label has all proper divisors complete, and the extension labels use a complete central grid. This gives the two surcharge terms. For $r=4$ the surcharge is at most two and for $r=5$ at most five. One may discard every AP in $\mathcal T_r$ strictly containing another AP in the collection. For $r=3$ this leaves only the two exterior one-step extensions and central grids of prime denominators.

For disjoint ordered buckets remove all the earlier forbidden sites when constructing $\mathcal T_r$. If the actual forbidden positions are not known, retaining them in this collection is conservative. One may cap each $E_r$ by any bound for a lower level. For any proposed integer population $D$, the right side may also use $\min(D,\text{bound on } E_r)$ at each level, since levels count actual rows.
