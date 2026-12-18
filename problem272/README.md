# Erdős 272 · What forces a common point?

[General deletion bound](FOLLOWUP.md) · [Order 15 and structural results](FRONTIER.md) · [Remaining cases](residual/README.md) | [Joint counts and order 16](overlap/README.md)

**On 16 points the unrestricted maximum is 124**, by a
[computer-assisted argument for review](TRACE_SEARCH.md). This
determines the value without classifying the maximizing families.
For $n\ge50$ the [exception bound](EXCEPTIONS.md) proves the proposed
upper bound if all but at most $\lfloor(n-1)/4\rfloor$ of the
non-AP members share a point. The all-order question remains open
in this work.

**On 14 points, every valid family of 93 or more members has a common
point. There is a 92-member family with no common point.** This is a
computer-assisted finite result. The analogous threshold at 13 is 80.
The unqualified maxima 82 and 95 have prior reports, as does the
nonstarred value 79. See [sources and priority limits](SOURCES.md).
No proof of the whole Erdős problem is claimed.

Here $t(n)$ maximizes the number of distinct subsets of $[n]=\{1,\ldots,n\}$
whose pairwise intersections are nonempty arithmetic progressions (APs).
Write $t_{\rm ns}(n)$ for the maximum with empty total intersection. A
starred family is any family with a common point.

| $n$ | $t_{\rm ns}(n)$ | First size forcing a common point | $t(n)$ | Centres at $t(n)$ | Labelled maximizers |
| ---: | ---: | ---: | ---: | :--- | ---: |
| 13 | 79 | 80 | 82 | 7 | 5 |
| 14 | 92 | 93 | 95 | 7 or 8 | 10 |

## Proof and scope of the evidence

1. **Lower bounds.** Fix $m=7$. Take all pairs and triples through $m$
   and add $[n]\setminus\{m\}$. This is Albayrak's complement construction.
   The first part meets pairwise in one or two points, and the final set
   meets each member in its one or two other points. The total intersection
   is empty. The size is $(n-1)+\binom{n-1}{2}+1=1+\binom n2$.
   For the starred witness use the singleton instead of the complement.
   For each $d=1,2,3$ remove triples with offsets $(-2d,0,d)$ and
   $(-d,0,2d)$ from $m$. Add the five-point window with offsets
   $-2d,-d,0,d,2d$ and its two four-point endpoint trims. These are
   exactly the two forbidden triples per step, and two windows or trims
   intersect in APs through $m$. Each step gains one member. This is
   Szabó's construction. [witnesses.py](witnesses.py) and the separate
   [checker.py](checker.py) validate the archived masks by direct set
   intersections, including all 3,321 pairs for size 82 and 4,186 for 92.
2. **No common point.** [SHORT.md](SHORT.md) proves by incidence rank
   that a larger family than the complement construction must have a
   member containing a seven-term AP. The diagonal inequalities use the
   small exhaustive check [check_short.py](check_short.py). Retaining
   that member and one omission witness for each point, then padding,
   gives exactly 80 or 93 members. [CERTIFICATES.md](CERTIFICATES.md)
   proves the disjoint root reduction and search rules. The two
   [replayed proof streams](evidence/replay.log) exclude all such choices,
   including families with two-element members. No result on stars is used
   in these exclusions. During a separate review on 12 December 2026,
   an independently implemented reader checked 1,043,074 nodes at order
   13 and 20,431,666 at order 14. The [reproduction instructions](CERTIFICATES.md)
   use the verifier included here.
3. **Common point.** [STAR.md](STAR.md) gives a self-contained written
   proof of the fixed-centre upper bound in Yang's framework. The largest
   possible value is $B(n)=1+\binom n2+\lfloor(n-1)/4\rfloor$.
   It gives 82 and 95. Combining with step 2 proves the unrestricted
   maxima and forces every maximizer to be starred. Neither an asymptotic
   estimate nor Yang's starred theorem alone gives this conclusion.
4. **Equality cases.** [CLASSIFICATION.md](CLASSIFICATION.md) gives
   a written classification and product formula for **starred** families
   of size $B(n)$ for every $n\ge5$, building on previous partial
   classifications. The count is unconditional within that class. Steps
   2 and 3 allow us to count unrestricted maximizers at 13 and 14.
   [classify.py](classify.py) generates every listed construction through
   20 and tests them directly. The general argument does not extrapolate
   from these finite tests.
5. **Independent unrestricted decision.** [SEARCH.md](SEARCH.md)
   documents a second route to $t(13)=82$ through a full 83-clique
   exclusion. This run uses neither the rank bound nor Yang's theorem.
   Independent Python code audits every root and samples search trees
   at 13. The full nonstarred certificates in step 2 are replayed in
   their entirety. Unrestricted controls at 9–12 returned 39, 48, 58, 69.
   [PREDICTIONS.md](PREDICTIONS.md) records the checker's pre-run
   predictions. Full small-order clique enumeration at 1–6 gives
   1, 2, 4, 7, 12, 17.

## Graph equivalence with the pinned statement

For $n\ge1$ put a vertex at every nonempty subset of $[n]$. Bit $i-1$
represents $i$. Two different vertices are adjacent exactly when their
bitwise AND represents a nonempty AP. The pinned
`Set.IsAPOfLengthWith` requires cardinality equal to the specified length
and equality with the set of terms $a+jd$ for $0\le j<\ell$, over the
naturals. A finite intersection forces finite length. For positive length
a zero step can only realize a singleton. For at least two elements the
step is positive, so sorting gives constant consecutive gaps. Conversely
a nonempty sorted list with constant gaps gives the progression starting
at its first term. Any singleton or two-element set qualifies. No vertex
has a loop. A member itself need not be an AP.

The distinct-pair quantifier in `Erdos272.IsArithInterSet` is exactly
the clique condition on these vertices. A family containing the empty
set and any other member would have empty pairwise intersection for
that pair. Thus only the singleton family consisting of the empty set
is lost, and its size is realized by the vertex $\{1\}$. The empty
family gives the empty clique. Lifting subsets to vertices or forgetting
the membership proofs preserves every cardinality. Hence
$t(n)=\omega(G_n)$, and an exclusion of a $k$-clique bounds all sizes
by $k-1$. At 13 there are 8,191 vertices and 11,707,547 undirected edges.

[Graph.lean](Graph.lean) and [Structural.lean](Structural.lean)
formalize reductions. The [root audit](LEAN.md) checks 19 declarations.
A [separate Lean audit](deletion/DELETION.md#lean-check-and-its-scope)
verifies the complement construction for every $n\ge3$ and a conditional
counting result. The finite upper bounds rely on computation.

## Reproduce

From the repository root, an immediate check of the two lower bounds and
the finite premise for the rank argument takes only the standard library.

```sh
python3 -OB problem272/witnesses.py
python3 -OB problem272/check_short.py
```

Check file integrity with `sha256sum -c problem272/evidence/SHA256SUMS`.
For the full nonstarred replay and other checks, run
`JOBS=4 bash problem272/verify.sh`. To regenerate both compressed archives'
raw contents use `JOBS=4 bash problem272/regenerate.sh`. See
[CERTIFICATES.md](CERTIFICATES.md) for individual commands, versions,
runtimes, unsuccessful attempts and the trust boundary. [SEARCH.md](SEARCH.md)
has the independent unrestricted regeneration commands.

For the two 15-point certificates, the quick checks verify the file
digests and finite prerequisites. Remove `--quick` from both commands
to compile the C++20 checkers and replay the exclusion trees.

```sh
python3 -OB problem272/order15/verify.py --quick
python3 -OB problem272/residual/verify.py --quick
```

## Remaining obstacle

On 15 points the complement construction gives 106 members without a
common point. Two further searches show that a family of 107 without a
common point must have [all members of size at most nine](order15/README.md)
and [no member containing a nine-term AP](residual/README.md).
The [remaining cases](FRONTIER.md) are open.

The original diagonal check counts 1,712 possible first members at 15,
or 876 after reflection. At 16 there are 3,839 before reflection and
1,928 after. Run `python3 -OB problem272/next_roots.py` for the
[partition counts](evidence/next.log). This script only counts roots.
The short-row argument does not control
the extra diagonal and off-diagonal terms once long progressions occur.
In particular it cannot be used to infer a sharp bound for every $n$.
For unrestricted order 16 the starred formula supplies 124 as a lower
bound, with no unrestricted upper bound of 124 claimed here.
