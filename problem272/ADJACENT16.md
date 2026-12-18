# A penalty for adjacent pairs at order 16

Use the hypotheses and notation of [KERNEL16.md](KERNEL16.md).
Let $P_6$ consist of the covered seven-term progressions for which
both endpoint trims occur as exact traces. Let $b$ count covered pairs.

Match distinct **covered adjacent pairs** $p$ to distinct three-term
intervals $T\supset p$ such that every member containing $p$ contains
$T$. Let $a$ be the size of any such matching. Then
$$
 |F|\le 1+b+|P_6|-a.
$$

For instance, take any covered adjacent pair $p$ with at least two
owners. If their total intersection strictly contains $p$, it contains
one of the two neighboring points as well. Indeed each intersection
of two owners is an interval because it is an AP containing adjacent
points. Intersect these intervals to obtain the total intersection.
Thus $p$ qualifies for at least one match. If $h$ pairs qualify, one
may select at least $\lceil h/2\rceil$ matches by choosing an interval
for each and keeping one pair per distinct interval. An interval can
receive at most its two adjacent pairs.

In particular, at equality in the original bound $|F|\le121+|P|$,
every adjacent pair with at least two owners is the intersection of
all its owners. An adjacent pair with a single AP owner must itself
be that owner, since a longer AP containing the pair is an interval.

## Proof

Use the signed identity of [PROFILES.md](PROFILES.md). First cancel
the progressions outside $P_6$ against the matching six- and eight-term
columns as in KERNEL16.md. For each matched pair $p$, its incidence
column equals that of the corresponding $T$. Cancel these outer
products too. The matching guarantees distinct columns on both sides.

A left kernel vector $z$ on the remaining positive columns vanishes on
the non-AP rows and annihilates all remaining negative columns by the
diagonal argument. On the 228 columns of $M'=[\mathbf1,T_1,T_2,T_3,T_4]$
this gives
$$
 z^\top M'=\sum_{(p,T)\text{ matched}}\lambda_{p,T}(e_p+e_T).
$$
Here $e_p,e_T$ denote coordinate rows. The two coefficients coincide
because the cancelled columns coincide.

The [modular check](adjacent16.py) adjoins **all 28** vectors
$e_p+e_T$ for the two adjacent pairs of every three-term interval
to the 165 AP rows of lengths three through eight and ten.
These 193 rows are independent modulo 1013 and hence over the reals.
Adjoining one pair row preserves independence except for the seven
exceptional pairs of KERNEL16.md. The integer relations $W_s,Z_u$
there express every omitted nine-term AP and any exceptional pair
in the real span of the 165 AP rows. Thus even allowing the extra
AP rows and the one possible pair member, the span of the AP members
meets the span of the 28 vectors only in zero. All $\lambda_{p,T}$
vanish. The kernel result for $M'$ in KERNEL16.md now forces $z=0$.
Counting the remaining positive columns proves the claim.

The bound permits further simultaneous deductions for private columns.
Among the remaining positive columns choose any covered pairs or
seven-term progressions each occurring in just one member, a non-AP
$A$. Choose at most $q(A)-1$ columns at each $A$, using the score in
PROFILES.md. Deduct one from the bound for every chosen column.
Indeed each cancelled outer product consumes one unit of the diagonal
at $A$, which stays strictly positive. Its entry under $z$ therefore
still vanishes, and the proof is unchanged.

## Combining one orientation with all four trace conditions

Let $a_+$ count indices $0\le i\le13$ such that

* $\{i,i+1\}$ is covered,
* every member containing that pair contains $i+2$, and
* $\{i+1,i+2\}$ is not itself a member.

Define $a_-$ by reflecting the ground set before counting.
With $P_4$ as in [SPARSE16.md](SPARSE16.md), we obtain
$$
 |F|\le 1+b+|P_4|-\max(a_+,a_-).
$$
This takes the better of the two orientations. It does not sum their
penalties.

Consider $a_+$. Cancel the four-trace failures as in SPARSE16.md and
then the matching associated to these indices. All matched pairs and
all matched triples are distinct within their respective lists. The
consecutive triples differ from the sparse triples used for the first
cancellations. As before a kernel vector vanishes on the non-AP rows.
On the 200 columns of SPARSE16.md, its AP row combination lies in the
span of the matched vectors $e_p+e_T$.

On those columns the second modular check starts with the span of
all 169 candidate AP rows of lengths at least three. In each of the
121 pair cases, include the pair row if present. Then adjoin the
fourteen vectors $e_{\{i,i+1\}}+e_{\{i,i+1,i+2\}}$, skipping an
index if the pair member is $\{i+1,i+2\}$. Each addition increases
rank modulo 1013. This also holds starting from the subspace generated
by the actual AP members. Those actual AP rows are independent
modulo 1013 by SPARSE16.md. Consequently the actual rows together
with the matched vectors are independent modulo 1013 and therefore
over the reals. This proves the claimed bound by the same kernel
argument. Reflection gives the other orientation.

## Replay

After the prerequisites and checks for KERNEL16.md and SPARSE16.md, run

~~~sh
python3 -OB adjacent16.py
~~~

The expected output is

~~~text
165 base rows and 28 extra rows independent, 7 exceptional pairs
One-sided extensions verified for all 121 pair cases
~~~
