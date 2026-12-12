# A mixed case with two residue witnesses

**Corollary for review.** Let $n\ge500$. Let $\mathcal F$ consist of
distinct subsets of $[n]$ with empty total intersection whose pairwise
intersections are nonempty arithmetic progressions (APs), allowing one
and two terms. Fix $c$, translate it to zero, and suppose every member
missing zero is an AP. Among these avoiders let $D_0$ be the set of
steps with residue zero and $D_1$ those with nonzero residue. Suppose
both are nonempty and the following hold.

1. No element of $D_0$ divides an element of $D_1$.
2. There are integers $r,s\ge2$, possibly equal, such that every element
   of $D_1$ is divisible by $r$ or $s$. For each of $r,s$ there is an
   avoider missing all multiples of that integer.

Then $|\mathcal F|\le1+\binom n2$. Condition 2 holds automatically
when there are at most two unaligned steps, by taking those steps as
the two integers and repeating one if necessary.

## Proof

Use the notation of [MAXIMAL_GCD](MAXIMAL_GCD.md), with
$P=\max D_0$. All aligned avoiders lie on the same side by intersection.
Reflect to make it the positive side, so $k\le B/P$ for the least size
$k$ of any avoider. Also $P\ge2$ by condition 1. When $k\le15$ the
global AP count and pair matching in the tail argument there give
the result. Assume $k\ge16$.

Each rooted non-AP has a defective pair whose gcd is outside $D_1$.
Indeed it must contain a nonmultiple of each of $r,s$ since it meets
both witnesses. Hence it has a pair of distinct nonzero offsets with
gcd divisible by neither, adjoining any other nonzero offset if the
witness hits coincide. Choose such a pair with least gcd $g$. If its
hull is filled it supplies an offset of magnitude $g$. Pairing that
offset with any other nonzero offset gives a gcd dividing $g$, still
divisible by neither $r$ nor $s$. Thus every point is a multiple of
$g$. Pair the offset of magnitude $g$ with an extreme beyond a missing
grid point to get a defective pair of gcd $g$. This is the two-witness
argument of [STRADDLING](STRADDLING.md) and uses no primality assumption.

Now assign each rooted non-AP to the **largest defective gcd outside
$D_1$**. With the same primitive-pair budgets $K$ and excesses $E_d$
as in MAXIMAL_GCD, consider the three possible types of step.

* For $d\in D_0$ every defect in an assigned trace is still primitive.
  Indeed an imprimitive defect there would give a larger defective gcd
  divisible by $d$, which by condition 1 cannot belong to $D_1$.
  Hence the full local estimate $E_d\le15$ applies.
* For $d\in D_1$ there is no assigned row, and no rooted AP of this
  step can meet an unaligned avoider of the same step. The avoiders
  of this step are pairwise intersecting intervals on a single line
  with at most $\lfloor A/d\rfloor+\lfloor B/d\rfloor+2$ points.
  Their count is at most $K$ by the long-avoider comparison in
  [TRANSVERSALS](TRANSVERSALS.md) for minimum length six. This
  comparison only bounds interval counts. Thus $E_d\le0$.
* Otherwise the inactive-step argument of MAXIMAL_GCD gives $E_d\le0$.
  It only needs one private primitive defect per assigned row, present
  by assignment. The rooted triple on the negative good pair misses
  every aligned avoider and pays for any starred deficit.

Therefore $v+\sum_d E_d\le k+15P\le n$ by the same tail inequality
in MAXIMAL_GCD. This proves the claimed bound.

The finite dependencies are the local estimates of MAXIMAL_GCD and the
long-avoider comparison of TRANSVERSALS. The proof does not cover an
aligned step dividing an unaligned one, in particular when step one is
present alongside unaligned steps.
