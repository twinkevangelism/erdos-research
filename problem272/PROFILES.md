# An order-16 upper bound via seven-term progressions

**Computer-assisted claim.** Let $t(16)$ denote the largest size of a
family of distinct subsets of $[16]$ whose distinct members have
nonempty arithmetic progression (AP) intersections. Singleton and
two-point intersections are allowed. Then $t(16)\le131$.

The [lower construction and further profile checks](PROFILE_REFINEMENT.md)
include a 124-member witness. The subsequent
[trace calculation](TRACE_SEARCH.md) gives $t(16)=124$.
The seven-term profile idea
and the signed-rank input are due to
[Cameron-Lyons](https://github.com/Cameron-Lyons/formal-math-lab/blob/38106d72c9812c4edcfb8de714539c71d40d2506/erdos/272-ap-intersections/sixteen/notes/signed-rank.md).
Here the [large-member and intersection calculation](LARGE16.md)
permits a simpler rank expression and a search for a smaller target.
The graph search branches directly on missing witnesses and the
number of required long progression members.

## Signed rank

Suppose there is a family of at least 132 members. Pass to exactly
132 before recording any profile. The [fixed-centre theorem](STAR.md)
rules out a common point, so no singleton is a member. By
[LARGE16.md](LARGE16.md), members have size at most 11, no member is
an eleven-term AP and intersections of distinct members have at most
nine terms. This argument does not need the additional size-11 sweep.

For a nonempty set $S$, write $a_j(S)$ for the number of $j$-term APs
contained in it. Define

$$
q(S)=\binom{|S|-1}{2}-a_3(S)-a_4(S)-a_6(S)+a_7(S)-a_8(S).
$$

The [finite rank check](profile_rank.py) enumerates all APs of lengths
2 through 10 by first term and positive difference, with singletons
added separately. For each of the 63,012 nonempty masks of size at
most 11 apart from the six eleven-term APs, it checks that $q$ is
zero on APs and strictly positive on non-APs.

For $1\le j\le8$ let $T_j$ have a row for each member and a column
for each $j$-term AP, with entries indicating containment. Set
$D=\operatorname{diag}(q(S))$ on family members. The preceding
calculation on members and intersections gives

$$
\mathbf1\mathbf1^\top+T_2T_2^\top+T_7T_7^\top
=D+\sum_{j\in\{1,3,4,6,8\}} T_jT_j^\top .
$$

Indeed $1+\binom{s}{2}-s=\binom{s-1}{2}$ and every off-diagonal
intersection is an AP. Adjoin to $[\mathbf1,T_2,T_7]$ a unit column
for each family member that is a nine- or ten-term AP. The resulting
matrix has independent rows. To prove this, take a real left kernel
vector $z$. The identity forces every coefficient on a non-AP to
vanish and $z$ to annihilate all five matrices on the right. The unit
columns kill nine- and ten-term AP coefficients. It remains to rule
out dependence on AP rows of lengths two through eight.

Here are the details of this last step, adapting the
[order-15 proof](residual/README.md). On all AP rows of lengths
three through eight the check computes full row rank 158 for
$[\mathbf1,T_1,T_2,T_3,T_4]$ modulo 1009, hence over the reals.
The pair members are pairwise intersecting and therefore lie in a
triangle or a star. Indeed a pair avoiding the centre of two incident
edges must join their leaves, and only the three triangle edges meet
all three. A single pair or the empty list also lies in a star.
Every one of 560 triangle extensions has full row rank by the check.

For each possible centre $x$, adjoin all 15 pair rows through $x$.
Put $r=\lfloor\min(x-1,16-x)/2\rfloor$. The computed nullity modulo
1009 is $\max(0,r-1)$, an upper bound over the reals. For
$1\le d\le r$, let $A,B,C,D',E$ be the five points of a step-$d$
progression centred at $C=x$. Concatenation below denotes the row
of that set of letters. The check verifies that

$$
W_d=ABCD'E-ABCD'-BCD'E+BCD'-ACE+AC+CE
$$

has value one in the constant column and column of point $x$, and
zero elsewhere in these five blocks. Hence $W_d-W_1$ for $d>1$
span the real kernel, by independence on the five-term coordinates.

Extend $z$ by zeros on absent rows. In a nonzero combination choose
the smallest $d$ with nonzero coefficient on $W_d$. The five-term
row, its two pairs $AC,CE$ and its middle triple $BCD'$ must all
be family members. The middle triple could otherwise cancel only
with the sparse triple of step parameter $d/2$. Some member misses
$C$ and must meet both pairs, hence contains $A,E$. It must meet
the middle triple as well, hence contains $B$ or $D'$. Its intersection
with the five-term row cannot be an AP since it contains the endpoints
and a neighbour of an endpoint while missing the centre. This proves
independence.

## Profiles and completion search

The profile $P$ consists of the seven-term APs contained in at least
one member. There are ten of step one and four of step two. Let $l$
be the number of actual nine- or ten-term AP members. Counting nonzero
columns in the independent matrix gives

$$
132\le 121+|P|+l .
$$

For a fixed $P$, a nine- or ten-term AP is eligible only if all its
seven-term AP subsets belong to $P$. Let $b(P)$ count those eligible
APs. Thus $b(P)<11-|P|$ excludes a profile, and every remaining
profile needs at least $11-|P|$ actual long AP members.

If $Q\in P$ has owner $A\supseteq Q$, the trace on $Q$ of every member
$S$ is empty or an AP. For $S=A$ this is immediate. Otherwise
$S\cap Q=(S\cap A)\cap Q$, and an intersection of two APs is empty
or an AP, being a residue class restricted to an interval whenever
the intersection has at least two points.

The [C++ verifier](profiles16.cpp) indexes the 14 progressions by
increasing mask, with bit $i-1$ representing point $i$. It loops over
all subsets of these 14 indices and keeps the smaller profile mask
under reflection, including ties. For each profile surviving rank
exclusion it takes every mask of size two through eleven other than an
eleven-term AP, discarding masks containing an unlisted seven-term AP
or failing any required trace. Distinct vertices are adjacent exactly
when their intersection is a nonempty AP of at most nine terms.

The search for a 132-clique uses the colouring, branching and
omission bounds of [the order-16 calculation](LARGE16.md) with 132
in place of 125. It has two further necessary tests.

* For each listed progression not yet covered, some future member
  must contain it.
* If fewer than $11-|P|$ long AP members have been chosen, the
  remaining candidates must contain at least the deficit in such rows.

A failed requirement rejects the branch. Any requirement still
outstanding supplies a branching set, because some row from that
set must be selected. The verifier may branch on the smallest such
set if it has at most 80 candidates, including the omission sets in
this comparison. Otherwise it branches on the uncoloured vertices.
An accepted nonstarred clique would stop the verifier even if a
last outstanding witness had not been selected. This conservative
leaf test cannot cause a false exclusion.

## Replay

First reproduce the [large-member and intersection bound](LARGE16.md).
Then run these commands from this directory.

~~~sh
python3 -OB profile_rank.py
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic profiles16.cpp -o profiles16
./profiles16
~~~

Of 8,256 reflection classes, 6,374 are excluded by rank and 1,882
by graph search. The numbers searched by profile size are as follows.

| Size | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Profiles | 25 | 94 | 487 | 559 | 478 | 182 | 49 | 7 | 1 |

The verifier checks both the total and the number searched. The full
replay visited 3,825,471 search nodes and the largest candidate list
had 6,521 vertices. An initial run with a 300,000-node limit per
profile excluded 1,881 profiles and left mask 10943 unresolved.
Its separate unrestricted run rejected it in 323,568 nodes. The
subsequent full replay used no time or node cutoff and took about
221 seconds. The original calculation used Python 3.12 and MinGW
GCC 16.2.0 on Windows x86-64 on one thread.
This is a computer-assisted bound with no Lean verification or claim
of priority.
