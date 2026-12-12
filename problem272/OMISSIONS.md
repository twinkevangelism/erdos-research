# An explicit omission bound at an arbitrary centre

Let $\mathcal F$ consist of distinct subsets of $[n]$ with pairwise nonempty arithmetic progression (AP) intersections and empty total intersection. Put $H=1+\binom n2$. This note bounds the number of exceptions at a point in a hypothetical family larger than $H$. It does not settle the unrestricted problem.

Fix $c$. Call members missing $c$ avoiders. Write $r$ for their number, $w$ for the number of other points omitted by at least one avoider, and $m$ for the number of unordered pairs of other points jointly omitted by at least one avoider. Different points and pairs may have different witnesses. Let $u=n-1-\min_{B\in\mathcal F,\ c\notin B}|B|$. Thus $w\ge u$ and $m\ge\binom u2$.

**Proposition.** If $|\mathcal F|>H$, every $c$ satisfies both bounds

$$
r\ \ge\ 2+w+\frac m{10}-\frac{13}{16}(n-1),
\qquad
r\ \ge\ 2+w+\frac m8-\frac{1031}{960}(n-1).
$$

At $c=1,n$ there is also the bound

$$
r\ \ge\ 2+w+\frac m2-\frac{n-1}{8}.
$$

The inequalities are valid with the last term $2$ in the count replaced by $|\mathcal F|-\binom n2$ for every such family with at least two members. They use neither compression nor an intersection length cutoff.

### Consequences using a prior near-star bound

[Bie's sharper near-star theorem](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/SharperNearStar.md) gives $|\mathcal F|\le H$ when $3n\ge10(u+1)-2$. Using that written result as input, a counterexample has $u>(3n-8)/10$. For $n\ge15$, substitution in the second inequality gives

$$
r>\frac{27n^2-3949n+11347}{4800}.
$$

At any centre with no transversal pair through it we may put $w=n-1$. Indeed every pair $\{c,x\}$ is then missed by some member. The following are sufficient thresholds, with no optimality claim.

| Centre | $r>n$ for all | $r>2n$ for all |
| --- | ---: | ---: |
| Any | $n\ge323$ | $n\ge501$ |
| No transversal pair through it | $n\ge187$ | $n\ge377$ |
| Ground endpoint | $n\ge44$ | $n\ge89$ |
| Ground endpoint without a transversal pair through it | $n\ge15$ | $n\ge58$ |

These corollaries depend on the cited theorem. The proposition itself is proved below. The quadratic deficit is related to [Bie's asymptotic argument](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/Stability.md#every-avoider-has-small-deficit). We give explicit constants with a linear error and count the union of all omitted pairs. The endpoint case uses the double charging method of [Albayrak, Theorems 4.1 and 5.2](https://zenodo.org/records/25113895). The proof at general centres weights the coprime pairs in [the starred argument](STAR.md). No priority claim is made.

## Counting rooted members

Translate $c$ to zero and put $a=c-1$, $b=n-c$ for the available lengths on its two sides, and $s=\min(a,b)$. No singleton is possible. Among the members containing zero there are at most $n-1-w$ pairs. A triple through zero is indexed by a pair of nonzero points. Each of the $m$ jointly omitted pairs rules out its triple by disjointness.

Call a pair of nonzero offsets bad when its triple with zero is not an AP. A pair in a rooted member is defective if the smallest AP containing the triple does not lie in that member. This hull runs between the extremes in steps of the gcd of the two absolute offsets. Every AP containing the triple contains its hull. Thus defective pairs are bad and private among rooted members.

Let $D$ count rooted AP members of size at least four. At step $d$, write $D_d$ for their number, and $P_d$ for the number of bad pairs they cover whose absolute offsets have gcd $d$. Put $P=\sum_d P_d$. All these pairs rule out their rooted triples, since the non-AP triple would be the intersection with its covering member. None of them is defective in a rooted member.

Write $Z$ for the number of rooted non-AP members of size at least four, $E$ for those with just one defective pair, and $W$ for the total number of their distinct defective pairs. As shown below, $W\ge 2Z-E$ and $W\ge Z$. Each of these $W$ pairs also forbids its rooted triple.

For $0<e\le1/2$, the union of all forbidden slots has size at least $em+(1-e)(P+W)$, by the weighted average of the two counts. Moreover $Z-(1-e)W\le eE$, by counting each single-defect row separately and bounding every other contribution by $1-2(1-e)\le0$. Hence

$$
|\mathcal F|-r \le \binom n2-w-em+eE+
\sum_d \big(D_d-(1-e)P_d\big). \tag{1}
$$

## Single-defect rows

Here is the single-witness reasoning of [Albayrak, Theorem 5.2(1)](https://zenodo.org/records/25113895). Reflect if necessary so that a nonzero offset of minimum magnitude in a rooted non-AP $A$ is $d>0$. If some $v$ is not a multiple of $d$, the pair $\{d,v\}$ is defective because its hull includes a nonzero offset of smaller magnitude. If all offsets are multiples of $d$, a gap in the progression from the extremes gives a defective pair consisting of $d$ and an extreme beyond the gap. This proves existence.

Suppose there is exactly one defective pair. A nonmultiple $v$ would be unique. For any other multiple $z\ne0,d$ the pair $\{d,z\}$ must have its hull in $A$, which forces either $-d$ or $2d$ into $A$. Such a $z$ exists by size. Pairing that forced point with $v$ gives a second defect since the gcd is strictly smaller than $d$. Thus all offsets are multiples of $d$.

Scale by $d$. The unique defective pair is $\{1,v\}$. Every other offset together with zero and one fills its interval, so removing $v$ leaves an interval containing zero and one. It cannot contain $-1$, since its pair with $v$ would fill the gap. Thus the interval is $[0,R]$ with $R\ge2$. If $v\le-2$, pairing with $2$ forces $v=-2$, and pairing with $3$ would fail, so $R=2$. Otherwise $v\ge R+2$. Pairing with $2$ forces $v=R+2$ even. For $v\ge8$, the integer $v/2-1$ when $4\mid v$ and $v/2-2$ otherwise is coprime to $v$ and belongs to $[2,R]$, giving a second defect. The only possible scaled shapes are therefore

$$
\{-2,0,1,2\},\qquad \{0,1,2,4\},\qquad \{0,1,2,3,4,6\}.
$$

The last two cannot coexist at the same oriented scale, since their intersection is the second set, a non-AP. Consequently

$$
E\le 2\lfloor s/2\rfloor+\lfloor a/4\rfloor+\lfloor b/4\rfloor
\le s+(n-1)/4.
$$

## Weighted rectangle bound

At a fixed active step $d$, write each rooted AP member of size at least four as $d[-l,r']$. Let $L,R$ be the two attained maximum extents, reflecting to arrange $L\le R$. Then $L\le\lfloor s/d\rfloor$. If $L=0$, at most $R-2$ members occur. The covered coprime bad pairs $\{1,j\},\{j-1,j\}$ for $3\le j\le R$ give $P_d\ge2D_d$. This covers all steps at a ground endpoint, proving the endpoint inequality in (1) with $e=1/2$.

For $L\ge1$ complete the rectangle of all cells with $l+r'\ge3$. The quantity $D_d-(1-e)P_d$ cannot decrease. All same-side pairs are already covered by attainment of each extent. Every newly covered mixed coprime bad pair $\{-x,y\}$ has $x+y\ge3$ and gives a distinct added cell $(x,y)$.

Let $C$ count unordered coprime pairs among the nonzero coordinates of $[-L,R]$. The completed counts $(D_*,P_*)$ are

$$
\begin{cases}
(2R-3,C-2) & L=1,\\
(LR+L+R-5,C-3) & L\ge2.
\end{cases}
$$

Indeed the only good coprime pairs are $\{-1,1\}$ and the available pairs $\{-2,-1\},\{1,2\}$.

For $t=L+R\ge320$, the score $D_*-(1-e)P_*$ is negative for $e=1/10$ and $1/8$. To see this, count ordered pairs, allowing repeats. At most $t/p$ coordinates are divisible by a prime $p$. In the common-prime union bound one can subtract the joint counts for divisibility by $6,10,14$. For any pair divisible by two and several of $3,5,7$ this subtracts at most its number of counted common primes minus one. For each $k=6,10,14$ there are at least $t/k-2>0$ multiples. The elementary prime estimate in [STAR.md](STAR.md) gives $\sum_p p^{-2}\le60667/132300$. Removing at most two coprime diagonals yields

$$
C\ \ge\ \frac{t^2(1-60667/132300)+
\sum_{k\in\{6,10,14\}}(t/k-2)^2-2}{2}
\ \ge\ 0.292t^2-0.68t-1 .
$$

Since $D_*\le t^2/4+t$ and $P_*\ge C-3$, the score is at most $-0.0055t^2+1.595t+3.5<0$ throughout that range.

For $t<320$, [check_omissions.py](check_omissions.py) counts all 25,439 rectangles with $1\le L\le R$, $3\le L+R<320$. It adds the same-side coprime counts on $[1,L]$ and $[1,R]$ to the coprime count on $[1,L]\times[1,R]$. The table gives the running maximum of $qD_*-(q-1)P_*$ over $L$ up to the indicated cutoff, for $q=1/e$. Only changes in at least one column are listed.

| Cutoff | $q=10$ | $q=8$ |
| ---: | ---: | ---: |
| 1 | 1 | 1 |
| 2 | 12 | 10 |
| 3 | 14 | 14 |
| 4 | 29 | 29 |
| 6 | 52 | 50 |
| 10 | 52 | 66 |

If a column increases by $\Delta$ at cutoff $j$, the increment can occur only for $d\le s/j$. Multiplying each increase by $s/(qj)$ and summing bounds the last sum in (1) by $59s/40$ at $q=10$ and $941s/480$ at $q=8$. Adding $E/q$ and using $s\le(n-1)/2$ proves the two stated inequalities. The verifier also checks the thresholds by exact arithmetic at each starting point and the next step, after which the quadratic difference increases.

Run `python3 -OB problem272/check_omissions.py` from the repository root. Only the standard library is needed.
