# A connectivity restriction for WOWII 199

**Written lemma for review.** A counterexample of connectivity $k\ge2$
must have at least $2k+4$ vertices. The independent-set argument in
[ORDER12.md](ORDER12.md#why-the-search-can-start-with-an-independent-set)
gives an independent set of $k+2$ vertices. Let these be columns and
the other $m=n-k-2$ vertices be rows.

Every column has at least $k$ row neighbors. No row sees every column,
since that would give an induced star of order $k+3$. Consequently
$$
k(k+2)\le m(k+1).
$$
If $m\le k$, the inequality fails. Hence $n\ge2k+3$.

Suppose equality holds, so $m=k+1$ and there are $m+1$ columns.
Each column can miss at most one row. Write $H_i$ for the columns
missed by row $i$. These nonempty sets are disjoint. There are at
most $m+1$ holes in total, so all rows miss one column, with at most
one row missing two.

Order the rows, placing the possible row with two holes internally.
For successive rows $i,i+1$, let $A_i$ be the set of columns adjacent
to both. Each $A_i$ has size at least $m-2$. We claim that these
$m-1$ sets admit distinct representatives.

For $m\ge4$, a subcollection of at most $m-2$ sets has at least as
many available columns, since any single one already does. In the
whole collection, each column is excluded from at most two positions
because it misses at most one row. There are at least three positions,
so their union is all $m+1$ columns. Hall's condition follows.

For $m=3$ there are two positions. Both sets are nonempty. If the
middle row has two holes, one end's missed column belongs to the
opposite position and the two representatives are distinct. Otherwise
all rows miss one column, each set has size at least two, and Hall's
condition again holds.

Use the representatives to join the row sequence into an alternating
path. Two unused columns remain. Each endpoint row misses at most one
of these, and the endpoints miss distinct columns. The unused columns
can therefore be assigned to different endpoints, giving a spanning
path using only cross edges. This contradiction excludes $n=2k+3$.

This proves the stated bound for all $k\ge2$. It excludes the
$(n,k)=(13,5)$ case without an enumeration. It does not exclude the
remaining order-13 connectivities. The proof uses the independent-set
lemma and Hall's theorem. It has no Lean formalization or priority
claim.
