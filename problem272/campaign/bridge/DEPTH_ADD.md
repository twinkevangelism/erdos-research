# A smaller depth threshold for pivot selection

**Proposed refinement, outside the current checker.** This note changes
only the unrestricted residual bound in [MARKS.md](MARKS.md). No
numerical exclusion or new cutoff is claimed from it. It combines the
[eligible-site estimate](FRINGE.md) with the exceptional duplicate
argument in [DYADIC.md](DYADIC.md).

## Bound

Fix one step $d$, core length at least $a+1$, at most $k$ exterior
marks per member and total member size at most $u$, where
$a\ge 2k+1$. Each selected member has at least one mark. Let $X$ bound
the number of eligible sites on any one line of step $d$, and set

$$
s=\min(u,X+k),\qquad K=\min(2u-3,X),\qquad
e_d=2k\,\#\{r:2\le r\le k+1,\ r\mid d\}.
$$

A pivot group consists of members whose cores all contain a common
site. Let $o$ be the pivot multiplicity bound in MARKS.md, either
one or two. When $X=0$ there is nothing to count. Otherwise define

$$
P=\begin{cases}
2s & k=1,\\
\min\left(2so,\ \max\left(2s,\,
\left\lfloor(3K+e_d+4k-3)/2\right\rfloor\right)\right)&k\ge2.
\end{cases}
$$

Any two pivot groups of size strictly greater than $P$ have intersecting
core unions. Thus in the unrestricted pivot argument one can choose a
point leaving a residual family of core depth at most $P$. Indeed,
those large unions are intervals on their respective lines. If any
exist, pairwise intersection forces them onto a single line and
provides a common point. Once members whose cores contain this point
are removed, no remaining pivot group of size above $P$ is possible.
If there were no such groups initially, the depth bound already holds.
By equation (4) in MARKS.md the replacement for its unrestricted
residual cost $L_d$ would be

$$
L_d'=k\left(2(k+1)P+k(w-1)-1\right)
$$

with $w$ the mark frequency bound of that note. This proposal keeps
all other residual and pivot charges unchanged.

## Two groups on disjoint core unions

Suppose pivot groups $H,G$ have sizes $p,q>2s$, pivots $t_H,t_G$,
and disjoint core unions $U_H,U_G$. Within each group at most two
members can mark the same point. Every member has at most $s$ eligible
sites since its core lies on one line and it has at most $k$ marks.
Every member of $H$ has a mark in $U_G$. Otherwise every member of
$G$ must meet that member at a mark of its own, which accounts for at
most $2s$ members. The reverse assertion also holds.

Each core in $H$ has at most $u-1$ sites through $t_H$, so $U_H$ has
at most $2u-3$ sites on its line. Consequently at most $K$ distinct
eligible sites belong to $U_H$, and likewise at most $K$ to $U_G$.
Call a member of $H$ *simple* if it has exactly one mark in $U_G$,
and use that mark as its label. Define simplicity in $G$ symmetrically.
A duplicate label is a label on two simple members of the same group.
It is regular when their cores have just their pivot in common. Then
one core extends only left from the pivot, the other only right.
The exceptional duplicate count in DYADIC.md bounds all other
duplicate labels by $e_d$ per group.

## One mark

If $k=1$, all members of both groups are simple and $K\le2s-3$.
The latter follows directly from $K\le 2u-3$ if $s=u$ and from
$X\le 2(X+1)-3$ for $X\ge1$ otherwise. Since $p>2s$, there are
at least $p-K\ge4$ duplicate labels in $H$. At most two are
exceptional, so choose two distinct regular duplicates $x,y$.

A member of $G$ not marking $t_H$ must contain $x$. If it missed
$x$, its single mark would have to hit both opposite cores labelled
$x$, whose intersection is exactly $t_H$. The member's mark lies in
$U_H$, whereas $x$ belongs to the disjoint set $U_G$. Thus $x$ belongs
to its core. The same holds for $y$. At most two members of $G$ mark
$t_H$. All other cores in $G$ contain $x$ and $y$. Among these remaining
members at most one label can be duplicated. Indeed two cores sharing
a mark have at most two common sites for $k=1$. If they share both
$x,y$, these must be adjacent grid sites, and the mark can only be
their midpoint. This is the exceptional case proved in DYADIC.md.
Thus $q\le K+1+2\le 2s$, a contradiction.

## Several marks

The number of marks of members of $H$ in $U_G$ is at most $2K$.
Every nonsimple member contributes at least two and every simple
member one, so there are at least $2p-2K$ simple members. There
are at least $2p-3K$ duplicate labels among them, since there are at
most $K$ distinct labels. Delete the exceptional labels and the
possible label $t_G$. At least $2p-3K-e_d-1$ regular duplicates remain
in $H$, and at least $2q-3K-e_d-1$ in $G$ after the analogous deletions.

Fix a remaining duplicate $x$ in $H$ and consider each remaining
duplicate $y$ in $G$. Choose one of the two cores carrying $x$ that
misses $y$, possible since $y\ne t_H$. Choose similarly a core
carrying $y$ that misses $x$. The cores are disjoint by hypothesis.
Neither member can meet the other core at any other mark because
both are simple. Hence the selected members must share a mark.

Let $R,S$ count the remaining duplicate labels in $H,G$ respectively.
For each point $z$ count occurrences of $z$ as a mark **other than the
label** among these $2R$ and $2S$ members, calling the counts $h_z,g_z$.
Both are at most two. If $z$ is a remaining label in $H$, its two
occurrences already exhaust its multiplicity in $H$. It is not a
label in $G$, since the two label sets are disjoint. Thus $z$ can
witness at most $g_z$ pairs of labels by a shared mark. Likewise a
remaining label of $G$ can witness at most $h_z$ pairs. A point that
is neither kind of label witnesses at most $h_zg_z\le h_z+g_z$ pairs.
This accounts also for meetings where one member's label is an extra
mark of the other member. Summing the upper bounds gives

$$
RS\le\sum_z(h_z+g_z)\le2(k-1)(R+S).
$$

It follows that $\min(R,S)\le4(k-1)$, including when either is zero.
Both pivot groups cannot therefore exceed the size

$$
\max\left(2s,\left\lfloor(3K+e_d+4k-3)/2\right\rfloor\right).
$$

Taking the minimum with the independent $2so$ argument in MARKS.md
proves the stated proposal.
