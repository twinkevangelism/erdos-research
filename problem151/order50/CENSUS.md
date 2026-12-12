# Order-50 marked-four incidence audit

## Plan for issue #7

The [original target and convention](../PLAN.md) concern globally maximal
cliques of size at least two. In a candidate with free number at most ten
and a marked maximal four-clique, enumerate all multisets of the fourteen
nonempty proper traces on four labelled anchors. Each anchor has at most
seven exterior neighbours. Under the order-28 free-eight threshold, each
three anchors together meet at least 19 of the 46 exterior vertices.

First test a smaller domain with cap two and at least five hits. Include
an all-singleton saturated control and a pair of disjoint doubletons.
Then run the full domain. The direct pass visits masks by decreasing
size and multiplicities from zero up to the remaining capacities, pruning
only an omission whose target exceeds its current hits plus the remaining
capacities of the three relevant anchors. A second pass uses aggregate
deficits and shared-trace multisets, completing the singleton counts
uniquely. Compare exact labelled vectors, all permutation images and
Burnside counts. Record the orbit representatives and integer edge
thresholds in a tab-separated ledger. This checks necessary conditions
on traces independently of any graph-realizability search.

One deterministic Python process, no seed or solver, 60 seconds per pass.
The deficit bounds allow at most four shared traces at full size, from
ten types, and at most two units of deficit on four anchors. Thus fewer
than 16,000 labelled outputs are possible even before individual cuts.
Expect under 100 MiB and a few seconds. Compute the least common lower
bound on saturated residual densities forcing each contradiction under
the selected aggregate inequalities, including all nonempty subsets of
saturated anchors. Retain a separate comparison using deficient anchors.

## Coverage

Let $s_i$ be anchor $i$'s exterior degree, $D=\sum_i(7-s_i)$,
and $p,t$ the numbers of doubletons and tripletons. The three anchors
remaining after one omission form a free set. The exterior vertices
missed by all three are anticomplete to them, so at most 27 can be
missed. From a potential 21 incidences there are at most two units of
loss per omission. Over four omissions each unit of degree deficit costs
three, a pair costs two (when neither endpoint is omitted), and a
triple costs five (two when the fourth anchor is omitted, one otherwise).
Thus

$$
3D+2p+5t\le 8,\qquad z=46-(28-D-p-2t)=18+D+p+2t.
$$

The second equality counts the zero fibre. Every individual deficit
is at most two and some anchor is saturated. These facts justify the
finite bounds of the second enumeration. Each shared trace survives
every omission, hence the hit condition is exactly that the number of
nonzero traces minus the **largest** singleton multiplicity is at least
19. This is checked separately from the aggregate loss inequality.

The [ledger](census.tsv) gives the lexicographically least multiplicity
vector in each orbit. Column one uses masks 1 through 14, with anchor
$i$ represented by $2^i$, $0\le i\le3$. Orbit size counts labellings of
the anchors, with vertices of a trace type indistinguishable.
Both generators return the same **144 distinct labelled vectors**.
The numbers fixed by identity, transposition, double transposition,
three-cycle and four-cycle are respectively 144, 36, 24, 6 and 4.
Burnside gives $(144+6·36+3·24+8·6+6·4)/24=21$ orbits.

| $z$ | Labelled | Orbits | Saturated residual order | Improved density threshold by orbit |
|---:|---:|---:|---:|---|
| 18 | 1 | 1 | 25 | 72 |
| 19 | 10 | 2 | 26 | 77, 78 |
| 20 | 59 | 8 | 27 | 83 (four), 84 (two), 85 (two) |
| 21 | 68 | 8 | 28 | Already impossible |
| 22 | 6 | 2 | 29 | Already impossible |

By [full-support extension](../SHARED_RESIDUALS.md#full-support-residuals),
$R_i=G[Z\cup B_i]$ has free number at most seven, even at a shared
support. Thus the last two rows are excluded immediately by the order-28
threshold. The first three rows describe all incidence possibilities
before imposing edge minimality. No conclusion about graph existence
follows from a vector satisfying these tests.

## Meaning and sharpness of the arithmetic columns

Write $e=e(G[Z])$ and $x_i=e(Z,B_i)$. For nonempty subsets $I$ of the
four anchors let

$$
C_I=10z+\sum_{v\notin Q\cup Z}
   (|I\cap T_v|-1)_+\min(7,10-|T_v|),
$$

where $T_v$ is the anchor trace of $v$. The sum of degrees on $Z$
counts each actual crossing once. Its repetitions in the selected
supports are bounded by the correction above since $v$ has degree at
most seven in every residual containing it and at most ten overall.
Consequently $2e+\sum_{i\in I} x_i\le C_I$.

For an anchor of deficit $d=7-s_i$, let $m_d$ be $0,2,5$ for $d=0,1,2$.
At most $m_d$ zeros miss the entire support. Otherwise they supply
a free $(d+1)$-set anticomplete to the free neighbourhood of the
anchor. Here any three vertices contain a free pair, and six contain
a free triple (a graph of free number at most two has maximum degree
two, so a triangle is a component, and the triangle-free case uses
$R(3,3)=6$). For each slot, the zeros using just that slot of this
support are free inside its open neighbourhood. They can join the
anchor neighbourhood minus that slot, bounding their number by $d+1$.
Counting the other users twice gives

$$
x_i\ge h_i=\max\{z-m_d,\ 2(z-m_d)-(d+1)s_i\}.
$$

At a saturated anchor this gives $2z-7$. A common edge lower bound
$L$ on the saturated residuals of order $z+7$ gives the additional
inequality $2e+x_i\ge2L-49$ by summing residual degrees on $Z$ and
allowing at most $7·7$ on the support.

For the columns `e_sat,L_sat`, set $A_I=C_I$. For `e_all,L_all`,
subtract $\sum_{i\in I:s_i<7}h_i$ from $C_I$ to obtain $A_I$.
Let $k_I$ count saturated anchors in $I$. In either case the largest
edge count allowed by these attachment inequalities and the first
integer $L$ forcing a contradiction are

$$
E=\min_I\left\lfloor\frac{A_I-k_I(2z-7)}2\right\rfloor,
\qquad
L_* = 1+\left\lfloor\frac{
2E+49+\min_{I:k_I>0}\left\lfloor(A_I-2E)/k_I\right\rfloor}2\right\rfloor.
$$

Indeed, for a fixed $e$ the common crossing lower bound
$\max(2z-7,2L-49-2e)$ must fit every budget with $k_I>0$.
After adding $2e$ the cap $\lfloor(A_I-2e)/k_I\rfloor$ becomes
nondecreasing, so the most permissive choice is $e=E$.
Conversely the formal crossing variables can all take their lower
bounds at $E$ for $L=L_*-1$. The checker also scans all
$0\le e\le\binom z2$ at both adjacent values of $L$.
The sharpness is relative to these inequalities, which omit constraints
such as actual slot compatibility. The last two table rows carry
arithmetic columns in the ledger for reproducibility only.

## Replay

From the repository root, using Python 3.13.5, the pilot completed in
0.035 s with 14 labelled vectors and four orbits. The full generation
and independent replay each took about 0.49 s. All ranges completed.
The pilot initially exposed a missing final hit check in the direct
pass, since unused capacity cannot count as actual hits. The corrected
pass requires the final hit totals explicitly.

```sh
timeout 60s python3 problem151/order50/census.py --pilot
timeout 60s python3 problem151/order50/census.py
```

The second command regenerates and checks the entire ledger. Use
`--print` to emit the regenerated TSV on standard output.
