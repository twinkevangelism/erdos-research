# Extension to families without a covered nine-term progression

This note uses the notation and forest argument of
[the score inequality](score-extension.md). Write $a_j$ for the number
of $j$-term progressions contained in a nonempty finite integer set $S$,
and set

$$
q_{\rm run}=\binom{|S|-1}{2}-a_3-a_4-a_6+a_8,\qquad
q_8=\binom{|S|-1}{2}-a_3-a_4-a_6+a_7-a_8.
$$

Suppose $S$ contains no nine-term progression. Then $q_{\rm run}>0$
on every nonprogression. On progressions $q_{\rm run}=0$ except for a
seven-term progression, where it is $-1$. Consequently **$q_8$ is
nonnegative and vanishes exactly on progressions**. Indeed
$a_7-2a_8$ is precisely the number of maximal runs of length seven.

## Proof

The earlier result applies if there is no eight-term progression.
An eight-term progression has $(a_3,a_4,a_6,a_7,a_8)=(12,7,3,2,1)$,
so both scores vanish. It remains to treat $m=|S|\ge9$.

Use the same medians $x,y$, gap $e$, counts $h,k$, deficits $\Delta$
and forest count $R$. Now

$$
q_{\rm run}=2\Delta+R-h-(a_7-a_8).
$$

The parenthesis counts maximal runs of lengths seven or eight, once
per run. From each such run choose a single seven-term window. If the
third point from the right is at most $x$, take the last seven points.
If the third point from the left is at least $y$, take the first seven
points. In these two cases we charge the very same missing reflections
as in the earlier proof, because the window abuts the required end of
the maximal run. A charged deficit specifies the step and the window,
which belongs to a unique maximal run.

Otherwise the third point from the left is at most $x$ and the third
point from the right is at least $y$. For a seven-term run select the
whole run. In an eight-term run $b_0,\ldots,b_7$, take the first
seven points if $b_4\ge y$ and the last seven if $b_4\le x$. In both
cases the selected centre $z$ and step $u$ satisfy
$z-u\le x<y\le z+u$. The same mark count and inequality (1) apply,
with $q_{\rm run}$ in place of $q$ and $b,s,r_x,r_y$ counting selected
windows. For clarity, the following are the places where the changed
length restriction matters.

* If two shifted marks of step $3u$ collided, the corresponding windows
  would have centres $3u/2$ apart. The two displayed progressions in
  the earlier proof contain all integers from $-4$ through $7$ in
  units of $u/2$, including nine consecutive terms.
* If one median had selected steps $d,2d$, then both $-4d$ and $4d$
  relative to that median would occur, giving nine terms.
* Step $e$ cannot be selected at both medians, because the two windows
  would lie in one maximal run. Step $2e$ at both medians gives fourteen
  interlaced terms.
* In the exceptional case with a selected step-$e$ window at $0$ and
  a selected step-$2e$ window at $1$ in normalized coordinates,
  $[-3,3]$ and $\pm5$ occur. Either $4$ or $-4$ would give nine
  consecutive points. Both extra gap-three marks therefore still apply.

These are all uses of the length restriction before the equality
analysis. The same count yields $q_{\rm run}\ge0$. At equality the
median gap normalizes to one, all coordinates are integers by the same
nearest nonintegral point argument, and there is no spare mark. The
median core contains $[-2,3]$.

If the maximal unit-step run containing that core has length six or
seven, the earlier exterior-point argument applies without change.
For length eight there are, up to reflection about the middle of
the median gap, two possibilities.

1. The run is $[-3,4]$. Choose the least distance $r$ from an exterior
   point to the nearer median. Then $r\ge5$ because one more adjacent
   point would give nine terms. Reflection would give a nearer exterior
   point at distance $r-1$. The charged deficit instead gives a point
   on the original side at the smaller exterior distance $2r/3>3$.
2. The run is $[-4,3]$. Both $-5$ and $4$ are absent. A point at $5$
   gives an extra gap-three mark centred at $2$, since the triple at
   $1$ would need $4$, and there is no shifted central window of step
   one. A point at $6$ gives an extra gap-four mark centred at $2$,
   using $-2,2,6$. Neither median has a gap-four triple, and a shifted
   mark of this gap would require the nonintegral step $4/3$. Thus
   $5,6$ are absent. A point at $-6$ would lack its reflection about
   $0$, forcing a charged window of step two and hence the missing
   point $4$. All remaining exterior points have absolute value at
   least seven. Choose the smallest such value $r$. If $r$ occurs,
   reflection about $1$ would give $2-r$, an absent exterior point.
   The charged window gives $1+2(r-1)/3$ strictly between $3$ and $r$.
   Otherwise $-r$ occurs and the charged deficit at $0$ gives $-2r/3$,
   of absolute value strictly between $4$ and $r$.

An exterior point exists since $m\ge9$. The contradictions prove strict
positivity.

## A quantitative bound by column matching

Let $\mathcal F$ be as in the final section of the earlier note, allowing
pair members, but now assume only that no member contains a nine-term
progression. Let $P$ index the pair shadow. In the following construction
take one incidence column for each covered progression of the given length.

1. Discard from consideration a seven-term progression $Q$ contained in
   just one member $S$ if $S$ is a nonprogression and $Q$ belongs to no
   eight-term progression of that same step in $S$.
2. Match as many remaining $Q$ as possible to **distinct** six-term
   endpoint trims with identical incidence columns. Let $U$ be the
   matrix of remaining unmatched seven-term columns and $b$ their count.

Then

$$
|\mathcal F|=\operatorname{rank}[P,\mathbf1,U]
\le|\partial_2\mathcal F|+1+b.
$$

In particular $b=0$ suffices for the sharp nonstarred upper bound.
Even $b\le\lfloor(n-1)/4\rfloor$ yields the desired unrestricted bound
for this class.

For the proof use

$$
PP^{\mathsf T}+\mathbf1\mathbf1^{\mathsf T}
-VV^{\mathsf T}-T_3T_3^{\mathsf T}-T_4T_4^{\mathsf T}
= \operatorname{diag}(q_8(S))
+T_6T_6^{\mathsf T}-T_7T_7^{\mathsf T}+T_8T_8^{\mathsf T}.
$$

Indeed the off-diagonal intersections are progressions of length at
most eight. Each discarded column subtracts just one unit from its
row's diagonal. Their number in a nonprogression row is at most
$a_7-2a_8$, so the remaining entry is at least $q_{\rm run}>0$.
Cancel the matched columns and take a vector in the left kernel of
$[P,\mathbf1,U]$. The remaining negative seven-term contributions are
zero there. Consequently only progression rows can be supported, and
the eight-term columns have zero weighted sums. This eliminates every
eight-term row, since it is the only possible supported row containing
its own eight points. Similarly, an unmatched seven-term member has
zero coefficient by its own column in $U$.

Every supported seven-term row therefore has one cancelled endpoint trim
and one uncancelled trim. The latter cannot have cancelled a different
seven-term column, since the seven-term member itself is in the trim's
support. All six-term members have uncancelled columns. The
[alternating-gap elimination with pair members](score-extension.md#a-further-extension-by-cancellation-of-identical-columns)
applies from this point on, yielding full row rank.
