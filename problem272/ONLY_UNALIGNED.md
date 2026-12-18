# A single unaligned step with no other non-unit AP step

This complements [ONE_UNALIGNED.md](ONE_UNALIGNED.md). Suppose $n\ge12$,
the hypotheses about transversals, empty total intersection and the
divisibility chain in [ALIGNED_CHAIN.md](ALIGNED_CHAIN.md) hold, and after
the point selections made there the only remaining AP steps are an
unaligned $q>1$ and possibly one. Then $|\mathcal F|\le1+\binom n2$.

Write the centre as zero on $[-A,B]$, the leaves as $x<y$ and the
least step of an intersection of two avoiders as $d_*$. We take
at least three avoiders, using [LATTICE.md](LATTICE.md) otherwise.
Write $X$ for the selected points, $J$ for the remaining AP avoiders
of step $q$, and $I$ for the remaining intervals. Thus $d_*\mid q$,
$q\mid y-x$ and $q\nmid x$. By the
[three-transversal theorem](overlap/TRIANGLE.md), assume $\{x,y\}$
is absent. Put $N=\lfloor A/q\rfloor+\lfloor B/q\rfloor$. On the at
most $N+2$ points of the step-$q$ lattice we have

$$
|J|\le\lfloor(N+2)^2/4\rfloor-1,
$$

since the counts of endpoint choices sum to at most $N+2$, and the
interval with endpoints $x,y$ is excluded if $y=x+q$. If $y>x+q$,
at least one fewer endpoint choice is available.

## A remaining interval

If $I$ is nonempty, orient it positively. Use the unaligned proof
of [PRIME_GAP.md](PRIME_GAP.md) with $q$ in place of $p$. Here are
the required details of that substitution.

* Every point of $X$ is outside every remaining interval, so all
  $q-1$ interior points $x+1,\ldots,x+q-1$ are free central omissions,
  since $J$ misses them. The interval fringe is also disjoint from $X$.
* The defect argument uses just the fact that a multiple of $q$
  cannot divide a point of $x+q\mathbb Z$. The primitive-pair check
  uses that no rooted AP can have step divisible by $q$. Neither
  requires primality. The extra gap-two pair is used only for $q=2$.
* In the sparse count put $r=\min_{D\in J}\max D$, $b=\lfloor(B-r)/q\rfloor$,
  $k=\lfloor x/q\rfloor$ and $m=\lfloor A/q\rfloor+k$. Replace the
  indicator $[r=y]$ by $[r=x+q]$ in the bound
  $|J|\le(m+2)(b+1)-[r=x+q]$. Replace $[r>y]$ by $[r>x+q]$ in the
  lower bound on reserved multiples, since $N\ge m+1+b+[r>x+q]$.
  At most $N-m-1$ multiples lie above $y$. Thus exactly the same
  shortfall bound and the same consecutive-pair charges apply.

## No remaining interval

Suppose $I$ is empty. First consider $d_*=q$. This does **not** imply
that all intersections have step $q$. The proof in
[LATTICE.md](LATTICE.md) for at least three avoiders still applies
with its pure intervals taken to be $J$ and with the new selections
$X$. Indeed all the avoiders share $x,y$ and each point outside
$\Lambda=x+q\mathbb Z$ is private among avoiders if present, since
all intersection steps are multiples of $q$. Each selected point is
missed by some avoider. No selection occurs in a member of $J$.
For a private point this is immediate, and for a hole witness $z_D$
it follows because every member of $J$ contains $x,x+d_D$, with
$q\mid d_D$. Thus the central pairs for $X$ and the lattice fringe
are disjoint. The exceptional path argument there only needs exterior
vertices to be private and at most one selection from any row. Its
reserved-pair and rectangle arguments involve only the actual grid
intervals in $J$ and the rooted rows. This checks all uses of the
common-step condition after the selections.

Now let $d_*<q$. For any divisor $a$ of $q$ with $a\nmid x$, we may
reserve all pairs of nonzero multiples of $a$. They are missed by
$J$, no rooted AP has step divisible by $a$, and each rooted non-AP
of size at least four has a defect outside the reservation. Indeed a
nearest nonzero point divisible by $a$ forms a defect with a hit of
$J$, and a nearest point not divisible by $a$ works by the usual
nearest-point proof. As $I$ is empty there are no interval reservations.

* If $d_*\nmid x$, take $a=d_*$. Put
  $M=\lfloor A/a\rfloor+\lfloor B/a\rfloor\ge2N$.
  Pay the rooted deficits by the exterior-point argument in
  [ALIGNED_CHAIN.md](ALIGNED_CHAIN.md) for $0\notin\Lambda$ with
  $\Lambda=x+d_*\mathbb Z$. Its primitive good pairs have active
  gcd, so cannot touch the reservation as pairs. The fourth good
  pairs it uses have the form $\{-2e,2e\}$. These pairs are mutually
  disjoint in vertices, so cost at most $\lfloor M/2\rfloor$ reserved
  pairs. This leaves $\binom M2-\lfloor M/2\rfloor$ pairs.
  For $N\ge2$ this covers $\lfloor(N+2)^2/4\rfloor-1$ by substituting
  $M=2N$. For $N<2$, a member of $J$ needs at least three points
  since $\{x,y\}$ is absent. Its span is at least $2q\ge4a$, so
  $M\ge3$, which suffices as well.
* If $d_*\mid x$, orient the step-$d_*$ segment from $x$ to $y$
  positively. Take $a=q$. The dense-row doubling paths of
  [ALIGNED_CHAIN.md](ALIGNED_CHAIN.md) pay the rooted deficits up
  to the permitted single unit. Only negative primitive good pairs
  are used there, so they cannot touch the reservation. Now
  $|J|-\binom N2\le2$. The point $x+d_*$ occurs in the two rows
  attaining $d_*$ and is missed by $J$. It cannot be private or an
  exterior hole selection. Its central pair pays one unit. If
  $A<d_*$ there are no negative step-$q$ lattice positions, and
  the bound improves to $\lfloor(N+1)^2/4\rfloor-1\le\binom N2$.
  Otherwise if $d_*>1$, the good pair $\{-1,1\}$ misses $J$ and is
  unused by the negative-pair argument, giving another unit. For
  $d_*=1$, every interior point $x+1,\ldots,x+q-1$ supplies a central
  pair just as $x+d_*$ did. This suffices for $q\ge3$, and for $q=2$
  we have $N\ge5$ from $n\ge12$, hence the shortfall is at most one.

All central omissions used for these extra charges are positive,
outside $X$ and disjoint from the negative doubling paths. This
completes the count. The only finite verifications used are those
in the linked proofs.
