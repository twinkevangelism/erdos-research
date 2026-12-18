# Four necessary traces at order 16

Let $F$ satisfy the hypotheses of [KERNEL16.md](KERNEL16.md), including
$|F|\ge125$. Use the same zero-based indexing. For a covered seven-term
progression $Q=I(s,7,d)$, where $d=1$ or $2$, consider the four traces

$$
 I(s,6,d),\qquad I(s+d,6,d),\qquad I(s,4,2d),\qquad I(s,3,3d).
$$

A trace occurs if it is exactly $S\cap Q$ for some $S\in F$.
Write $P_4$ for the covered seven-term progressions with all four
traces, and $b$ for the number of covered pairs. Then

$$
 |F|\le 1+b+|P_4|.
$$

In particular a family of size 125 would need at least four progressions
with all four witnesses. At equality in $|F|\le121+|P|$, all four traces
must occur for **every** covered seven-term progression.

## Additional configurations

We use the size and pair bounds in KERNEL16.md, its two excluded
configurations and the [ten-term checks](ELEVEN.md#ten-term-intervals)
excluding interval starts $0,1,5,6$. The following collections of
actual members are also impossible.

* $I(s,10,1)$ and $I(s+j,2,3)$ for $s=2,3,4$ and $j=0,6$.
* $I(s,7,1)$ and $I(s+2,2,2)$ for $0\le s\le9$.
* $I(s,7,2)$ and $I(s+j,2,4)$ for $0\le s\le3$ and $j=0,4,8$.
* For $0\le s\le3$, both $I(s,7,2)$ and $I(s,5,3)$ together with all
  their endpoint trims. For each of the two progressions take all four
  choices of deleting or keeping each endpoint independently. This gives
  eight prescribed members.

The [root search](sparse16.cpp) keeps the prescribed members and
enough others to reach 125. A common point is impossible by the
[starred bound](STAR.md). Reflection lets the mask of the first
prescribed member be at most its reflection. This gives respectively
4, 5, 6 and 2 tests, including both orientations of the first case
when $s=3$. The candidates have size two through ten and meet every
prescribed member in a nonempty AP. If a pair is prescribed the other
candidates must have size at least three. As in
[PROFILE_REFINEMENT.md](PROFILE_REFINEMENT.md), two pair candidates
are incompatible, and the omission bound allows at most one pair.
The search uses the clique engine of [profiles16.cpp](profiles16.cpp)
with no profile or trace requirements and no required long members.
All 17 tests closed in 62,983 nodes, with at most 15,495 candidates.

## A smaller matrix on the AP rows

From $[\mathbf1,T_1,T_2,T_3,T_4]$ delete the two sparse columns
$I(s,4,2d)$ and $I(s,3,3d)$ for each of the fourteen possible $Q$.
These 28 columns are distinct, leaving 200. The AP members of $F$
have independent rows even in this smaller matrix.

The [modular check](sparse16.py) establishes this statement over
the field of order 1013. Start with the 166 possible AP rows of
lengths three through nine plus the three remaining intervals of
length ten, for 169 rows in total. Run one case with no
pair and one for each possible pair member. In a pair case omit
rows disjoint from the pair or forbidden together with it. Ordinary
elimination tracks each row operation on an appended identity matrix.
The relations from rows reduced to zero form a basis for the left
kernel.

At a node take the union of the supports of the current basis.
If it contains a disjoint pair of rows, a forbidden pair or one
of the forbidden eight-row collections, some coordinate of this
collection must be absent in any relation supported on actual members.
Branch over all choices of that coordinate. Impose its vanishing by
pivoting on any basis vector nonzero there, eliminating the coordinate
in the others and dropping the pivot vector. This gives a basis of
the restricted kernel. A zero kernel closes the node. A nonzero
kernel without any available obstruction would be a verification
failure. Every branch closed. Independence modulo 1013 implies
independence over the reals by a nonzero minor on the actual rows.

## Cancellation

Every nonempty trace on $Q$ is an AP by KERNEL16.md. For each of
the four listed traces $U$, the only APs between $U$ and $Q$ inclusive
are $U$ and $Q$. For the two sparse traces the endpoints are fixed
and the step in units of $d$ must divide 2 or 3 respectively.
Thus if $U$ is missing, its containment column equals that of $Q$.

Choose one missing trace for each $Q\notin P_4$ that is covered.
A sparse trace determines $Q$ uniquely. For two progressions using
the same six-term trim, assign the six-term column to one and the
eight-term union column to the other, as in KERNEL16.md. This gives
distinct matching columns on the opposite side of the signed identity.
Cancel the matching outer products. A left kernel vector of the
remaining positive columns vanishes on non-AP rows by the diagonal
term and annihilates all remaining negative columns. These columns
together with the remaining positive ones include the 200-column
matrix above, allowing zero columns. Independence on the AP rows
forces the vector to vanish. Counting the nonzero positive columns
proves the bound.

## Replay

First reproduce KERNEL16.md and the ten-term interval checks in
ELEVEN.md. Then run

~~~sh
python3 -OB sparse16.py
g++ -std=c++20 -O3 -march=native -pthread -Wall -Wextra -pedantic sparse16.cpp -o sparse16
./sparse16
~~~

The modular check reports 121 pair cases, 200 columns and 37,307
support nodes. The single-threaded C++ check reports the totals above.
These are computer-assisted checks, with no Lean verification claimed.
