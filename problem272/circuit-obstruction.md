# Why missing pairs alone cannot pay for the row dependencies

For a family $\mathcal F$ of nonempty subsets of $[n]$, let $P$ denote
the member-by-pair incidence matrix, $\partial_2\mathcal F$ its pair
shadow and $M=\binom n2-|\partial_2\mathcal F|$. Let $k$ be the
dimension of the left kernel of $[P,\mathbf1]$ over the reals.

The proposed estimate

$$
k\ \le\ M+\left\lfloor\frac{n-1}{4}\right\rfloor
$$

fails even in pairwise AP-intersecting families with no two-point
transversal. It can fail quadratically in $n$. The examples below do
**not** contradict the conjectured cardinal bound. They concern only
the proposed way of counting rank losses. The construction amplifies
[Bie's two-step relation](https://github.com/notesbyjoshua/Lean-Proofs/blob/ffbfbb4b67d934671d5ccecf81ada2680f1c769f/Erdos%20272/Nonstarred/InducedPaths/Proof.md)
at many independent endpoint pairs.

## A fixed set of witnesses

Work on the integer interval $I=[-2m,2m]$ for $m\ge5$. Translation
identifies this with $[4m+1]$. Start with these seven progressions.

| Name | Points |
| --- | --- |
| $W$ | $\{-4,-2,0,2,4\}$ |
| $A$ | $\{-4,1,6\}$ |
| $B$ | $[-6,-1]$ |
| $C$ | $[-1,3]$ |
| $D$ | $\{-6,-2,2,6\}$ |
| $E$ | $\{-4,-1,2\}$ |
| $G$ | $[-3,1]$ |

Any two meet, as seen directly from the table. No two points hit all
seven progressions. A hitting pair needs one point $w$ in $W$. In the
following table each indicated triple of members avoids $w$ and has
empty total intersection, so the second point cannot suffice.

| $w$ | Three members |
| ---: | --- |
| $-4$ | $C,D,G$ |
| $-2$ | $A,C,E$ |
| $0$ | $A,B,D$ |
| $2$ | $A,B,G$ |
| $4$ | $A,B,C$ |

Add all progressions of step one or two in $I$ that contain $W$.
Call the resulting family $\mathcal A$. Each new progression meets
every witness. All members are progressions, so every nonempty pairwise
intersection is a progression. Also $I$ itself is present, giving $M=0$.

## Independent relations

Choose any even $a,b$ with $-2m\le a\le-6$ and $6\le b\le2m$.
For $d=1,2$ let $J_d$ be the progression from $a$ to $b$ with step $d$.
Its four versions obtained by deleting neither endpoint, the first, the
last, or both, all contain $W$. If $r$ denotes a row of $[P,\mathbf1]$,
then

$$
r(J_d)-r(J_d\setminus\{a\})-r(J_d\setminus\{b\})
+r(J_d\setminus\{a,b\})=(e_{\{a,b\}},0).
$$

The last coordinate cancels and only the endpoint pair survives.
Subtract the two identities to get a dependence. The $(m-2)^2$
dependences are independent. In any putative nonzero relation among
them, choose a pair of largest span $b-a$ with nonzero coefficient.
The untrimmed step-one row at that pair occurs in no other term with
nonzero coefficient, since a trim would require a larger span and a
step-two row has a different step. This is a contradiction.

It follows that $k\ge(m-2)^2>m$ for $m\ge5$.

The example even admits a compressed extension. Enlarge $\mathcal A$
to an inclusion-maximal pairwise intersecting family of progressions
on $I$. If a member other than $I$ can be replaced by a compatible
nonempty proper subset, that subset must be a progression because it
meets $I$ in itself. It is already present by maximality. For a replacement
of $I$, both single-end trims of $I$ remain as members. Any proposed
subset missing an endpoint is again a progression. If it contains both
endpoints and has size at least four, deleting either endpoint yields a
progression. These two progressions share at least two consecutive points
of the subset, so their steps agree and the subset is a progression.
A triple with both endpoints would need one interior point meeting all
seven witnesses, impossible. A pair is itself a progression. This proves
compression in the sense that any compatible proper replacement is
already present. Adding rows preserves all displayed relations.

## Mixed families

For $1\le t\le m$, add $t$ fresh points immediately to the right of $I$
and, for each such $v$, add the rows

$$
[-2m,-1]\cup\{v\},\qquad [-1,2m]\cup\{v\}
$$

to $\mathcal A$. The two intervals each meet $W$ and all six witnesses,
so intersections with old rows are nonempty progressions. Two new
rows using the same interval and different points intersect in that
interval. Rows using opposite intervals intersect in $\{-1\}$ or in
$\{-1,v\}$. This gives a valid family, now containing nonprogressions.
The only missing pairs are pairs of fresh points.

For $t=1$ the shadow is still full. For $t=m$ we have $n=5m+1$ and
the largest member has $4m+1$ elements. For every $m\ge9$,

$$
k\ge(m-2)^2>\binom m2+\left\lfloor\frac{5m}4\right\rfloor
=M+\left\lfloor\frac{n-1}4\right\rfloor .
$$

## A correction that survives these examples

Let $\ell$ denote the **column** nullity of $[P,\mathbf1]$ after the
zero columns for missing pairs have been removed. Rank-nullity gives

$$
|\mathcal F|=\binom n2+1-M-\ell+k.
$$

The desired unrestricted inequality is equivalent to
$k\le M+\ell+\lfloor(n-1)/4\rfloor$. A proof by circuit counting
therefore needs to account for dependencies between present columns,
or handle the obstructing families separately. In particular the
argument does not reduce to the number of unrepresented pairs.
