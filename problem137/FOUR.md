# Four consecutive factors through the unsigned 64-bit endpoint

**Computational exclusion for review.** No product of four consecutive
positive integers with largest member at most $2^{64}-1$ was powerful.
The [general problem](https://www.erdosproblems.com/137) remains open
in this work. The Lean theorem for triples does not certify this run.

| Test | Number of intervals | Hits |
| --- | ---: | ---: |
| All lengths at least four, endpoint at most 100,000 | 4,999,750,003 | 0 |
| Exactly four, endpoint at most $2^{64}-1$ | 18,446,744,073,709,551,612 | 0 |

The ranges overlap. The first calculation uses [the existing sweep](../erdos137.cpp).
The second uses [a new two-position search](four.cpp). See the
[plan](FOUR_PLAN.md) and [independent trial-division baseline](FOUR_AUDIT.md)
for [issue 1](https://github.com/twinkevangelism/erdos-research/issues/1).

## Why the two positions suffice

For a start $s$, write the terms as $s,x,y,s+3$, with $x=s+1$ and
$y=s+2$. Any odd prime dividing an interior term divides no other
term. Thus both interior odd parts must be powerful. Conversely, once
both pass, only the primes above 3 in the two endpoints remain to
check. There are at least three factors of 2. A factor of 3 at an
endpoint occurs at both endpoints. Every larger prime divides at
most one term.

Each allowed interior value has a unique form
$$
2^d b^3 a^2,\qquad d\in\{0,1\},\quad b\text{ odd and squarefree},\quad a\ge1.
$$
Use the parity of the exponent of 2 for $d$. Put each odd prime with
odd exponent into $b$ once. Its exponent is at least three, leaving
a square after division. Conversely all odd prime exponents in this
form are zero or at least two.

## Coverage and arithmetic

The search partitions starts $1$ through $E-3$ into disjoint blocks
$(v^2,\min((v+h)^2,E-3)]$ for successive multiples $v$ of the step $h$.
In an inclusive block $[l,r]$, the interior values occupy $[l+1,r+2]$.
For each coefficient $c=2^d b^3$ through $E-1$, the multipliers run from
$1+\lfloor\sqrt{\lfloor l/c\rfloor}\rfloor$ through
$\lfloor\sqrt{\lfloor(r+2)/c\rfloor}\rfloor$. Adjacent blocks share
one possible interior value but never share a start.

The tables test the primes from 3 through 29. For each prime,
summing the divisibility indicators at $p$ and $p^2$ over all four
terms detects a total exponent of one exactly. These tests depend
only on the start modulo $p^2$. An interior value contributes $x-1$
as a start in the first list or $x-2$ in the second, subject to the
corresponding table tests and block boundaries. Sorting and intersecting
the two lists therefore preserves every possible solution. Each matching
start receives the endpoint test by trial division after stripping 2 and 3.
No large product is formed in the C++ search.

The code caps a square-root estimate at $2^{32}-1$ and corrects it with
integer products. A block boundary above this square-root limit is
clipped before squaring. Every product $ca^2$ is bounded by $r+2$,
and $s+3\le E$. A block count and start count are checked after joining
all workers. Any hit gives a nonzero exit and requires separate validation.

## Reproduce

Use Python 3.11+, GNU coreutils and GCC with C++20. Run from the root.
The default checks do not regenerate the full search.

```sh
python3 -BOO problem137/verify_four.py
python3 -BOO problem137/verify_four.py --full
```

For just the two production searches, run

```sh
set -e
mkdir -p .scratch
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic erdos137.cpp -o .scratch/sweep
.scratch/sweep 100000 4
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -pthread problem137/four.cpp -o .scratch/four
.scratch/four 18446744073709551615 12000000 3
```

On 12 December 2026 with GCC 14.2.0, the single-thread sweep took
0.132 seconds. The right endpoint $b$ admits $b-3$ starts. The sums
of the counts, the minimum number of primes of exponent one, the
number of minimizers and the first minimizing start agree with the
independent audit at each of the 497 ends through 500. The positive
control at minimum length two recovers $8\cdot9$.

The full three-thread run used 358 blocks and took 103.821 seconds
(264,288 KiB peak RSS). Both deterministic searches exited zero
without a timeout. The [recorded output](four-u64.log) has
11,767,446,511 generated values, 1,121,820,369 left starts,
1,059,673,875 right starts and 15 intersections. Thread scheduling
can reorder the 15 records.

* [The count and rejection audit](check_four_run.py) counts with
  unrestricted powers of two and odd square multipliers. GNU
  `factor` checks the possible boundary duplicates (zero here) and
  the four terms at each reported intersection. Every rejection has
  an explicit prime of exponent one above 29.
* [Role tests](check_roles.py) compare the lists and intersections
  with and without the tables against direct arithmetic through
  100,000, including step one. [Boundary tests](four_boundary.cpp)
  check every table residue, integer roots and high-end blocks with
  wider arithmetic and a fixed seed of 137.
* The independent generation count and 15 factorizations do not prove
  that no start was dropped during sorting or filtering. Full coverage
  relies on the implementation and the argument above. The full replay
  compares the multiset of all output lines, including counts.
