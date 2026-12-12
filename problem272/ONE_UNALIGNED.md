# One further step beyond an aligned chain

The [aligned-chain result](ALIGNED_CHAIN.md) also works under this
alternative assumption. Retain the divisibility chain on avoider
intersection steps and set aside the avoiders with private points
as there. Among the remaining AP avoiders suppose exactly one
distinct step $q$ is unaligned, and at least one aligned step $d>1$
occurs. Then again $|\mathcal F|\le1+\binom n2$ at every order.

This includes simultaneous interval, step-two and step-four AP
avoiders when the two transversal leaves differ by four and their
offsets from the centre are both two modulo four. No assumption on
the number or sizes of the non-AP avoiders is added.

## Why the same rectangles apply

Use the notation of the aligned-chain proof with centre zero and
$0<x<y$, oriented by an aligned AP. All active aligned steps divide
$q$, since they are comparable to $q$ and an aligned multiple of
$q$ would force $q\mid x$. Use the previous chain and the classes
$W_j$ for just the aligned steps. Let $J_*$ be the remaining AP
avoiders of step $q$. Add

$$
W_*=\{u\in[-A,B]\setminus\{0\}:q\mid u\},\qquad
E_*=\binom{W_*}{2}.
$$

No member of $J_*$ meets $W_*$. This class is disjoint from all
$W_j$, since each $d_j$ divides $q$. No rooted AP has step divisible
by $q$, so $E_*$ costs no primitive pair on any active step.

Include $E_*$ in the union of reservations for rooted non-APs.
If all defects are in the union, the nearest nonzero point $t$ is
in a reserved class. If $t\in W_*$, a hit of any member of $J_*$
must be divisible by $t$ since its hull with $t$ is filled, impossible.
If $t\in W_j$ the original argument applies, since all pairs between
different classes are still outside the union. An adjacent pair of
the positive interval trace in $E_*$ forces the whole trace to consist
of multiples of $q$. Thus the missing-interval argument also remains
valid. In particular there is no additional reservation for consecutive
pairs, and no new rectangle tests are required.

## Paying for the extra APs

Write $u=\lfloor A/q\rfloor$, $v=\lfloor B/q\rfloor$,
$k=\lfloor x/q\rfloor$ and $b=v-k-1\ge0$. There are at most
$u+k+2$ left and $b+1$ right endpoints for the APs in $J_*$,
since $y\ge x+q$. A pair in $E_*\cap Q$ has a positive multiple
of $q$ below $x$ and another above $y$. Thus, putting $m=u+k$,

$$
\begin{aligned}
|J_*|-|E_*\setminus Q|
&\le (m+2)(b+1)-\binom{u+v}2+kb\\
&=2b+2-\frac{(m-b)(m-b-1)}2-ub\le 2v .
\end{aligned}
$$

Take the aligned step $d=d_j>1$ and put $w=\lfloor B/d\rfloor$.
Since $q\ge2d$, we have $w\ge2v$. Its APs contain $x,y$ separated
by at least two grid steps, so the endpoint choice counts sum to at
most $w-1$. The residue class $W_j$ contains at least two points
strictly between $x,y$, namely $x+d_{j-1}$ and $x+d+d_{j-1}$.
Choose $w$ points of $W_j$ including those two. Neither interior
point can participate in $Q$. This gives the improved surplus

$$
|E_j\setminus Q|-|J_j|
\ge\binom w2-\lfloor(w-2)^2/4\rfloor-\lfloor(w-1)^2/4\rfloor
=w-1\ge2v-1.
$$

Finally $x+d$ belongs to every member of $J_j$ and is missed by
every member of $J_*$. It is outside $S$ and cannot be a private
selection. A selected exterior extreme lies outside $[x,y]$, so
the central pair at $x+d$ is still available. Together the surplus
and that pair cover the entire shortfall. This proves the claimed
extension using exactly the checks of the aligned-chain proof.
