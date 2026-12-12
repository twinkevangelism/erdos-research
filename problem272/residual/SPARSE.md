# Two additional witnesses for a seven-term progression

This note refines the [order-15 residual test](README.md) and the
[general rank bound without a covered nine-term AP](../score-nine.md).
It does not prove either unrestricted maximum. The extra conditions
below are needed because canceling one positive column can remove a
constraint used later to establish independence.

## Trace identities

Call an AP covered when some member contains it. For **any** covered AP
$Q$, each row $S$ of the family has empty or AP trace $S\cap Q$.
Indeed choose an owner $A\supseteq Q$. If $S=A$, the trace is $Q$.
Otherwise the trace is $(S\cap A)\cap Q$, the intersection of two
APs. This is empty or an AP, since both progressions restrict an
interval to one residue class each.

Write a covered seven-term AP $Q$ as $0,1,\ldots,6$ in its own step
units. For $T\subseteq Q$ let $f_T$ be the column whose entry on $S$
is one if $T\subseteq S$ and zero otherwise. Write $g_Q=f_Q$. Consider

$$
D_3=\{0,3,6\},\qquad D_4=\{0,2,4,6\},\qquad
D_L=\{0,1,\ldots,5\},\qquad D_R=\{1,2,\ldots,6\}.
$$

For each of these four choices, the only AP subsets of $Q$ containing
$T$ are $T$ and $Q$. For $D_3,D_4$ this follows because the step of
the trace divides the prime $3$ or $2$, respectively, and the trace
has both endpoints. For the other two it follows from the consecutive
terms. Thus

$$
f_T-g_Q=\mathbf1_{\{S:\ S\cap Q=T\}}. \tag{1}
$$

In particular the positive columns for $D_3,D_4$ in the signed-rank
identity offer two further candidates to cancel the negative column
$g_Q$. Each such sparse column determines $Q$ by its endpoints and
cannot be used for a different seven-term progression.

## Safe cancellation rule

Start with the cancellations in the chosen proof. For the order-15
test use [the residual argument](README.md), including the score
adjustments and any cancellations against six- or eight-term columns.
For arbitrary order with no covered nine-term AP use **only** the
initial diagonal discard and distinct six-trim matching of
[the general argument](../score-nine.md), leaving all eight-term
columns intact. Set $h=8$ in the first case and $h=7$ in the second.

For each remaining seven-term $Q$, one may cancel $g_Qg_Q^\top$
against **one** $f_T f_T^\top$ with $T=D_3$ or $D_4$ if both of
the following hold.

1. No member has trace exactly $T$ on $Q$.
2. Either no AP member of length at most $h$ contains $Q$, or some
   other $T'$ among the four displayed choices has a still available
   positive column and no AP member of length at most $h$ has trace
   exactly $T'$.

All tests here refer to actual rows, not just covered progressions.
An available six-term column means one not used by the earlier
cancellations. The opposite sparse column is always available. To
see this, choose only one sparse column for any given $Q$, and recall
that distinct $Q$ use disjoint sparse columns. The condition in item 2
can also be checked using any superset of the possible AP rows of the
indicated lengths.

Let $R$ be the remaining seven-term columns. At order 15 recompute
$d(S)$ and $L_Q$ in the [residual test](README.md) using this smaller
$R$ and the same adjusted diagonal $q'(S)$. The conclusion is unchanged.
If there are at least 107 members under those hypotheses, then some
$Q\in R$ has $L_Q\ge1$. In the general bound put $U=(g_Q)_{Q\in R}$.
Then

$$
|\mathcal F|=\operatorname{rank}[P,\mathbf1,U]
\le|\partial_2\mathcal F|+1+|R|.
$$

**Proof.** Each new cancellation is a genuine identity by (1).
In the order-15 proof suppose all the new $L_Q$ are below one and
take a left kernel vector $z$ of $[P,\mathbf1]$. The same weighted
Cauchy-Schwarz estimate as before forces all non-AP coordinates
of $z$ to vanish and $z$ to annihilate every positive column still
present. Its support is now on AP members of length at most eight.
For the general proof take a left kernel vector of $[P,\mathbf1,U]$.
The remaining negative columns already have zero weighted sums.
Strict positivity of the adjusted diagonal on non-APs gives the same
conclusion about support and positive columns. All eight-term columns
are intact in this version. Each eight-term AP row is the only AP
member that can contain its eight points, so its coefficient is zero.

In either case $z$ is supported on the specified AP rows of length
at most $h$. For every new cancellation, $g_Q$ either vanishes on
this support or agrees there with the still positive $f_{T'}$, by
item 2 and (1). Thus $g_Q^\top z=f_T^\top z=0$. This recovers **all**
the three- and four-term column constraints needed for the previous
independence proofs. At order 15 the modular rank and signed-window
argument therefore gives $z=0$. In the general proof every supported
seven-term row must have been matched to a six-term trim, since
each unmatched seven-term column, newly canceled or still in $U$,
annihilates $z$ and the eight-term rows are gone. The original
[alternating-gap elimination](../score-extension.md#a-further-extension-by-cancellation-of-identical-columns)
applies unchanged. This proves the claimed refinements.

In particular an order-15 obstruction **without an AP owner** now
requires all four exact traces, in addition to the stated weight
condition. Even with AP owners present, at least one of the two
sparse traces must occur, since absence of both allows one to be
canceled using the other as backup.

## Example of a new cancellation

For $Q=[0,6]$, take the six rows $D_L,D_R$, $A=Q\cup\{-2\}$,
$B=Q\cup\{8\}$, $\{0,1\}$ and $\{0,2\}$, omitting $Q$ itself.
Translate to fit inside $[15]$. These rows have pairwise nonempty
AP intersections and empty total intersection. Their only covered
seven-term AP is $Q$. Its two non-AP owners each have
$(a_3,a_4,a_6,a_7,a_8)=(12,6,2,1,0)$ and adjusted score two.
Both trims are witnessed, so the earlier order-15 test leaves
$L_Q=1/2+1/2=1$, exactly at the obstruction threshold. Both sparse
traces are absent, allowing the additional rule to remove $Q$.

## Why the first test alone can fail

On $[0,6]$, take the four versions of $Q=[0,6]$ obtained by deleting
neither endpoint, either one or both. Also take the four corresponding
versions of $D_4=\{0,2,4,6\}$. Finally add $\{2,3\}$ and $\{3,4\}$.
All ten rows are APs. The first eight contain both 2 and 4, so the
family is pairwise intersecting, and the last two meet at 3, which
is outside $D_4$. The total intersection is therefore empty.
The family can also be embedded on 15 points.

No row has trace $D_3$, so $f_{D_3}=g_Q$. Both six-term trims and
$D_4$ are themselves AP members. Write $r(S)$ for the incidence row
and form the second difference

$$
\Delta(S)=r(S)-r(S\setminus\{0\})-r(S\setminus\{6\})
                 +r(S\setminus\{0,6\}).
$$

On any column indexed by a subset $A$, this gives one precisely when
$\{0,6\}\subseteq A\subseteq S$. It vanishes on the constant column.
Consequently $\Delta(Q)-\Delta(D_4)$ is a nonzero combination of rows
that vanishes on all pair, point, constant and positive AP columns of
lengths three, four, six and eight **except** $D_3$. The seven-term
column $g_Q$ is its only nonzero negative AP column. Canceling against
$D_3$ without item 2 would leave this dependence in place. It is an
obstruction to that independence argument, not a counterexample to
the cardinality conjecture.
