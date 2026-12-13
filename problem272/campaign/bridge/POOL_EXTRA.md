# Optional refinement for off-grid exterior points

This note supplements [POOLPLUS.md](POOLPLUS.md). The function
**extra(a,e)** in [pool_extra.py](pool_extra.py) keeps the aligned
contribution and all earlier lower bounds. It can replace **better**
where the extra work is useful. Neither the baseline table nor the
baseline proof depends on this refinement.

Use the same normalized core $0,\ldots,a-1$ and let $R$ be the number of
off-grid points. Write $H$ for the number of those with reduced
denominator two. We count filled pairs of core sites through one off-grid
point $x$ and then sum over points. The resulting upper bounds are
subtracted from $R\binom a2$.

## Candidate step sizes

For $x$ of reduced denominator $q$, group completed hulls by their step
$r/q$ in lowest terms, as in POOLPLUS. The integer sites on this
progression are spaced $r$ apart and between consecutive ones there are
$q-1$ off-grid points. Thus $q\le R+1$. The filled pairs through $x$
are bounded in number by

$$
 \sum_{\substack{1\le r<a\\(r,q)=1}}
 \binom{1+\min(\lfloor(a-1)/r\rfloor,\lfloor R/(q-1)\rfloor)}2 .
$$

For $q=2$ only half-integers occur off-grid in this progression, so
replace $R$ by $H$ in this bound.

For odd $q\ge3$ the progression has no half-integers. Applying the
nearest-distance argument of POOLPLUS to those $R-H$ possible points
gives the additional per-point upper bound

$$
 \sum_{j=1}^{R-H-1}2\binom{1+\lfloor(j+1)/2\rfloor}2 .
$$

For even $q\ge4$ there is at most one class at each nearest distance,
since $r$ must be odd and the distance is $r/q$ or $2r/q$. Use all
$R$ off-grid points but at least three per gap between integers. This
gives the additional bound

$$
 \sum_{j=1}^{R-1}\binom{1+\lfloor(j+1)/3\rfloor}2 .
$$

## Charging the half-integers together

The total number of core pairs having a marked half-integer midpoint
is at most the sum of the $H$ largest entries (or all entries, if
fewer) among $\min(j+1,a-1-j)$ for $0\le j<a-1$. These entries count
the pairs about each possible half-integer center $j+1/2$.

For the other pairs fix an odd numerator $r$. Group the $H$
half-integers into maximal runs of spacing $r$, by joining two whenever
their difference is $r$. For a run of $L$ sites the only possible core
sites for a completed hull of step $r/2$ through a point of the run
are the $L+1$ interleaved integer positions including the ends. If all
are in the core there is a midpoint pair to omit for every site. If
fewer are present the same bound holds. Thus this run accounts for at
most $L(\binom{L+1}{2}-1)=L(L-1)(L+2)/2$ nonmidpoint pairs.

Distribute this upper bound equally among the $L-1$ neighboring pairs
in the run, taking zero for a singleton. A neighboring pair with rank
gap $d$ in the sorted list of all $H$ half-integers has
$L\le H-d+1$. Indeed the $d-1$ points strictly between it do not
belong to this run. The same pair can be neighbors for only one $r$.
Since $r$ is odd, the two integer parts have opposite parities.
The charge to this pair is at most
$w_d/2=(H-d+1)(H-d+3)/2$.

For this weight, alternating parities maximize the weighted number of
opposite-parity pairs. Extend the weights to $w_H=3$ and $w_d=0$ for
$d>H$. Their second differences are nonnegative, so

$$
 w_d=\sum_{m>d}(m-d)(w_{m-1}-2w_m+w_{m+1}).
$$

For a fixed $m$, the weight $\max(0,m-d)$ is the number of integer
intervals with $m$ consecutive indices containing both indices, allowing
the intervals to extend beyond the list. Within each such interval
clipped to the list, the opposite-parity count is the product of the
two color counts. Balancing those counts maximizes the product, and
alternation does so on every interval. Thus the total nonmidpoint
allowance is at most

$$
 \left\lfloor \frac12\sum_{\substack{1\le d<H\\d\ {\rm odd}}}
 (H-d)(H-d+1)(H-d+3)\right\rfloor .
$$

Add the midpoint allowance. For given $R,H$ take the smaller half-integer
bound and use the larger of the odd and even nonhalf bounds on each
remaining point. Maximize over $0\le H\le R$ before subtracting.

## Direct control

The one-process command **python -OB pool_extra.py** reuses the direct
subset control through order 12. All 2,018 non-AP translation
representatives passed. The 1,485 entries sum to 13,467,379. For a
21-point member of defect six the local bound rises from 288 to 434,
before taking the maximum with the two baseline inequalities.
