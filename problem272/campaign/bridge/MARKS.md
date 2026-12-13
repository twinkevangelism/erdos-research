# Scarcity of members close to an arithmetic progression

**Written argument for review.** This note bounds one population in the
count for Erdős #272. It gives no numerical cutoff on its own. The pivot
method and interval coverage argument build on Li Xiang's
[development sources](https://github.com/lixiang90/Erdos272/tree/e73774037872e5668a87099153c070d812d2c9f9/formal/Erdos272),
especially the files ConcentratedCores20258, ConcentratedMarks20258,
DoubleClass, CoverArea, SplitSites and SplitMarks. The proof below
includes the residue-line refinement and a separate two-core zone bound.
No Lean verification of these refinements is claimed.

## Statement and formulas

Let $\mathcal F$ consist of distinct subsets of $[n]$ such that every two
different members meet in a nonempty arithmetic progression (AP). For each
selected non-AP $S$, fix a longest AP $P_S\subset S$, called its core.
Its marks are the points of $E_S=S\setminus P_S$. Fix integers $k\ge1$,
$a\ge 2k+1$ and $u\ge a+2$. Select any members satisfying

$$
 |P_S|\ge a+1,\qquad 1\le |E_S|\le k,\qquad |S|\le u.
$$

The quantity bounded is $M=\sum_S|E_S|$ over these members. For example,
the filter $m\le |S|\le u$, $1\le |E_S|\le k$ permits $a=m-k-1$ when
$m-k-1\ge 2k+1$. The upper size in the filter must also be used for $u$.

Put $D=\lfloor(n-1)/a\rfloor$ and $D_2=\lfloor(n-1)/(2a-k)\rfloor$.
For each step $1\le d\le D$ set

$$
\begin{aligned}
 b&=\lfloor(n-1)/d\rfloor+1,& s&=\min(u,b+k),&
 o&=1+\mathbf 1_{d\le D_2},\\
 \ell&=1+\left\lfloor\frac{b-a-1}{a-k}\right\rfloor,&
 w&=\min\left(\left\lfloor\frac{n-1}{a-k}\right\rfloor,
              \left\lfloor\frac{no}{a+1}\right\rfloor\right).
\end{aligned}
$$

Write $f(j)=\max(0,\lfloor j/a\rfloor)$ and define

$$
 J=2 f(b-3)+(b-2) f(b-4),\qquad
 R_L=\begin{cases}
 0&b<2a+2,\\
 J+k(\ell-1)&b\ge2a+2.
 \end{cases}
$$

Choose any integer $C_0\ge so$, for example $C_0=so$. Define

$$
\begin{aligned}
 h&=\min\left(bo,\left\lfloor
   \frac{(s-1)o(C_0+1)}{C_0+1-so}\right\rfloor\right),\\
 R_O&=\min\{bw,\ 2kh+k(w-1)-1,\ (2k-1)b\ell+k(w-1)\}.
\end{aligned}
$$

For $k=1$ also take the minimum with $\max(b\ell,w)$. For $d=1$ set
$R_O=0$. Three upper bounds for costs in marks will be used:

$$
\begin{aligned}
 A_d(C_0)&=k\left(2(k+1)C_0+k(w-1)-1\right),\\
 H_d(C_0)&=k(R_L+R_O),\\
 L_d&=k\left(4(k+1)so+k(w-1)-1\right).
\end{aligned}
$$

Let $P_d$ be any upper bound on the number of marks among selected
members of step $d$ whose cores pass through any one point. Then the
total at step $d$ is at most

$$
 \min\left(P_d+L_d,\ \max\big(A_d(C_0),P_d+H_d(C_0)\big)\right).
 \tag{1}
$$

The basic choice is $P_d=no$. A smaller choice follows from intervals
in $\mathcal F$. Let $Z_x$ be the union of all integer intervals of
length at least two in $\mathcal F$ containing $x$, or $\{x\}$ if there
are none. Put $z_x=|Z_x|$, $r_1=a-k-2$ and $r_2=2a-2k-2$. One may use

$$
 P_d=\sum_{x=1}^n\left(
 \mathbf 1_{n-z_x\ge r_1d+2}+
 \mathbf 1_{d\le D_2}\mathbf 1_{n-z_x\ge r_2d+2}
 \right).
 \tag{2}
$$

For example, if an interval of span $j$ (length $j+1$) is known, the
$j+1$ sites it contains have $z_x\ge j+1$. Thus one can subtract
$j+1$ from $no$ for each of the $o$ tests that fails already at $z_x=j+1$.

To aggregate without individual $z_x$, let
$T_d=\min(L_d,\max(A_d(C_0),H_d(C_0)))$ and choose a proved lower bound
$Z_*\le\sum_x z_x$. Then

$$
 M\le\sum_{d=1}^D T_d+
 \min\left(nD,\left\lfloor\frac{n^2-Z_*}{r_1}\right\rfloor\right)+
 \min\left(nD_2,\left\lfloor\frac{n^2-Z_*}{r_2}\right\rfloor\right).
 \tag{3}
$$

If $r_1=0$ use just $nD$ for that term. All choices of $C_0$ are
independently valid, so their bounds can be minimized separately at each
step. Larger $w$, $R_L$ or $R_O$ also give valid bounds. In particular
$w=\lfloor n/(a-k)\rfloor$ is permissible.

The zones may use just a chosen subfamily of intervals. If its union
has $W$ sites, each site outside it has $z_x=1$ and passes all $o$
applicable tests in (2), since $ad\le n-1$ and, for $o=2$,
$(2a-k)d\le n-1$. Thus this particular cap satisfies
$P_d\ge(n-W)o$. In (3) one may replace $A_d(C_0)$ within $T_d$ by
$A_d(C_0)-(n-W)o$, since
$\max(A_d,P_d+H_d)=P_d+\max(A_d-P_d,H_d)$.
The cap can exceed the number of marks actually used.

## Shared marks and the number of cores through a point

Fix a step $d$. A line is one residue class modulo $d$ in $[n]$.
A core is an interval on its line, which has at most $b$ sites. Suppose
two distinct selected members have the same mark $x$ and their cores
overlap in $r\ge2$ sites. Their AP intersection contains two adjacent
sites on the line. Its step therefore divides $d$. If $x$ is on the
line, the intersection fills the whole step-$d$ segment from the overlap
to $x$. This would extend a longest core, which is impossible. Otherwise
the intersection step is a proper divisor of $d$, requiring at least
one extra site between every two consecutive overlapping core points.
Hence $r-1\le k$. For any shared mark the overlap is at most $k+1$,
and for a mark on the line it is at most one.

For fixed $x$, the left endpoints of cores marked $x$ on a given
line are separated by at least $a-k$ steps. This proves their count
is at most $\ell$. Their first $a-k$ sites are disjoint across all
lines and avoid $x$, proving the first bound in $w$. Among cores through
a point $t$, at most two can have the same mark. Indeed, suppose three
do and order them by their starts. The
middle core would intersect the left and right cores in two segments
covering it and meeting at $t$ (there can be no containment). It would
then have at most $2(k+1)-1=2k+1<a+1$ points. Two having the same
mark through $t$ require at least $2a+1-k$ sites in their union, so
their multiplicity is at most $o$. Summing this multiplicity over $t$
proves the second bound in $w$.

For a line of $b$ sites, a core marked at a site $x$ on the line avoids
$x$ and its line neighbors, since a neighboring mark extends the core.
If there are $q>0$ such cores they use at least $qa+1$ sites by their
start separation of $a$ steps. There are at most $b-2$ available sites
for an endpoint mark and $b-3$ for an interior mark. Summing over $x$
gives $J$ as a bound on all incidences of marks on their own core line.
A shorter line satisfies the same bound by monotonicity.

## Counting members of bounded core depth

The depth of a subfamily is the largest number of its cores containing
one point. Suppose its depth is at most $p\ge1$ and at most $j$ marks
per member can belong to any core of this subfamily. Write $q$ for its
number of members. For intersecting cores, the earlier right endpoint
is in the other core, counting at most $q(p-1)$ unordered pairs. For
meetings between a mark and another core we have at most $qjp$ pairs.
For shared marks we have at most $qk(w-1)/2$ pairs, counting from both
ends. Every pair meets, so for $q>0$ division gives

$$
 q\le 2(j+1)p+k(w-1)-1.
 \tag{4}
$$

The bound also holds when $q=0$. At depth at most $C_0$ this gives
$A_d(C_0)$ marks with $j=k$.

## The line containing a point of high depth

Suppose the depth is $C>C_0$ and choose a point at which this is attained.
Let $L$ be its line and $\mathcal C$ its $C$ members. Every member $U$
whose core is on another line has a mark on $L$. Indeed at most $so$
members of $\mathcal C$ can mark a point of $U$. The remaining members
of $\mathcal C$ must meet $U$ on their cores.

Consider the population outside $L$. There are at most $bw$ members by
the compulsory mark. A group of $q$ outside cores through a fixed point
has $q\le bo$ for the same reason. In addition at least $q(C-so)$
meetings use a mark of the outsider in a core in $\mathcal C$. Each
such core has at most $s-1$ sites, with at most $o$ outsiders of that
group marking each. Hence $q(C-so)\le C(s-1)o$, which gives $q\le h$
by monotonicity. Apply (4) with $p=h$ and $j=k-1$, since a mark on
$L$ cannot hit any outside core.

Alternatively each outside line contains at most $b\ell$ members, by
the compulsory mark and the per-line bound for that mark. Count pairs
on the same line at most $b\ell-1$ times per member, pairs on different
lines using a mark against a core at most $(k-1)b\ell$ times in one
direction per member, and shared marks as in (4). This gives the last
term in $R_O$. For $k=1$, if there are at least two outside lines, all
outside members must share the same mark since members on different
lines can meet only at this mark. This proves the further bound
$\max(b\ell,w)$.

On $L$, if $b<2a+2$, all cores meet pairwise and therefore have a
common point. Otherwise at most $J$ members have any mark on $L$. Of
those with no mark on $L$, take one with earliest core right endpoint
$t$, if any exist. Every other such core missing $t$ is disjoint from
this chosen core, so its member must share a mark with the chosen
member. This costs at most $k(\ell-1)$ further members. Thus one
point covers all but $R_L$ members of $L$, with the conclusion
immediate if all members on $L$ have a mark on $L$. This proves the
second branch of (1).

## The unrestricted pivot bound

For completeness, consider all subfamilies of more than $2so$ members
with a common core point. Each of their core unions is an interval on
a line. Any two such unions intersect. If they were disjoint, for
groups of sizes $p,q$ at least one mark is needed at each of their $pq$
meetings. Counting the other group's marks at the at most $s$ sites of
each member gives $pq\le(p+q)so$, impossible for $p,q>2so$.
The unions therefore have a common point, by the interval property.
After removing all members whose core contains that point the depth
is at most $2so$, since otherwise a remaining group would be among the
subfamilies just considered. If no such groups existed this depth bound
already holds. Now (4) gives the residual cost $L_d$ in (1).

## Proof of the zone discount

Take a member with core $P$ and mark $x$. Each interval in the full
family containing $x$ meets $P$ in consecutive sites along its line.
If there are at least two such sites, the intersection AP also contains
$x$, so its step is a proper divisor of $d$, by the same extension
argument used above. In particular between consecutive sites there is
an additional mark.

To count the $P$ sites of $Z_x$ left of $x$, use the interval containing
$x$ with the smallest left endpoint. If there are $h\ge1$ such sites,
between consecutive sites there are at least $h-1$ marks strictly left
of $x$. The right side similarly uses an interval with largest right
endpoint. Counting $x$ once more gives $|P\cap Z_x|\le k+1$ (including
the cases of one or zero occupied sides). Consequently at least $a-k$
core points lie outside $Z_x$.

If two cores $P,Q$ through a point share mark $x$, their union is one
interval on their common line and has at least $2a+1-k$ sites. If $Z_x$
hits both $P\setminus Q$ and $Q\setminus P$, it contains all of
$P\cap Q$, so the two outside counts add. Otherwise $Z_x$ hits at most
$k+1$ sites of the union. In both cases at least $2a-2k$ sites of the
union lie outside $Z_x$.

The complement of $Z_x$ has at most two pieces. Any $h\ge2$ sites on
one residue in those pieces require at least $(h-2)d+2$ ground points
in total there. This proves (2). For each $x$ and either positive
denominator $r_i$, at most $(n-z_x)/r_i$ steps pass the corresponding
test. Summing first over $x$ and also retaining the trivial step counts
proves (3) by (1).

Finally, if $I$ is the number of intervals of length at least two in
$\mathcal F$, then

$$
 \sum_x z_x\ge\max(n,4I-2n+3)
$$

for $n\ge1$. With no intervals use the trivial bound. Otherwise all
intervals contain some $c$. Let $p,q$ be the maximum left and right
extents from $c$, respectively, and $I_0$ the count crossing $c$
strictly. Each of the $p$ sites on the left sees the whole left segment
through $c$ plus the distinct right endpoints of strictly crossing
intervals starting at that site. The same holds on the right, and $c$
sees all $p+q+1$ sites. All other sites count once. Therefore

$$
 \sum_x z_x\ge n+p^2+q^2+p+q+2I_0
 \ge n+4I-3(p+q)\ge4I-2n+3
$$

using $I_0\le pq$, $I\le I_0+p+q$, $p+q\le n-1$. An interval of
span $j$ also gives $\sum_x z_x\ge n+j(j+1)$ directly.

For the [interval rectangle](INTERVAL_PIN.md), suppose a chosen
nonempty subfamily of intervals has union span $j=p+q$ and
$M_0=(p+1)(q+1)-I$ missing cells, where $I$ now counts just the chosen
intervals. Then

$$
 \sum_x z_x\ge n+j(j+1)-2M_0.
$$

Indeed, all pairs of sites on the same side of $c$ within the union
are covered by the corresponding extreme interval. Each uncovered
opposite-side pair is the pair of endpoints of a different missing
interval and thus removes at most two ordered incidences. This last
bound also applies when chosen intervals include a singleton, since the
diagonal is counted even at sites belonging to no nonsingleton interval.

Put $W=j+1$. The sum of $\max(0,W-z_x)$ over sites in the union is
at most $2M_0$ by the same argument. In (2), a site in the union
passing test $i$ needs a deficit of at least
$\delta_i=r_i d+2-(n-W)$. Thus for every $i\le o$ with $\delta_i>0$,
subtract $\max(0,W-\lfloor 2M_0/\delta_i\rfloor)$ from $no$ to obtain
an admissible $P_d$. Alternatively put $D_1=D$. The sum of the two
last terms in (3) may be replaced by

$$
 (n-W)(D+D_2)+\sum_{i=1}^2\min\left(WD_i,
 \left\lfloor\frac{W(n-W)+2M_0}{r_i}\right\rfloor\right)
$$

by summing over the union and its complement separately, with the
same zero-denominator convention.

In these zone formulas only, $M_0$ may be reduced by the number of
known missing cells whose corresponding extremities are covered by a
chosen interval. For example, if all chosen intervals have length at
least $v$, a cell $(i,j')$ with $i+j'\le v-2$ is missing. Its extremities
are covered whenever $(p+1-i)(q+1-j')>M_0$, as otherwise this entire
upper-right rectangle of cells would be missing. Test this inequality
with the original missing count before making the deduction.
