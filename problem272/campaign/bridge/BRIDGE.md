# Erdős 272 · first loss of a common point

## Result for review

For every integer $800\le N\le805$, let $\mathcal F$ be a family of distinct subsets of $[N]$. Assume that each intersection of two distinct members is a nonempty arithmetic progression (AP), including singletons and pairs. Suppose that the non-AP members of size at most $\lfloor N/12\rfloor$ **have no common point**. The argument and integer certificates below give

$$
 |\mathcal F|\le B(N)=1+\binom N2+\lfloor(N-1)/4\rfloor.
$$

This is a computer-assisted argument with written counting lemmas. The complementary case where those members share a point is outside this result. The universal cutoff, the exact unrestricted values for these six orders, and the full problem do not follow from these files alone. No external cutoff, formal verification or priority claim is assumed.

| Order $N$ | Maximum first size | Parameter pairs checked | $B(N)$ |
|---:|---:|---:|---:|
|800|66|2,144|319,800|
|801|66|2,144|320,601|
|802|66|2,144|321,402|
|803|66|2,144|322,204|
|804|67|2,210|323,007|
|805|67|2,210|323,812|

## How to verify

In this directory run the following with stock Python 3.12. The two programs check the same archive with different treatments of member sizes.

~~~text
python -B replay.py
python -B audit.py
~~~

The main replay checked all 12,996 triples $(N,m,v)$ using 72 trees and 4,201 integer certificates in 44.09 seconds in the first combined run. The worst upper bound equals the target after integer rounding. The second program expanded the size groups and checked 23,251,780 individual coefficients, including AP columns, in 46.34 seconds. It constructs its own partition traversal, coverage test and left sides. Both use the same component functions for right sides, local costs and feedback savings. Passing both tests leaves the mathematics of the inequalities and shared implementations open to review.

The archive **bridge.gz** contains compressed JSON. SHA-256 is
~~~text
9834f8dd066499d8d3cbaefa3bb1e3afb0ef19200069ad68dea26f6d029a8294
~~~

## Why these parameters suffice

Take the intersection of an empty collection to be $[N]$. Let $m$ be the least size at which the non-APs of size at most $m$ lose their common point. Let $v$ be the least size of **any** family member. There must be at least two members and neither an empty set nor a singleton is possible. Thus $3\le m\le\lfloor N/12\rfloor$ and $2\le v\le m$. All non-APs of size below $m$ contain some $c$. A non-AP of size $m$ avoids $c$. Every point has an avoiding non-AP of size at most $m$.

For a certificate with $N_0\le N\le n$, embed the family unchanged in $[n]$. Test the upper bound against $B(N_0)$, which is at most $B(N)$. The embedding preserves $m,v$ and all the intersection conditions. The first-size cap is used only when determining which cases need checking. Each root also gives $m_-\le m\le m_+$ and $v_-\le v\le v_+$.

Let $w$ be the greatest endpoint minus the least endpoint of all step-one APs in the family, with $w=0$ if none exist. Let $I$ be their number. They are intersecting intervals and share a point. Write $Q(w,v_-)$ for the maximum number of intervals of length at least $v_-$ in a balanced endpoint rectangle of span $w$. [APFAST.md](APFAST.md) proves the maximum and counts the cells. Let $H=Q(w,v_-)-I$. This uses the same $v_-$ throughout a tree, even if the actual shortest set is larger. Then

$$
 0\le w\le n-1,\qquad 0\le H\le Q(w,v_-)\le Q(n-1,v_-).
$$

For the mark estimates the number of missing cells in the **whole** rectangle is at most $H+\binom{v_-}2$. This pays for all potential excluded short cells, since at most $l$ cells have length $l$ for $1\le l<v_-$. With no unit interval the unrestricted mark estimate applies.

## The simultaneous inequalities

A member $S$ of size $s$ has a longest AP of size $a$. Choose one such AP and set $e=s-a$, the number of points outside it. A non-AP has $e\ge1$. Write $A$ for the number of AP members, $U_k=\sum_S\min(k,e)$ and $T$ for the sum of counts of triples in a member that are in no AP contained in that member. Such a triple is private because a second member containing it would give a covering intersection.

Each certificate adds the following valid inequalities with nonnegative integer multipliers. Letter codes match [model.py](model.py).

1. **a** with price $h$. Bound $hA+T$ by the maximum of the conditioned [AP and triple count](APFAST.md) over the integer spans in the box. The condition accounts for the bounds on $H$. For each non-AP we replace its contribution by the lower bound in [POOLPLUS.md](POOLPLUS.md) and [POOL_EXTRA.md](POOL_EXTRA.md). The implementation takes the maximum of the prime, totient and applicable finite estimates. For the finite estimate $2\le a\le100$ and $e\le15$. All other sizes retain both general estimates.
2. **p** with cap $1\le k\le7$. Bound $U_k$ by the ordered hit count proved below, using the [fixed-pair bound](BONUS.md). The proof of the count through a fixed pair also appears in [pair-degree.md](../../pair-degree.md).
3. **r** with the same cap. Bound the total capped defect of members below $m_-$ by $R_k(m_+)$, since those non-APs contain $c$ and meet a member avoiding $c$.
4. **f** with cap $k$ and start $z$. Use the [short-row feedback inequality](ROOTED.md), with $D=n-2$, $H_{\max}=R_1(m_+)$, $U_0$ the bound in **p** and the telescoping sum ending at $m_--1$. The saved amount at size $s$ is $U_0-L_s$ in that note. Thus each non-AP below $m_-$ adds the saving at $\max(s,z)$ to its coefficient $(H_{\max}-D)\min(k,e)$. The right side is $(H_{\max}-D)U_0+D(U_0-L_z)$.
5. **m** with $k<7$ and $L,u$. Count $e$ for each non-AP with $1\le e\le k$ and $L\le s\le u$. Its core contains at least $L-k$ points. Apply [MARKS.md](MARKS.md) with parameter $a'=L-k-1$, [FRINGE.md](FRINGE.md) for eligible positions and [DYADIC.md](DYADIC.md) for simultaneous constraints on steps $d,2d$. The legal keys require $a'\ge\max(2k+1,k+3)$. We use the lower endpoint of $w$ and the upper endpoint of $H$ with the short-cell correction. The monotonicity needed here is proved in DYADIC.

### Ordered hit count for p

Take a shortest member $V$. Fix $z\in V$ and take a non-AP $W$ of size at most $m$ avoiding $z$. Put $J=V\cap W$, $j=|J|$, so $1\le j<v$. Use $M=m_+$ and $b=v_+$. Write $R(q)=qn-\binom q2+P_k(q)$ where $P_k(q)$ sums the largest $q$ bonuses from the list of gaps $1,\ldots,n-1$ taken twice, as in ROOTED. For a fixed first hit and at most $q$ possible partners, order those partners and assign a row to its first partner. Earlier partners are forbidden. The fixed-pair bound gives total cost at most $R(q)$, reduced by $qt$ when $t$ further sites are forbidden after removing them from the partner list.

Order $J$. A row meeting $J$ is charged first to its earliest hit $x$ and then to a hit in a non-AP of size at most $m$ avoiding $x$. This costs at most $jR(M)-M\binom j2$. Any remaining row misses $J$ and meets both disjoint differences $V\setminus J,W\setminus J$. Order the first difference and then the second. The first $j$ forbidden sites are now followed by earlier first hits. Together the two groups cost at most

$$
 jR(M)-M\binom j2+
 (b-j)R(M-j)-(M-j)\left(j(b-j)+\binom{b-j}2\right).
$$

Padding the numbers of hits to these upper bounds is safe. Each additional partner contributes at least $n-2$ before excluding at most $2M-2$ sites, by the bonus floor $-2$ and $n\ge 3M$. Adding a first hit contributes another nonnegative bucket. Take the maximum over integers $1\le j<b$. The two witnesses themselves also meet the required transversal sets. AP members contribute zero.

## Integer certificate and coverage

There is one AP column. For the others record $\min(7,e)$ and a range of $s$. All sizes below $m_-$ are separate. Every mark-row threshold is a boundary of a size group. The capped column at seven never contributes to a mark row. Take the minimum local triple cost over all individual sizes and defects represented in each column. The secondary audit also checks the ungrouped sizes.

A leaf supplies a list of inequality keys with positive integer multipliers. Let $d$ be the minimum coefficient of any column after adding those inequalities, and $C$ their combined right side. The verifier requires $d>0$ and $\lfloor C/d\rfloor\le B(N_0)$. Thus $d|\mathcal F|\le C$ proves the desired bound. The optimizer plays no role in this inference.

A root lists $(n,m_-,m_+,v_-,v_+,N_0)$, with the last entry omitted when $N_0=n$. At an internal node split one of $w,H$ at an integer $x$, assigning all values through $x$ to the left child and all values starting at $x+1$ to the right. Empty boxes require $H_{\min}>Q(w_{\max},v_-)$ or $0<w_{\min}\le w_{\max}<v_--1$. The checker enumerates every required $(N,m,v)$ even for orders wholly absent from the archive and fails if any is missing.

## Controls and scope

The search used one thread per process and at most two concurrent numerical jobs. Python 3.12.16 on Windows, NumPy 2.3.5 and HiGHS 1.16.1 generated candidate dual weights. No random seed, GPU or compiler flags are needed. For a single search run **python -B generate.py trial.gz 805,21,21,16,16** with those optional dependencies. For batched search the remaining arguments are additional comma-separated roots. **transfer.py** tries earlier multipliers on a new range, checking them again and searching when needed. A generation failure or depth limit leaves a box open. Only passing the final replay counts. Discovery used both the basic and refined local estimates. Every archived certificate passed with the refined estimate.

In a controlled test at $N=805,m=21,v=16,w=710,H=5000$, **benchmark.py** gave an integer upper bound 14,428 above $B$ with unrestricted eligible positions and 15,274 below $B$ after restricting positions. This measures bound strength on one parameter box. It gives no general runtime multiplier. The five recorded test boxes all crossed the target in this direction. The refined private-triple bound passed a direct test on 8,154 non-AP representatives up to translation through size of ground set 14. See APFAST for the separate small-family controls.

The steps above build on the [project source](../../README.md) at commit 1566d69 and [Li Xiang's development](https://github.com/lixiang90/Erdos272/tree/e73774037872e5668a87099153c070d812d2c9f9/formal/Erdos272). The separate notes on [interior pairs](INTERIOR_PAIR.md), [pinning](INTERVAL_PIN.md), [depth](DEPTH_ADD.md), [residues](FRINGE_ADD.md) and [rank](RANK_ROUTE.md) are possibilities for further work. None of those optional refinements is needed to replay this result.
