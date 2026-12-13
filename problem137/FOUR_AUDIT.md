# Erdős #137 · Independent length-four audit

**Neither range below contains a powerful product.** These are finite
computational results for [issue 1](https://github.com/twinkevangelism/erdos-research/issues/1).
The [plan](FOUR_AUDIT_PLAN.md) and [checker](check_four.py) are independent
of the production search. The criterion below is a written argument.
The general question in [`erdos_137`](../137.lean) remains open here.

| Positive interval $[a,b]$ | Inclusive ends | Intervals checked | Powerful |
| --- | ---: | ---: | ---: |
| $1\le a\le b-3$ | 4–500 | 123,753 | 0 |
| $a=b-3$ | 4–100,000 | 99,997 | 0 |

The first 497 four-term windows belong to both ranges. For lengths
greater than four this audit makes no claim beyond endpoint 500.

## Four-term criterion

For an integer $a\ge1$, the product $P=a(a+1)(a+2)(a+3)$ is powerful
**if and only if** both conditions hold.

1. Either $3\mid a$, $9\mid a+1$ or $9\mid a+2$.
2. For each $x\in\{a,a+1,a+2,a+3\}$ and prime $p\ge5$, if $p\mid x$
   then $p^2\mid x$.

Indeed, a prime obstructs powerfulness exactly when its exponent in $P$
is one. Two terms are even and one is divisible by four, so
$v_2(P)\ge3$. If $3\mid a$, both endpoints contribute a factor of three.
Otherwise exactly one interior term is divisible by three, and it must
be divisible by nine. Finally, a prime dividing two different terms
divides their distance, at most three. For $p\ge5$ its entire exponent
comes from at most one term. These cases cover every prime.

## Coverage and controls

The checker counts primes of exponent one. It factors each positive
integer once by trial division, removing each divisor repeatedly. A
remaining factor greater than one after the square-root cutoff is prime.
For each $b$ it resets all totals and adds the factorizations in descending
order from $b$. At $a$ the totals are the exponents for precisely $[a,b]$.
The first pass scores every start from $b-3$ down to 1 once. Thus it
checks $\sum_{b=4}^{500}(b-3)=497\cdot498/2$ intervals. The second stops
at $b-3$ for each end. There is no pruning.

* The positive control $8\cdot9=72$ scores zero. The first eligible
  product $1\cdot2\cdot3\cdot4=24$ scores one.
* For all 123,753 intervals through 500 a second test constructs the
  actual product and tests divisibility by each prime and its square.
  Every prime divisor is at most 500 because it divides some term.
  The prime list is generated independently by checking all smaller
  divisors. All scores agreed.
* For every four-term window the separate criterion also reproduced
  the exact score. It uses the same term factorizations for $p\ge5$.
  Exactly five windows had just one obstruction. The pairs
  $(a,p)$ were $(1,3),(3,5),(6,7),(24,13),(48,17)$.

## Reproduction

Run from the repository root with Bash, GNU `timeout` and Python 3.10+
using only the standard library.

~~~bash
set -e
TIMEFORMAT='elapsed_seconds=%3R'
time timeout 60s python3 -BO problem137/check_four.py --output-dir runs/audit137-full
sha256sum runs/audit137-full/*.csv
~~~

On 12 December 2026, CPython 3.13.5 on Linux, one thread, deterministic
order and no random seed, the command above exited 0 in 7.779 seconds.
Every end completed within the single 60-second budget. Before comparison
the original run used `--output-dir runs/audit137` and direct-product
controls through 32, finishing in 1.573 seconds. Extending these controls
through 500 reproduced both files byte for byte.

The CSV header is `end,minimum,count,first_start,intervals`. At each
inclusive end, `minimum` is the fewest primes of exponent one, `count`
counts starts attaining it, `first_start` is their smallest positive
start and `intervals` counts all tested starts. For example, the first
pass ends with `500,5,1,497,497` and the four-term pass ends with
`100000,4,1,99997,1`. The complete SHA-256 digests are

~~~text
a1d94ac19d499e11bcc86f6456865db2a9382930bda7ef2c8bb12cba49be4b2b  runs/audit137-full/all.csv
1a937b764c2c3fee90508d9f45a59c3930dd3719abbf5b662297ed95ccd03067  runs/audit137-full/four.csv
~~~
