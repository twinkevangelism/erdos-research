# Consecutive transversal leaves for Erdős 272

**Theorem.** Let $F$ be a nonstarred family of distinct sets on an integer interval of size $n$. Assume it has at least two members and every two distinct members meet in a nonempty arithmetic progression. Fix a point $c$ and write $G$ for the members avoiding $c$. If $G$ has a common point and every two distinct members of $G$ meet in an interval, then
$$
 |F|\le |P(F)|+1\le \binom n2+1,
$$
where $P(F)$ is the set of unordered pairs covered by at least one member.
In particular, this holds if both $\{c,a\}$ and $\{c,a+1\}$ meet every member. The two transversal pairs need not themselves be members.

This builds on [Bie's sharper near-star argument](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/SharperNearStar.md), including his endpoint-sum chains and exceptional interval injection. The change is in the capacity estimate. Restricting the rectangle of possible rooted APs to those that reach the last left endpoint of an interval avoider makes the bound independent of all avoider sizes. We rely only on the numerical coprime-pair estimate proved in STAR.md.

## Rooted accounting

Translate $c$ to zero. Write $V$ for all nonzero coordinates in members containing zero. Call those members rooted. As the family is nonstarred, no member is a singleton. The $|V|$ central pairs and the noncentral pairs in the shadow are our resources. Every rooted pair uses itself, and a rooted triple uses its two nonzero points. For a rooted member $A$ of size at least four call a pair $\{u,v\}$ defective if the shortest AP containing $0,u,v$ is not contained in $A$. This AP is the interval from the smallest to the largest of the three with step $\gcd(|u|,|v|)$. Every AP containing the triple contains this hull. Thus no other rooted member contains this pair. In particular its rooted triple cannot be a member. Every rooted non-AP has such a pair, by the nearest-to-zero proof in STAR.md. The pair is bad, meaning that its rooted triple is not an AP.

We first describe the count for the rooted APs of size at least four. A step $d$ with such a member has cells $(i,j)$ for the APs $d[-i,j]$, with extents $l=\max i,M=\max j$. Regard coordinates in units of $d$. A primitive pair is an unordered pair of distinct nonzero coordinates with coprime absolute values. All such pairs except $\{-2,-1\},\{-1,1\},\{1,2\}$ are bad. Each covered primitive bad pair in these cells forbids its rooted triple. These resources for distinct steps are disjoint by gcd, and none is defective in a rooted member.

There are at least as many covered primitive bad pairs as cells, up to a deficit of one, possible only when $l,M\ge2$. Here and below a count suffices, without assigning pairs inside individual cells. To see the count when $l\le1$, use $\{j-1,j\}$ for $(0,j)$, $j\ge3$, and $\{-1,j\}$ for $(1,j)$, $j\ge2$. Reflect if $M\le1$. For $l,M\ge2$, fill every missing cell with $i+j\ge3$ in the rectangle. All one-sided pairs are already present and each newly covered mixed pair $\{-i,j\}$ maps injectively to a missing cell. The completed rectangle has $(l+1)(M+1)-6$ cells. Write $C(l,M)$ for the total number of primitive pairs there. The estimate in STAR.md gives $C(l,M)\ge lM+l+M-3$, so the $C(l,M)-3$ bad pairs leave at most unit deficit.

If $|G|=1$, write $G=\{B\}$. A deficit requires both a cell with $i\ge2,j\ge1$ and one with $i\ge1,j\ge2$. Indeed, if the former is absent use consecutive pairs on both one-sided axes and $\{-1,j\}$ for mixed cells, and reflect for the latter. Consequently both trims $d[-2,1]$ and $d[-1,2]$ are contained in rooted APs. Their traces on $B$ are empty or APs by intersection of progressions. If $B$ contains both $-d,d$, it must omit both $-2d,2d$, since three nonzero points of either trim do not form an AP. Thus each deficit costs one *distinct* omitted point in $V$. Process steps in increasing order and choose an omitted point of magnitude $d$ if one exists, otherwise one of magnitude $2d$. If an earlier step has used a point of magnitude $d$, it was $d/2$ and both points of magnitude $d$ were missing, leaving the other available. Each such omitted point forbids its central pair. Counting rooted pairs, triples, non-APs and APs gives $|F\setminus G|\le |P(F)|$. This settles the case.

## Resources for the avoiders

Suppose $|G|\ge2$. Its common intersection is a nonempty interval, obtained by intersecting the pairwise intersections with a fixed member. Reflect so this common core lies on the positive side. For $B\in G$, let $J_B$ be its maximal interval containing the core. Every point in $B\setminus J_B$ is private among the avoiders, as sharing it would require an interval through that point and the core. In particular every negative point occurs in at most one avoider. Choose one private point from each noninterval avoider and call the set $X$.

Write $I$ for the interval avoiders. If $I$ is nonempty, every one lies entirely on the positive side. Write $a_0,L$ for the least and greatest left endpoints, and $R,b_0$ for the least and greatest right endpoints. Thus $a_0\le L\le R\le b_0$. Use
$$
 S=[a_0,L-1]\cup[R+1,b_0],\qquad
 Q=\{\{u,v\}\in P(F): a_0\le u<L,\ R<v\le b_0,\ \exists J\in I,\ J\subseteq [u+1,v-1]\}.
$$
If $I$ is empty let $S=Q=\varnothing$. The points of $X\cup S$ are all omitted by some avoider, and $X,S$ are disjoint by privacy. For each of these points in $V$, its central pair is unavailable. For each point outside $V$, the pair with a fixed core point lies in the shadow and is unavailable for any rooted use. These pairs are distinct and outside $Q$. Every pair in $Q$ also forbids its rooted triple by disjointness. Reserve all of $Q$.

A rooted non-AP of size at least four can use a defective pair outside $Q$, unless all such pairs belong to $Q$. Call the latter exceptional and count them by $z$. In each choose a defective pair $u<v$ with smallest gap. There is a point of this rooted member strictly between them since it must meet the interval in the definition of $Q$. Let $w$ be the first such point. The pair $u,w$ is not defective by minimality. By consecutiveness, $w-u$ is the step of its hull with zero. If $[u,v]$ were an interval avoider, its intersection with the rooted member would proceed by this same step from $u$ to $v$. Together with the hull through $0,u,w$ this supplies the entire hull through $0,u,v$, a contradiction. Thus $[u,v]$ is a missing interval in $[a_0,L]\times[R,b_0]$ in endpoint coordinates. The assignment is injective by privacy of defective pairs.

This gives
$$
 |I|+z\le |Q|+|S|+1. \tag{1}
$$
Indeed, group the actual and assigned intervals by endpoint sum. Within a group containing actual intervals, every position of the chain strictly larger than the smallest actual interval and up to the largest actual interval has endpoints in $Q$. The smallest lies in its interior and the largest contains both endpoints. Assigned intervals outside this chain segment have endpoints in $Q$ by construction, also when the group has no actual interval. Thus each group costs at most one extra, and there are at most $|S|+1$ possible sums. For empty $I$ the inequality is immediate.

## Capacity with no size threshold

When there is an interval avoider, every line with $l,M\ge2$ has one extra resource, the good pair $\{-2d,-d\}$. It is covered, disjoint from any interval avoider, and hence unavailable for its rooted triple. Being good, it is outside all defective-pair charges. It is also outside $Q$ and belongs to a single step by gcd.

Consider a step with some covered primitive bad pair in $Q$. In scaled units put $h=\lfloor (L-1)/d\rfloor$. A reserved pair in the line must have $1\le u\le h<v\le M$ in these units. Its gap cannot be one in scaled units, since a rooted AP containing the pair would miss the interval strictly inside it. Consequently $M\ge3$ and $1\le h\le M-1$. **Every rooted AP on this step has $j\ge h+1$**, since it must meet an interval with left endpoint $L$. If $l\le1$ the direct assignment above already avoids every reserved pair.

For $l\ge2$, complete only the rectangle
$$
 0\le i\le l,\qquad h+1\le j\le M,\qquad i+j\ge3.
$$
Every newly covered mixed primitive bad pair $\{-i,j\}$ can be charged injectively to the missing cell $(i,j)$. Indeed a cell attaining $l$ already covers all mixed pairs with $1\le j\le h+1$. Any new mixed pair therefore has $j>h+1$. The one-sided pairs are covered already by the attained maxima. The completed rectangle contains the full cell $(l,M)$.

The number of completed cells plus reserved primitive bad pairs is at most
$$
 (l+1)(M-h)+h(M-h)-1\le\lfloor (l+M+1)^2/4\rfloor-1,
$$
the subtraction using the consecutive pair $h,h+1$. Put $s=l+M$. For $s\ge13$ the sieve and table in STAR.md give the stronger estimate $C(l,M)\ge\lfloor s^2/4\rfloor+s-3$. Therefore the preceding display is at most $C(l,M)-2$, the available count of primitive bad pairs plus the extra good pair before reservation. For $5\le s\le12$ the exact maximum of completed cells minus unreserved primitive bad pairs, reserving even the entire permitted range, is as follows.

| $s$ | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Maximum | 0 | 1 | -1 | 0 | -1 | -1 | -5 | -4 |

The following tiny arithmetic check gives every entry.

~~~python
from math import gcd
for s in range(5, 13):
    values = []
    for M in range(3, s-1):
        l = s-M
        for h in range(1, M):
            cells = (l+1)*(M-h) - (h == 1)
            pairs = sum(1 for i in range(-l, M+1) for j in range(i+1, M+1)
                        if i*j and gcd(i,j) == 1
                        and (i,j) not in [(-2,-1), (-1,1), (1,2)]
                        and not (1 <= i <= h < j and j-i >= 2))
            values.append(cells-pairs)
    print(s, max(values))
~~~

In particular the extra good pair suffices even in the unique positive row. For steps without reservations the original unit-deficit estimate and the same extra good pair suffice. If there are no interval avoiders and at least three avoiders, that good pair is still unavailable for its rooted triple since each of its negative points occurs in at most one avoider.

Thus in all these cases
$$
 |F\setminus G|\le |P(F)|-|S|-|X|-|Q|+z.
$$
Since $|G|=|X|+|I|$, inequality (1) gives the result.

Finally, if there are precisely two avoiders and both are nonintervals, no pairs are reserved. Each deficit line either has a negative good pair missed by one avoider, which pays for the line, or both negative points occur, each in a different avoider. The latter lines give edges $\{-d,-2d\}$ in a forest of doubling paths. Their union has at least one more vertex than edge whenever nonempty. Those vertices lie in $V$, are omitted by one avoider and therefore represent unused central pairs, paying for all remaining deficits with one spare. If there is no such line use any one point of $X$ as a spare, using its exterior resource if necessary. Thus $|F\setminus G|\le |P(F)|-1$, as needed.
