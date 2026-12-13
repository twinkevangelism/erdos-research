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

## The next boundary for connectivity at least five

**Written extension for review.** For $k\ge5$ a counterexample must
satisfy $n\ge2k+5$. It remains to rule out $n=2k+4$ in the preceding
argument. Put $r=k+2\ge7$. The marked independent set and its
complement both have size $r$.

There cannot be an independent set of size $r+1$. Such a set would
send at least $(r-2)(r+1)$ edges to its $r-1$ complementary vertices,
each of which sees at most $r-1$ members of an independent set to
avoid an induced star of order $r+1$. This contradicts
$(r-2)(r+1)>(r-1)^2$ for $r>3$. Thus every row of the marked cross
graph has positive degree. Every row also has at least one hole,
and every column has at most two, so there are at most $2r$ holes.

If two rows have degrees $d,e$, the total number of holes is at
least $(r-d)+(r-e)+(r-2)$. Therefore $d+e\ge r-2$. For $r\ge7$,
at most one row has degree at most two.

We use the elementary bipartite closure rule. In a balanced graph
with $s$ vertices per part, adding a missing cross edge $xy$ with
$d(x)+d(y)\ge s+1$ preserves existence of a Hamiltonian cycle. If a
cycle uses the new edge, remove it to obtain the alternating path
$x_1,y_1,x_2,y_2,\ldots,x_s,y_s$, with $x=x_1,y=y_s$. The index
sets where $x_1y_j$ and $x_jy_s$ are edges have total size greater
than $s$, so they overlap. Follow the path to $x_j$, jump to $y_s$,
follow it backwards to $y_j$, and return to $x_1$. This cycle uses
only original edges. The rule can be iterated. See
[Bondy–Chvátal, A method in graph theory (1976)](https://doi.org/10.1016/0012-365X(76)90078-9)
for the closure method.

If all rows have degree at least three, every missing cross edge
has degree sum at least $3+(r-2)=r+1$. Close them all to obtain a
complete balanced graph, and then reverse the additions. The cross
graph has a Hamiltonian cycle, hence a spanning path.

Otherwise remove the unique row $u$ of degree $d\in\{1,2\}$ and a
neighboring column $c$. The remaining graph is balanced with
$s=r-1$ vertices per part. Every remaining column has degree at
least $r-3$. Every other original row has degree at least $r-d-2$,
hence after removing $c$ it has degree at least $r-d-3$.

* If $r\ge8$, or $r=7,d=1$, this lower bound is at least three.
  Every missing edge therefore has degree sum at least
  $3+(r-3)=r=s+1$, so closure again gives a Hamiltonian cycle.
* If $r=7,d=2$, there is at most one other original row of degree
  three. Two such rows would require at least $5+4+4+4=17$ holes,
  exceeding 14. All remaining rows except possibly one have degree
  at least three after deleting $c$. Close those rows to all
  columns first. The exceptional row has degree at least two.
  Each of its nonneighbors now has degree at least $s-1$, so it
  too meets the threshold and can be closed.

In either case the remaining original graph has a Hamiltonian
cycle. The removed column $c$ has another neighbor $v$ among the
remaining rows, since its original degree was at least $r-2$.
Starting at $u,c,v$, traverse the cycle once from $v$ with its
closing edge omitted. This is a spanning path of the original
cross graph, giving the contradiction.

This excludes the whole boundary $n=2k+4$ for $k\ge5$, including
order 14 with connectivity five. It is a general written argument,
not a claim of novelty or a Lean theorem.

## Connectivity one at every order

**Written elementary exclusion.** Suppose the graph is connected and
has no induced tree on four vertices. In particular it contains neither
an induced four-vertex path nor a claw. Its diameter is at most two,
since the first four vertices of a shortest path of length at least
three would induce a four-vertex path.

It also has no independent triple $a,b,c$. Choose a common neighbor
$u$ of $a,b$ and a common neighbor $v$ of $a,c$. If $u$ sees $c$, or
$v$ sees $b$, there is a claw with leaves $a,b,c$. Otherwise $u,v$
are distinct. If $u,v$ are nonadjacent, $b,u,a,v$ is an induced
four-vertex path. If they are adjacent, $b,u,v,c$ is such a path.
Both alternatives are impossible.

Thus the independence number is at most two. The
[independent-set lemma](ORDER12.md#why-the-search-can-start-with-an-independent-set)
then implies that the graph has a Hamiltonian path, since a connected
nontraceable graph of connectivity at least one has an independent
triple. A counterexample of connectivity one would have largest
induced tree order at most three, so none exists at any order.

This is a written argument, with no claim of novelty or Lean verification.
It can replace the connectivity-one computation in future searches.
