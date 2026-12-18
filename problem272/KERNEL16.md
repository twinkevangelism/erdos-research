# Two necessary configurations for a signed-rank kernel at order 16

Let $F$ consist of at least 125 distinct subsets of $[16]$, each two
different members meeting in a nonempty arithmetic progression (AP).
One and two terms count as APs. Use coordinates $0,\ldots,15$ by
subtracting one from each point. Write $I(s,k,d)$ for the $k$ terms
starting at $s$ with step $d$, and $I(s,k)=I(s,k,1)$.

Let $T_j$ be the containment matrix with one row per member of $F$
and one column per $j$-term AP. Let $P$ consist of the seven-term APs
contained in at least one member. The matrix
$$
 B=[\mathbf 1,T_2,T_7]
$$
has **independent rows** unless one of the following configurations
occurs. Each of the two sets in a configuration must be an actual member.

* For some $0\le s\le7$, both $I(s,9)$ and $I(s+2,3,2)$ belong to $F$.
* For some $0\le u\le6$, both $I(u,10)$ and the pair $I(u+3,2,3)$
  belong to $F$.

Consequently, in the absence of both configurations,
$$
 |F|\le 1+\binom{16}{2}+|P|=121+|P|.
$$
The completion search below excludes **both** configurations, so this
bound applies unconditionally to the assumed family. In particular a
family of size 125 would need at least four covered seven-term APs.

## Reduction to AP rows and at most one pair

The [fixed-centre theorem](STAR.md) rules out a common point, so there
are no singletons. By [the size bound](ELEVEN.md) every member has
size at most ten. By [the transversal result](overlap/LEAVES.md) there
is at most one pair member, since each pair member meets all members
and $|F|>121$.

Let $z^\top B=0$. The signed identity and diagonal calculation in
[the profile argument](PROFILES.md) apply unchanged to this family.
Explicitly, with $D$ the diagonal of the scores defined there, they give
$$
 0=z^\top BB^\top z
  = z^\top D z+\sum_{j\in\{1,3,4,6,8\}}\|T_j^\top z\|^2 .
$$
The scores are zero on APs and strictly positive on non-APs. Thus $z$
vanishes on the latter, and its remaining coefficients give a relation
on the rows of
$$
 M=[\mathbf1,T_1,T_2,T_3,T_4,T_6,T_7,T_8].
$$
Extend those coefficients by zero to all APs of lengths three through
ten and the one pair member, if present. In the rest of the proof
$I(s,k,d)$ also denotes the corresponding formal row.

## The full relation space

The [integer and modular check](kernel16.py) verifies the following.
There are 271 columns of $M$. To form $M_0$, start with the 228
columns of $[\mathbf1,T_1,T_2,T_3,T_4]$ and delete the ten columns
$I(s,4,2)$ for $0\le s\le9$. Even in the remaining 218 columns the
165 rows of lengths three through eight and ten are independent
modulo 1013 and hence over the reals.
The modular checks below use this smaller matrix. All integer identities
are checked on the larger one. Consequently the same argument about
row relations applies whenever we retain at least $M_0$ and use
only columns of $M$.
There are eight further rows of length nine. For each $0\le s\le7$,
the following signed combination vanishes in every column over the
integers.
$$
\begin{aligned}
 W_s={}&I(s,9)-I(s,8)-I(s+1,8)+I(s+1,7)\\
       &-I(s,5,2)+I(s,4,2)+I(s+2,4,2)-I(s+2,3,2).
\end{aligned}
$$
Each has a unique nine-term coordinate among these eight relations.
Eliminating the nine-term rows leaves the 165 independent rows, so
the $W_s$ form a real basis of the relations without a pair.

Adjoining a single pair to the 165 independent rows preserves
independence modulo 1013 for all pairs except the seven
$I(u+3,2,3)$ with $0\le u\le6$. For each of these the check verifies
the integer relation
$$
\begin{aligned}
 Z_u={}&I(u+3,2,3)-I(u,3,3)-I(u+3,3,3)+I(u,4,3)\\
       &-I(u,10)+I(u,9)+I(u+1,9)-I(u+1,8).
\end{aligned}
$$
Thus the $W_s$ still span when there is no exceptional pair.
With an exceptional pair, first eliminate its coefficient using the
matching $Z_u$ and then apply the no-pair calculation. Only one $Z_u$
can be needed, because there is at most one pair in $F$.

## Reading the required members from a relation

Clear the ten-term possibility first. None of the $W_s$ has any
ten-term or pair coordinate. A nonzero coefficient on $Z_u$ therefore
forces nonzero coefficients on both $I(u,10)$ and $I(u+3,2,3)$, giving
the second configuration. This step precedes the nine-term test because
$Z_u$ itself uses two nine-term rows.

If this configuration is absent, only the $W_s$ remain. A nonzero
coefficient on $W_s$ forces nonzero coefficients on $I(s,9)$ and
$I(s+2,3,2)$, since no other $W_t$ uses either row. Both must be in
$F$, giving the first configuration. Absence of both configurations
therefore forces $z=0$, proving the claim by counting nonzero columns
of $B$.

Even without excluding the configurations, the left nullity of $B$
is at most four. The subspace with zero pair coefficient has dimension
at most three because all possible indices $s$ there require the triples
$I(s+2,3,2)$ in $F$. Pairwise intersection forces these indices to
share a parity and have range at most four. The pair coordinate adds
at most one dimension.

## Excluding all configurations

For each prescribed pair of members retain those two, a witness
missing each point, and enough others to reach size 125, keeping empty
total intersection. Reflect to put the interval in the left half, in
the sense that its mask is no larger than its reflected mask. Its
companion is determined and reflects with it. There are four roots
for each length. Use [the large-member search](LARGE16.md) with
both roots fixed and the stage-10 candidate filter. This permits sets
of size two through eleven other than eleven-term APs, a superset
of the possibilities by ELEVEN.md. Each must meet each root in a
nonempty AP. The same colouring, omission bounds, branching and
final empty-intersection test apply. This check is independent of
the profile count.

| Interval length | Roots | Search nodes | Largest candidate list |
| ---: | ---: | ---: | ---: |
| 9 | 4 | 77,304 | 7,573 |
| 10 | 4 | 9,662 | 3,974 |

No root extends. The kernel is therefore zero.

## Which seven-term progressions count toward the bound

Let $b$ be the number of pairs covered by at least one member.
For each covered seven-term AP $Q$ require the following traces,
where a trace means $R\cap Q$ for some member $R$.

* Both six-term APs obtained by deleting one endpoint of $Q$.
* If $Q=I(s,7)$, also the four alternate points $I(s,4,2)$.

Write $P_*$ for those $Q\in P$ having every required trace. Then

$$
 |F|\le 1+b+|P_*|.
$$

In particular any 125-member family must have at least four such
progressions. Equality in the earlier bound $121+|P|$ requires
every pair to be covered and $P_*=P$.

**Proof.** Fix an owner $A$ containing $Q$. Every nonempty trace
on $Q$ is an AP. This is immediate for $R=A$, and otherwise follows
by intersecting the AP $R\cap A$ with $Q$. For any required trace
$U$, the only APs between $U$ and $Q$ inclusive are $U$ and $Q$.
For the four alternate points this follows because the endpoints
are present and the step must divide two. If the trace $U$ is
absent, the containment columns of $U$ and $Q$ therefore coincide.

Choose one absent trace for each $Q\in P\setminus P_*$. A four-point
choice determines its interval uniquely. A six-point choice can be
shared by at most two progressions, one extending at each end. In
that case every member containing the six points contains both
progressions. The containment column of their eight-term union also
equals that of the six points. Use the six-point column for one
progression and the eight-point column for the other. Different
collisions give different unions, since removing both endpoints
recovers the shared six points.

Thus each discarded seven-term column can be paired with a distinct
identical column on the other side of the signed matrix identity in
[PROFILES.md](PROFILES.md). Cancel their outer products simultaneously.
No column of $M_0$ was used. A left kernel vector of the reduced $B$
still vanishes on the non-AP rows by the diagonal term and annihilates
all of $M_0$ by the remaining identity. The relation calculation and
configuration exclusions above force it to be zero. Counting the
remaining nonzero columns proves the bound.

## Replay

Run the diagonal check in [PROFILES.md](PROFILES.md) and reproduce the
size and pair bounds linked above. For the relation calculation run

~~~sh
python3 -OB kernel16.py
~~~

The expected output is

~~~text
165 independent rows in 218 columns modulo 1013
8 integer nine-term relations
120 pair extensions, 7 exceptional with integer relations
~~~

The script uses no input files or external packages. The modular
calculation supplies only independence statements. The signed identities
are checked over the integers.

For the eight configuration checks run

~~~sh
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic large16check.cpp -o large16check
./large16check --kernel
~~~

The C++ check took about six seconds on a single thread with GCC
16.2.0. No node limit or timeout is used. Neither this nor the rank
calculation is a Lean verification.
