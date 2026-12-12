# At most one transversal pair at orders 14 through 17

Let $14\le n\le17$ and let $F$ consist of distinct subsets of $[n]$
with empty total intersection. Every two different members intersect
in a nonempty arithmetic progression (AP), allowing one or two terms.
Write $H(n)=1+\binom n2$.

**Computer-assisted theorem.** If two distinct two-element sets each
meet every member, then $|F|\le H(n)$. Equivalently a counterexample
to this stronger bound can have at most one two-point transversal.
In particular it can contain at most one pair.

The [disjoint case](DISJOINT.md) works at every order. It remains to
treat two pairs through the same point $c$. A set missing $c$ is
called an avoider. The main idea is to bound the number of avoiders
as a function of the number of sets through $c$. The more sets there
are through $c$, the fewer avoiders qualify. This couples the two
counts without enumerating whole avoider families.

## A bound for each candidate avoider

We can assume at least two members, hence no empty sets or singletons.
Write $G$ for the nonempty family of avoiders and $L=\bigcap G$. The
two other endpoints belong to $L$. Each pair member through $c$ needs
its other point in $L$, giving at most $|L|$ such members. With one
avoider the [interval theorem](../INTERVAL.md) applies. Otherwise $L$
is an AP, being the nonempty intersection of the pairwise intersections
with any one fixed avoider. If $L$ contains adjacent points, every two
avoiders intersect in an interval and the interval theorem again applies.

For each possible avoider $B$ of size at least two, compute an upper
bound $b(B)$ on the number of members of size at least three through
$c$ in the presence of $B$ alone. The following reduction is local to
that bound.

1. List sets $A$ through $c$ of size at least three whose intersection
   with $B$ is a nonempty AP.
2. For $|A|\ge4$ require that for every $y\in A\cap B$ and $z\in A$,
   some AP contained in $A$ includes $c,y,z$. If this fails for one
   choice, the three points are distinct, and no other rooted member
   can contain all three. Its intersection with $A$ would be such an
   AP. Replace $A$ by $\{c,y,z\}$. This triple is new, meets $B$
   in one or two points, and meets each other rooted member in one
   or two points. Repetition justifies restricting to the retained
   rows. There is no need to preserve intersections with other avoiders
   in this auxiliary calculation.
3. Join different retained sets if they intersect in a nonempty AP.
   Colour the graph greedily in increasing order of size, then mask,
   placing each vertex in the first possible independent class.
   The number of classes is $b(B)$, since the rooted sets under
   consideration form a clique after replacement.

The implementation generates all lists together, as in
[verify.cpp](verify.cpp). Enumerate APs by first point, step and length.
For a row $A$ use the union of its contained APs through $c,y$ to
test which points $y$ are allowed. Each nonempty AP on allowed points
outside $c$ is a possible trace on $B$. Append any subset outside $A$
to the trace to generate exactly the corresponding $B$ of size at least
two. Each row occurs once for each eligible $B$ since the trace is fixed.

## Bounding both sides simultaneously

Fix $L$ as above. Sort all possible $B\supseteq L$ missing $c$ in
decreasing order of $b(B)$, breaking ties by decreasing mask. Call the
result $B_1,\ldots,B_s$. In this order greedily colour the graph of
nonempty AP intersections on the avoiders themselves. Write $a_i$ for
the number of colours used through index $i$.

If $B_i$ is the **last actual avoider**, every member of $G$ is in
this prefix, so $|G|\le a_i$. Also the number of rooted members of
size at least three is at most $b(B_i)$. Thus
$$
 |F|\le |L|+\max_i \big(a_i+b(B_i)\big).
$$
For any individual $i$ one may reduce $a_i$ by recolouring all
candidates with $b(B)\ge b(B_i)$ in increasing mask order and taking
the smaller colour count. This larger list still covers the prefix.
The bound does not assume that either greedy colouring is optimal.

## Consequences for a search

Let $f=\lfloor(n-1)/4\rfloor$. Suppose $|F|\ge H(n)+f+1$, which
would violate the proposed unrestricted formula. For every $c$, at
most $\binom{n-1}2+f$ members of size at least three contain $c$,
by adding the singleton and all pairs through $c$ to this subfamily
and using the [starred bound](../STAR.md). Since at most one pair
belongs to $F$, at least $n-1$ members omit each point.

For two distinct pairs $P,Q$, let $r$ count members missing at least
one of them, with a member missing both counted once.

* If the pairs are disjoint, $r\ge f+1$ at every order, by applying
  the disjoint theorem to the retained family of members meeting both.
  This allows a common point. For $14\le n\le17$ we have $r\ge f+2$.
  Indeed the original family has at most one pair member by the theorem
  above, so the retained family does too. In the disjoint-pair count
  for these orders replace $P_{\rm AP}-2$ by $P_{\rm AP}-3$, where
  $P_{\rm AP}$ counts candidate APs. This saves one more unit since
  the matching and residue corrections use only lengths at least three.
  Thus the retained family has size at most $H(n)-1$.
* If they share a point and $14\le n\le17$, put $t=|\{P,Q\}\cap F|$.
  Then $r\ge f+3-t$. If the retained family is nonstarred, add the
  $2-t$ missing pairs and apply the theorem. If it has a common point
  its size before additions is at most $\binom{n-1}2+f+1\le H(n)-2$
  by the same incidence count.

In particular on 16 points, a family of 125 would need at least 15
omissions at every point. For **any** two pairs it would need at least
five members missing one or both. This leaves families with no
two-point transversal or a single one.

## Verification

The planned sweep started with orders 15 and 16 and was extended by
one order in each direction. The initial matching estimate ignoring
conflicts among the retained large rows was too loose. The final
test [leaves.cpp](leaves.cpp) checks all masks and uses only the
two colourings above. Points are encoded by bit $i-1$ for $i$.
Reflection allows $c\le\lceil n/2\rceil$. For each centre the program
checks every AP $L$ of length at least two and step at least two
missing $c$, with no further symmetry pruning.

| Order | Centre and core choices | Largest computed upper bound in this scan | $H(n)$ |
| ---: | ---: | ---: | ---: |
| 14 | 767 | 91 | 92 |
| 15 | 1,059 | 106 | 106 |
| 16 | 1,267 | 121 | 121 |
| 17 | 1,682 | 137 | 137 |

Only one prefix needed the second colouring. At $n=16$, $c=7$ and
$L=\{6,10\}$ the prefix ending in the avoider $L$ had 46 colours with
$b(L)=74$. Recolouring the 8,007 eligible avoiders used 23 colours.
The table reports upper bounds, not witnesses or sharp values.

Run in this directory.

~~~sh
g++ -std=c++20 -O3 -Wall -Wextra -pedantic -D_GLIBCXX_ASSERTIONS leaves.cpp -o leaves
./leaves
~~~

Both the exploratory and checked runs were deterministic, single-threaded
with GCC 16.2.0 and a ten-minute budget per sweep. The exploratory run
took about 120 seconds and the final run about 110 seconds. The program fails if any bound exceeds $H(n)$ or
the number of cores differs from the table. The order-14 result is also
implied by the [earlier unrestricted-size nonstarred check](../README.md).
The [single-avoider verifier](verify.cpp) independently checks the
size-conditioned maxima at 15 and 16 by the same replacement principle.
