# Erdős #1206(ii) · One set at every prefix

**The uniform criterion is equivalent to part (ii), even with start 1.**
The first strict cost of requiring one set at start 12 occurs at **51**.
The positive lower-density question remains open in this work.

Let $[m]=\{1,\ldots,m\}$ and $A(m)=|A\cap[m]|$. Admissibility requires
all sums $x^3+y^3$ for $x,y\in A$, $x\le y$, to be distinct. For integers
$1\le M\le N$ write

$$
D(M,N)=\max_{A\subseteq[N]\ \mathrm{admissible}}\min_{M\le m\le N} A(m)/m,
\qquad B(M,N)=\min_{M\le m\le N}D(m,m).
$$

Restriction gives $D\le B$. The order of optimization matters.

## Results and evidence

**Lean proofs.** In [PrefixDensity.lean](PrefixDensity.lean), under
`Erdos1206`, `part_ii_iff_uniform_D` proves the exact equivalence with
$\exists M\ge1\,\exists d\in\mathbb Q_{>0}\,\forall N\ge M,\ D(M,N)\ge d$.
`part_ii_iff_start_one` and `part_ii_iff_reciprocal_D` strengthen it to

$$
\exists k\in\mathbb N,\ k\ge1,\qquad \forall N\ge1,\quad D(1,N)\ge 1/k.
$$

The [tree argument](THEORY.md#2-compactness-sharp-thresholds-and-the-start-at-1)
works at any real threshold, even the limiting one. The formal proof
`all_le_D_iff` works at rational thresholds and uses an ultrafilter to
stabilize finite membership decisions. A collision, or a failed prefix
test, would have finitely many indices and would contradict a finite
witness. Including zero changes counts by at most one. The pinned real
liminf and positive-root convention therefore agree. `D_shift` uses
$\{1\}\cup 2A$, since a cube sum modulo 8 detects the number of copies of 1.

In [Gap.lean](Gap.lean), `two_prefix_obstruction` proves that every
admissible finite set has $A(36)\le31$ or $A(51)\le44$.
`D_12_51_upper` proves $D(12,51)\le44/51$. Neither uses external certificates.
An independent [full build and axiom audit](VERIFICATION.md) passed with
the pinned dependencies. The finite computations and analytic arguments
below have separate evidence.

**Certified finite computations.** Every endpoint $12\le N\le256$ is
covered. At $M=12$ the simultaneous value is strictly smaller for **181 of
245** endpoints, exactly $51$–$59$, $80$–$83$ and $89$–$256$. The largest
gap here is $501/20792$ at $207$ and $208$. The value at $256$ is
$73/92$ despite a separate minimum of $13/16$. The witness there has
204 roots, 20,910 checked pairs with repetition, and 245 prefix tests.

| $N$ | $D(12,N)$ | Next higher threshold excluded | $B(12,N)$ |
| ---: | ---: | ---: | ---: |
| 12 | 11/12 | 1 | 11/12 |
| 16 | 11/12 | 12/13 | 11/12 |
| 32 | 29/32 | 10/11 | 29/32 |
| 51 | 44/51 | 19/22 | 34/39 |
| 64 | 17/20 | 40/47 | 17/20 |
| 128 | 97/120 | 38/47 | 93/113 |
| 256 | 73/92 | 196/247 | 13/16 |

![Simultaneous and separate prefix optima with exact gap intervals](curve.png)

[Full table](results.csv) · [First gap by hand](GAP.md) ·
[Integer upper bounds and run record](runs/solver-notes.md) ·
[Witnesses and proof trees](certificates/) · [Separate records](envelope/)

At 51, omitting $9,24,30,33,39,48,51$ gives $44/51$ simultaneously.
Omitting $9,18,27,33,36,51$ allows $45/51$ at that endpoint alone.
The earlier separate minimum is $34/39$. The constraint at 36 together
with 51 is already sufficient to force the loss $2/221$ against this
minimum. No extrapolation to later gaps is valid.

**Written deductions for review.** These arguments are outside the Lean
audit. They are independent of the finite optimization results.

* [THEORY.md](THEORY.md) proves attainment at each fixed start and
  gives a construction of one infinite admissible set with
  $A(m)\ge m^{8/9-o(1)}$ for every sufficiently large $m$.
  [SHARPENING.md](SHARPENING.md) improves the loss to $(\log m)^C$ in
  the denominator, for an unspecified absolute $C$. Both rely on the
  published conic estimates identified in §3.1. Independent review of
  the anisotropic count, divisor averaging and simultaneous thinning
  is particularly valuable. No claim of priority.
* [REVIEW.md](REVIEW.md) bounds every admissible lower density by
  $14279/15600$ using all dilates of four collisions. In a relaxed model
  using only dilates of 1729 and 4104, the threshold $14/15$ separates
  the two optimization orders at arbitrarily large scales. Only upper
  bounds pass from the relaxed model to the full problem.
* [SOURCES.md](SOURCES.md) records the original problem, pinned definitions,
  literature, related work, and limitations of the priority check.

## Reproduction from the repository root

```sh
bash problem1206/reproduce.sh
lake exe cache get
lake build
lake env lean Verify.lean
# Independent of the unrelated problem modules
bash problem1206/audit.sh
```

The first command uses only the Python standard library. The optional
OEIS comparison and regeneration steps are in [VERIFICATION.md](VERIFICATION.md).
The [research plan](PLAN.md) records the original scope and search budget.

## Remaining obstacle

The reciprocal criterion needs **one fixed** $k$ at unbounded horizons.
The construction gives a bound for $D(1,N)$ that tends to zero.
Gluing separate endpoint optimizers in §4 of the theory gives positive
upper density if the separate limsup is positive, while leaving large gaps.
Every fixed finite list of collision patterns admits positive-density
avoidance, so that approach would need estimates uniform over increasingly
many primes. A possible next test is to optimize the reciprocal-weight
bounds of [REVIEW.md](REVIEW.md) for growing prime sets and track the
loss in the moving-start error. No current bound forces the optimum to zero.
