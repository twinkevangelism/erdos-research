# Erdős 272 with one point omitted

**Theorem.** For every integer $n\ge3$, the maximum is exactly
$H(n)=1+\binom n2$ under all three conditions below.

* The members are distinct subsets of $[n]=\{1,\ldots,n\}$. Every two distinct members meet in a nonempty arithmetic progression (AP). Singletons and pairs count as APs.
* The intersection of all members is empty.
* One member is $A=[n]\setminus\{x\}$ for some $x$.

For $n\ge15$, the upper bound holds even if the second condition is weakened to requiring every member to have size at least two.

This is a computer-assisted partial result. The programs below check bounded ranges using integer arithmetic, colouring and finite search. The proof for all sufficiently large $n$ is analytical. The upper bound has not been formalized in Lean. No priority claim is intended.

The condition on $A$ occurs in Albayrak's complement construction. Take $A$ and all pairs and triples through $x$. Two rooted members intersect in one or two points, as does each rooted member with $A$. Every point is omitted by some member, and the count is
$1+(n-1)+\binom{n-1}2=H(n)$. This proves sharpness for every possible $x$.

**Consequence for the unrestricted question.** Suppose $n\ge15$ and a family with no common point has size at least $H(n)+s$ for some $s>0$. For *each* point $x$, at least $s+1$ members have a non-AP trace after removing $x$. Indeed $A$ cannot already be a member. Every member has at least two points. Keep those with AP trace and add $A$. Their intersections with $A$ are nonempty APs, so the strengthened bound applies. In particular a potential nonstarred family tying Szabó's construction must have at least $1+\lfloor(n-1)/4\rfloor$ such witnesses at every $x$. This does not exclude such families.

## Traces and interval counting

Put $m=n-1$. The case $3\le n\le14$ is treated independently below. Henceforth assume $n\ge15$ and no member of size less than two. Every member other than $A$ has a nonempty AP trace $P$ on $A$. A member containing $x$ is called rooted and equals $\{x\}\cup P$. Other members are just their traces, apart from the possible exception $A$.

Call the unrooted interval members $\mathcal I$, including $A$ if it is an interval. Keep $A$ separately if $1<x<n$. The remaining unrooted members $\mathcal J$ are APs of step at least two. Every member of $\mathcal I$ is on the same side of $x$ because the intervals pairwise intersect. By reflection take that side to be the right. When there are no intervals, take $x<n$ by reflection if necessary.

If $\mathcal I$ is nonempty, define $L$ as the largest left endpoint and $R$ as the smallest right endpoint. Then $L\le R$. Choose an integer $p\in[L,R]$. Reserve the pairs
$$
 Q=\{\{u,v\}: x<u<v\le n,\ \exists I\in\mathcal I,\ I\subseteq [u+1,v-1]\}.
$$
Every such pair has $u<p<v$ and $v-u\ge3$. When there are no intervals, take $Q=\varnothing$ and $p=n$.

The total count of the rooted pairs, the intervals, and $A$ if separate, is at most
$$
 m+1+|Q|. \tag{1}
$$
In the nonempty case write $a,b$ for the least left endpoint and greatest right endpoint. All intervals are grouped by the sum of their endpoints. Within each group, every interval except the smallest strictly surrounds a smaller one, so its endpoint pair belongs to $Q$. There are at most $(L-a)+(b-R)+1$ groups. Each rooted pair must meet all intervals, so there are at most $R-L+1$ rooted pairs. The sum is at most $b-a+2+|Q|$. When $A$ is separate, $b-a+1\le n-x\le m-1$, which leaves room for $A$. Without intervals the count is immediate. This is the endpoint-sum argument from [Bie's sharper near-star proof](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/SharperNearStar.md).

## Charging rooted members to pairs of the trace

A pair consecutive in $P$ cannot be in $Q$, since $P$ must meet every interval in $\mathcal I$. If $\mathcal J$ is nonempty, fix a shortest member $J\in\mathcal J$ and put $k=|J|$. Every trace meets $J$. We will charge as many rooted members as possible to pairs touching $J$, outside $Q$.

* A rooted triple uses its own trace pair.
* For a rooted non-AP of size at least four, choose consecutive terms $u,v$ in $P$ that touch $J$ if specified. Unless $x$ is exactly their midpoint, this pair is private among rooted members. Indeed any AP in the member through $x,u,v$ must have step $v-u$. A smaller step forces an extra trace term between them, except if the sole additional term is $x$ at their midpoint. With step $v-u$, the point $x$ must extend $P$ by one step, contradicting the non-AP assumption. Another rooted member using both terms would give just such an AP by intersection.

  If the only available consecutive pair touching $J$ has midpoint $x$, the endpoint in $J$ must be an extreme of $P$, since $|P|\ge3$. Up to changing signs, the trace starts at offsets $-d,d,3d$ from $x$, with $-d$ in $J$. Use the pair with offsets $-d,3d$. It is outside $Q$ because it straddles $x$. It is private because every AP containing the offsets $-d,0,3d$ must also contain $2d$, which is absent. If $J$ was not specified we can choose any consecutive pair other than the midpoint pair.
* For a rooted AP of size at least four, both it and its trace are APs, so $x$ is an endpoint. Removing an interior point would give unequal gaps. For a sign $\sigma=\pm1$ and a positive step $d$, the trace has the form
  $P=\{x+\sigma i d:1\le i\le j\}$ with $j\ge3$.
  If there is no $J$, use the last consecutive pair. Its two absolute offsets from $x$ have gcd $d$, and the sign and the larger offset determine the row. The triple with $x$ is not an AP since $j\ge3$, so this pair is unavailable for any rooted triple. Privacy excludes overlap with the preceding case.

If $\mathcal J$ is empty, the remaining rows thus use at most $\binom m2-|Q|$ pairs. Together with (1) this proves the bound.

Suppose now that $J$ is specified. We need to count the last class more carefully. On each signed step $(\sigma,d)$ let $t$ be the first positive index hitting $J$, if any. An attained maximum trace length $j$ on the step permits at most $j-\max(3,t)+1$ rooted APs. Under that longest trace we can use all index pairs
$$
 1\le i<h\le j,\qquad h\ge3,\qquad \gcd(i,h)=1
$$
whose images touch $J$, except that on the positive side we discard those with $h>i+1$ and $x+id<p<x+hd$. The consecutive pairs need no such discard. All retained pairs avoid $Q$. The triple through $x$ is not an AP because $h=2i$ is impossible for these coprime indices. Thus no rooted triple can claim the pair, by intersection with the longest member. Privacy excludes non-AP charges, and the gcd and sign prevent any collision across steps. This counts resources on a step collectively, without requiring each individual member to contain an assigned pair.

Let $B_j$ count these retained pairs. Put
$$
 D_{\sigma,d}=\max\left(\{0\}\cup
 \{j-\max(3,t)+1-B_j:\max(3,t)\le j,\ x+\sigma j d\in[n]\}\right),
 \qquad D=\sum_{\sigma,d}D_{\sigma,d}.
$$
A step with no hit contributes zero. The definition takes the worst case over every possible maximum length.

Write $T$ for any upper bound on $|\mathcal J|$ and $b=m-k$. Of the $\binom b2$ pairs disjoint from $J$, at most $lr$ are in $Q$, where $l,r$ count the points of $A\setminus J$ in $(x,p)$ and $(p,n]$, respectively. If both $p-1,p+1$ occur in these two ranges outside $J$, subtract one from $lr$, since that pair cannot surround an interval of length at least two. Denote the corrected product by $U$. Then (1) and the charges give the sufficient test
$$
                  T+D\ \le\ \binom b2-U. \tag{2}
$$
Indeed rooted members of size at least three use only pairs outside $Q$ that touch $J$, up to the extra cost $D$. This leaves all pairs outside $Q$ disjoint from $J$ to cover $T+D$. In particular the right side is at least $\lfloor(b-1)^2/4\rfloor$ since $l+r\le b$.
## The arithmetic bound

At a fixed step $d\ge2$ all members of $\mathcal J$ of that step lie in the same residue class and have a common term. Indeed they pairwise intersect, and on that lattice they are ordinary intervals. They also belong to a single run after deleting $x$. In a run of length $w$, the number of intervals of length at least $k$ through a point is maximized at a median. Write $f(t)=\max(t,0)(\max(t,0)+1)/2$. The maximum is
$$
 C(w,k)=f(w-k+1)-f(\lfloor w/2\rfloor-k+1)-f(\lfloor(w-1)/2\rfloor-k+1).
$$
This subtracts intervals wholly on either side. The two sides have fixed total length and their excluded count is smallest when their lengths differ by at most one, by convexity. Thus, with $w_d=1+\lfloor m/d\rfloor$, we can use
$$
 T=\sum_{2\le d\le m/(k-1)} C(w_d,k),\qquad
 D\le E(m)=\sum_{d\ge1}\max(0,\lfloor m/d\rfloor-2).
$$
For the second inequality, add the numbers of possible lengths on opposite sides, using superadditivity of each summand in the side length.

### All orders from 5000 onward

We have $D\le n(1+\log n)$ and $C(w_d,k)\le (n/d+2)^2/4$. Thus $T$ is bounded by the sum of $n^2/(4d^2)$ over the possible steps plus at most $n\log n+n$. Also $\lfloor(b-1)^2/4\rfloor\ge(n-k)^2/4-n$. For the first four rows of the table, the middle column bounds the sum of the leading terms divided by $n^2$. The last column bounds $(n-k)^2/(4n^2)$ from below.

| Range | Upper coefficient | Lower coefficient |
| --- | ---: | ---: |
| $k\le n/8$ | $1/6$ | $49/256$ |
| $n/8<k\le n/4$ | $\sum_{d=2}^8 1/(4d^2)$ | $9/64$ |
| $n/4<k\le n/3$ | $\sum_{d=2}^4 1/(4d^2)$ | $1/9$ |
| $n/3<k\le 3n/8$ | $\sum_{d=2}^3 1/(4d^2)$ | $25/256$ |
| $3n/8<k\le\lceil n/2\rceil$ | $1/64$ | $1/17$ |

The first row follows by summing $1/d^2\le 1/(d-1/2)-1/(d+1/2)$. In the next three, the step cutoffs follow from $d(k-1)\le n-1$. In the last row only step two can occur. Even the count of *all* intervals of length at least $k$ on its chosen residue line is at most $(n/8+3)^2/2\le n^2/64$. The lower estimate follows from $n-k\ge(n-1)/2$. Every gap is at least $1/192$, which exceeds $(2\log n+4)/n$ for $n\ge5000$ (use $\log 5000<9$ and monotonicity). This proves (2).

### Finite bridge

The deterministic program [bounds.cpp](bounds.cpp) tests $15\le n<5000$, $2\le k\le\lceil n/2\rceil$. It first applies the displayed bounds for $T,E(m)$ and $\lfloor(b-1)^2/4\rfloor$. For $15\le n\le45$ and $2\le k\le4$ a separate graph proof below handles the entire range. For every other unresolved inequality, the program proceeds as follows.

1. For each $x$, replace $w_d$ by the longest available run of step $d$ after deleting $x$. Replace $E(m)$ by $E(x-1)+E(n-x)$. For the product in $U$, use at most $\lfloor\min(b,n-x)^2/4\rfloor$, since both endpoints lie right of $x$.
2. Enumerate every progression $J=\{y,y+a,\ldots,y+(k-1)a\}$ in $[n]$ with $a\ge2$ that avoids $x$. Enumerate every pivot $x<p\le n$. The choice $p=n$ includes the no-interval case. The situation $x=n$ is covered by reflection. Calculate $D$ and $U$ as defined above. For each signed step the cumulative count adds exactly those primitive pairs whose larger index is the new $j$, excluding potential reservations separately for each pivot. It starts at $\max(t,3)$ because an earlier larger index could not supply any eligible pair.
3. When needed, refine $T$ using the actual $J$. For each step $d\ge2$, enumerate all APs of that step avoiding $x$, meeting $J$, of length at least $k$. Count them at each term and take the largest term count for that step. This is valid by the common-term argument. Sum over the steps.

There were 6,244,959 pairs $(n,k)$, 374 initial exceptions, none beyond $n=81$. The additional estimates and separate graph cases leave zero unresolved inequalities. [An independent implementation](independent.cpp) checks the finite inequalities separately. Both calculations are exact integers.

### Colouring and small orders

Each graph uses one vertex for each possible member other than $A$, with edges when the intersection is a nonempty AP. A feasible family gives a clique with one fewer vertex.

* [colour.cpp](colour.cpp) handles $15\le n\le45$ and $k=2,3,4$. Reflect to take the missing point in the first half, including the middle. Generate every nonempty AP trace in $A$, allow adding $x$ or leaving it out, and exclude singletons and $A$. For each possible shortest noninterval $J$, keep vertices meeting $J$ and discard unrooted nonintervals shorter than $J$. These conditions retain every possible clique in that case. The colouring routine groups mutually incompatible vertices, so a clique uses at most one vertex per group. It may count every remaining vertex as a separate colour when this suffices. Alternative deterministic orderings are tried if necessary. The program fails explicitly if the target is exceeded. All 395,382 cases used at most $\binom n2$ colours. A common point was allowed.
* [base.cpp](base.cpp) handles $3\le n\le14$. It enumerates masks directly. A counterexample may be cut down to $A$ and $1+\binom n2$ other members, first retaining one witness missing each point of $A$ and then padding. The search tracks the intersection of chosen members starting at $A$. It prunes if a point is common to the chosen and all candidate members, or if too few candidates remain. Otherwise it colours the candidate graph and branches on the last chosen vertex in colour order. Each earlier prefix has clique size at most its number of colours, so only sufficiently long prefixes need exploration. All missing-point cases up to reflection were exhausted in 14,423 recursive calls. This part uses empty total intersection.

The graph and arithmetic checks together cover every case. The proof does not assume any of the prior finite maxima.

## Replay and limitations

Run from the directory containing this file with a C++20 compiler. The commands below use POSIX executable names. Windows users can append `.exe` and use the equivalent relative paths.

~~~sh
for src in base colour bounds independent independent_colour
do
  g++ -std=c++20 -O2 "$src.cpp" -o "$src" && "./$src" || exit 1
done
~~~

The primary proof uses no randomness or time cutoffs. The original run used GCC 16.2.0 on Windows, one thread per executable. Measured wall times were about 1 s for the base search, 101 s for colouring and 6 s for the arithmetic bound. A second implementation of the inequalities returns 6,244,866 parameter pairs outside the separate colour range. A separate [colouring check](independent_colour.cpp) generates traces from the endpoints and divisors of their difference. It tests the AP predicate against enumerated APs at orders 15 through 18. It also reproduces all 395,382 cases, with 49 alternative orderings needed. It seeds the ordering generator with 272. Each successful colouring is an upper bound regardless of the ordering used. The independent replays used the same compiler with -O3 -march=native. The [order-15 proof](../order15/README.md) independently covers a larger class at that single order.

**Failed approach.** An earlier count tried to pay for each unrooted AP using only omitted points and pairs whose entire arithmetic lattice misses some unrooted AP. This is too strong. For $n=5$, $x=2$, take the sets $\{1,3,4,5\}$, $\{1,3\}$, $\{1,3,5\}$, $\{1,4\}$, $\{1,5\}$ and $\{2,3,4,5\}$. Every pair in $A$ generates a lattice meeting all four unrooted APs other than $A$, but only three points of $A$ are omitted by one of those APs. The proof instead uses actual adjacent trace terms, private pairs, and the length of a shortest noninterval member.

See [the source notes](../SOURCES.md) for the problem statement, construction and earlier work. The private-pair method follows [Yang](https://arxiv.org/abs/2607.23004). The interval accounting builds on Bie's endpoint-sum argument cited above. This result leaves the general nonstarred maximum unresolved.

## Lean check and its scope

[Lower.lean](Lower.lean) checks two parts of the argument under Lean 4.33.1. The namespace is `Erdos272.Deletion`. The standalone file copies the exact text of the `IsArithInterSet` definition from the [pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/f606af160664c5a10952e9a957b100a1cd45bbeb/FormalConjectures/ErdosProblems/272.lean) and imports its AP predicate directly. A narrow import avoids the high memory cost of loading unrelated problem files. This is a separate namespace, with no imported open assertions.

* `exists_complement_family` proves that every $n\ge3$ has an admissible family of size $1+\binom n2$ with empty total intersection and the complement of the first point as a member.
* `many_defective_traces` proves the counting implication for an arbitrary anchor $A$. It takes the one-anchor upper bound as an explicit hypothesis. It does not establish that hypothesis.

[AuditLower.lean](AuditLower.lean) imports the compiled file and inspects these declarations, the local definition and the small-set lemma. The only reported dependencies were `propext`, `Classical.choice` and `Quot.sound`. The new work was checked with the pinned dependencies in isolation. There is no claim of a fresh full-project build.

From this directory, run `python3 check_lower.py /path/to/erdos-research` with a prepared checkout containing its pinned Lake dependencies. The script compares the exact predicate text, runs the compiler, and checks all four axiom reports. No Lean check of the upper bound or the finite exclusion is included.
