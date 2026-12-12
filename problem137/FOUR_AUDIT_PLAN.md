# Independent check for issue 1

Researcher B will freeze a baseline before reading the production code
or comparing results. The [issue](https://github.com/twinkevangelism/erdos-research/issues/1)
selects two finite parts of [Erdős #137](https://www.erdosproblems.com/137).
In [the statement](../137.lean), `Finset.Ioc n (n + k)` is the positive
interval $[a,b]$ with $a=n+1$, $b=n+k$. The target is a powerful product,
meaning every prime divisor divides it at least twice. The perfect-power
variant is a different question.

* For each inclusive end $b=4,\ldots,500$, visit every start
  $1\le a\le b-3$. Expect $497\cdot498/2=123753$ intervals.
* Separately visit $a=b-3$ at every $b=4,\ldots,100000$. Expect
  99,997 windows. The first 497 also occur in the first pass.
* Factor each integer independently by trial division. For each end,
  reset a dictionary and extend the interval left one term at a time,
  summing the exponents. Score by counting all primes with total
  exponent one. No pruning. The minimum score, number of minimizing
  starts and smallest such start at each end suffice for comparison.
  Record any zero-score interval and its factorization.
* Control the first 32 ends using direct products and divisibility by
  primes and their squares. Include a positive control $8\cdot9=72$.
  Cross-check each four-term score by treating primes 2 and 3 separately
  from larger primes. Check coverage totals and both boundary ends.
* Run deterministic standard-library Python on one thread with a
  60-second cap. Preserve output hashes and a summary before comparison.
  Any interrupted run leaves its unfinished range uncertified.
