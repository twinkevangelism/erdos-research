# Erdős 272 on 15 points with all members of size at most nine

Consider a family of distinct subsets of [15] with empty total intersection.
Each intersection of two distinct members must be a nonempty arithmetic
progression (AP), allowing one or two terms. Assume every member has
size at most nine.

**If a member is a nine-term AP, the family has at most 106 members.**
This is a computer-assisted bound. Together with the separate large-member
exclusion, it leaves families with no covered nine-term AP. The rank test
below gives a further necessary condition for a counterexample. These
calculations do not settle the unrestricted nonstarred maximum.

## Computational exclusion of a nine-term member

If a family has more than 106 members, keep a nine-term member, one member
avoiding each point and enough other members to reach 107. A singleton
would force a common point, so all sizes lie in [2,9].

Represent a set by a bit mask, bit i standing for point i+1. The seven
nine-term APs have step one. Order their masks increasingly as roots
0 through 6. Give all other sets rank 7. Orient the family or its
reflection so its earliest root has the lesser rank, allowing ties.
A root r that reflects to an earlier one can be skipped. All other members
must have rank greater than r and reflected rank at least r. Each must
intersect the root in an AP. Among these candidates put an edge exactly
when the intersection is a nonempty AP.

| Root rank | Mask | Tree nodes |
| --- | ---: | ---: |
| 0 | 511 | 660,821 |
| 1 | 1,022 | 897,232 |
| 2 | 2,044 | 1,595,183 |
| 3 | 4,088 | 892,532 |
| 4–6 | Reflections | 0 |
| Total | | 4,045,768 |

### Fixed-centre bound

Fix x. For members of size at least three through x, use 91 possible
labels, one for each pair outside x. For a non-AP S choose a pair {a,b}
in S outside x such that no AP subset of S contains x,a,b. The direct
test in star15.py verifies such a pair exists for every eligible S. No
other member through x can contain this pair, since its intersection
with S would be a forbidden AP. Separately match the APs through x of
size at least three to distinct pairs in them outside x. The program
checks a matching leaving at most floor(min(x−1,15−x)/2) unmatched, even
allowing all sizes through 15. Therefore at most

    C(x) = 91 + floor(min(x−1,15−x)/2)

members of size at least three contain x.

At a search node let q chosen members omit x, let I be their intersection
(take the 14 other points if q=0) and let a candidates omit x. Every pair
member containing x must have its other point in I. The final family size
is at most q + |I| + C(x) + a. If q + |I| + C(x) < 107, an additional
omission is mandatory. If even the bound adding a is below 107, the node
closes.

### Replay rules

The stream contains four records in root order. Each starts with a
permutation of the permitted candidate masks as little-endian uint16.
The checker independently constructs the candidate set and verifies the
permutation, then reads one byte per tree node in preorder. Write h for
the number of further vertices needed.

- 0 checks fewer than h candidates.
- 1 checks that h−1 greedy independent classes cover the candidates.
- 2 branches on vertices outside those classes. Every h-clique meets them.
- 3 checks a common point in the chosen members and all candidates, or in
  the chosen members alone if h=0.
- 4–18 branch on candidates omitting a currently common point x.
- 19–33 branch on candidates omitting x after checking the mandatory
  omission bound.
- 34–48 check that even all a remaining omissions are insufficient.

In each point range the first tag refers to x=1. Process branch vertices
in descending permutation index. Remove each vertex, then recurse on
its remaining neighbors. This partitions completions by their first
branch vertex and preserves the candidates outside the branch list.
Reaching size 107 without a common point rejects the certificate.
Premature EOF and trailing data also cause rejection.

Replay checked 3,276,699 coloring leaves, 2,532 common-point leaves and
766,537 branch or quota tags. The decompressed stream has 4,086,160 bytes
and SHA-256 a10aabbbfeaecf3687bd5ca73afb8163d6c63fd3988135fd931a7df1f06c22c3.

## Further reduction when no nine-term AP is covered

Here is a separate finite rank argument for the remaining families. Its
main consequence is that a counterexample requires a covered seven-term
AP Q for which **both** six-term endpoint trims have a witness containing
the trim but missing the other endpoint of Q. A quantitative requirement
on the owners of Q follows below. In particular a seven-term AP covered
only by a single non-AP member can be discarded. No injective assignment
of seven-term APs to their trims is required.

For each nonempty S let $a_j(S)$ count j-term APs in S. Set

$$
D(S)=\binom{|S|-1}{2}-a_3-a_4-a_6,\qquad
q(S)=D(S)+a_7-a_8.
$$

The script residual.py checks all 27,823 nonempty subsets of [15] of
size at most nine. It verifies that $q=0$ on APs, and that on non-APs
$D>0$ and $(a_7,a_8)$ belongs to $\{(0,0),(1,0),(2,1)\}$.

Let $P,V,T_j$ be row incidence matrices with rows the members and
columns indexed by pairs, points and j-term APs, respectively. A
column entry is one precisely when the indexed set lies in the member.
By evaluating entries on intersections,

$$
PP^\top+\mathbf1\mathbf1^\top
=VV^\top+T_3T_3^\top+T_4T_4^\top
+\operatorname{diag}(q(S))+T_6T_6^\top-T_7T_7^\top+T_8T_8^\top .
$$

Indeed $q$ vanishes off the diagonal since distinct intersections
are APs. Ignore zero columns.

### Cancellations and the residual test

First cancel each seven-term column occurring only in a single non-AP
row S against one unit of its diagonal. If two such columns occur in
the same S, they are the two windows of its eight-term AP. That
eight-term column is identical to both, so cancel one against it and
only one against the diagonal. Denote the remaining diagonal by
$q'(S)$. It is still strictly positive for non-APs.

For every remaining Q having an endpoint trim with the same incidence
column, choose one such trim. If two distinct Q use the same trim,
every row containing the trim contains the union of both extensions,
an eight-term AP. The eight-term column coincides with both seven-term
columns. Cancel one with the six-term column and one with this
eight-term column. A trim has at most two extensions and the eight-term
AP determines its shared trim. An eight-term column used in the first
step had both windows discarded, so it cannot be used again.

One may also cancel remaining equal seven- and unused eight-term columns
in pairs. Let R be the seven-term APs still present, $g_Q$ the column
for Q and $d(S)$ the number of Q in R covered by S. For each Q in R set

$$
L_Q=\sum_{S\supseteq Q}\frac{d(S)}{q'(S)}
$$

with value infinity if any owner S is itself an AP. **A family of size
at least 107 must have some Q in R with $L_Q\ge1$.** Hence both trims
must have the asserted witnesses, and Q must itself be an AP member,
lie in an eight-term AP member, or have several non-AP owners with
sufficient total weight. For example, when Q has only two owners,
both non-APs containing no other seven-term AP, and one has score at
least three, their total is at most 1/2 + 1/3 and Q cannot serve.

To prove this claim, assume all $L_Q<1$. By weighted Cauchy–Schwarz,

$$
(g_Q^\top z)^2\le L_Q
\sum_{S\supseteq Q} q'(S)z_S^2/d(S).
$$

Sum over Q. The negative terms consume strictly less than the remaining
diagonal on any vector with a nonzero non-AP coordinate. This also holds
if R is empty. A family with at least 107 members has a nonzero left
kernel vector z for $[P,\mathbf1]$ since this matrix has only 106 columns.
The identity forces z to be supported entirely on APs and to annihilate
$V,T_3,T_4$. There are no singleton members and no nine-term AP rows.
The next check proves such z cannot exist.

### Independence of the supported rows

Consider the matrix $[\mathbf1,V,P,T_3,T_4]$ on all possible AP rows
of lengths three through eight. The finite check gives full row rank
136 modulo 1009, hence also over the reals by a nonzero minor. Any pair
members are pairwise intersecting. Thus they lie in a star or triangle.
Indeed two intersecting pairs give a centre, and a pair avoiding that
centre must join the two leaves, forcing the triangle. For each of 455
possible triangles, adjoining all three pair rows still gives full rank.

For each centre x, adjoin all 14 pair rows through x instead. With
$r=\lfloor\min(x-1,15-x)/2\rfloor$ the same finite calculation gives
nullity $\max(0,r-1)$ modulo 1009, an upper bound on real nullity.
For $1\le d\le r$ write $A,B,C,D,E$ for the five-term AP of step d
centred at $C=x$. The signed row combination

$$
W_d=ABCDE-ABCD-BCDE+BCD-ACE+AC+CE
$$

has value one in the constant and point-x columns and zero in all
others, as the script also checks directly. Here a string denotes the
row of the set of its letters. Differences $W_d-W_1$ for $d>1$ are
independent by the five-term coordinates. They thus span the entire
real row kernel.

Extend z by zeros to all these AP and star rows. In a nonzero combination
of the $W_d$, take the smallest d with nonzero coefficient. The five-term
row, its two pairs AC and CE, and its middle triple BCD all have nonzero
coefficients. The only other possible contribution to BCD would be the
sparse triple from step d/2. All four sets are therefore family members.
Some family member misses C. Meeting both pairs forces it to contain
A and E. Meeting the middle triple forces it to contain B or D as well.
Its intersection with the five-term row cannot be an AP, since it has
both ends and an interior neighbor of an end but misses the centre.
This contradiction proves independence on the family.

## Reproduce

Run from this directory with Python 3.10+ and a C++20 compiler called
g++ or identified by the CXX environment variable.

~~~sh
python3 -OB verify.py --quick
python3 -OB verify.py
python3 -OB verify.py --regenerate
~~~

Quick mode runs the finite diagonal, rank and fixed-centre checks and
verifies the decompressed certificate size and SHA-256. Default mode
also compiles and runs the independent replay. Regeneration additionally
repeats the search and compares every byte. Allow several minutes for
replay and longer for regeneration.

The original 12 December 2026 run used MinGW GCC 16.2.0 with C++20,
-O3 and -march=native on Windows x86-64, Python 3.12 and one search
thread. The C++ files adapt problem272/core.cpp and problem272/replay.cpp.
The generator initially listed eight-term roots after the seven nine-term
roots, but ran only ranks 0–6. Removing the unused later roots preserves
all candidate tests and the local ordering. The original search and
independent replay completed. The packaged verification and a full regeneration both passed.
The regenerated stream matched all 4,086,160 bytes. Earlier small-size pilots on seven-term and nine-point roots were
incomplete and form no part of this certificate. The rank argument uses
the [score](../score-nine.md) and [signed windows](../score-extension.md)
of the accompanying research on problem 272.
No formal Lean proof or priority claim is made.
