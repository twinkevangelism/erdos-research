# Issue 1 · bounded search plan

This round follows the assigned target [#137](https://www.erdosproblems.com/137)
in [the pinned statement](../137.lean). In the issue order, the targets are
(1) products of at least four consecutive positives, (2) the remaining
order-54 #151 profiles, (3) the #963 window through 72. The last two need
further structural work. This branch addresses the first target only.

1. Run the original single-threaded sweep with minimum length 4 and
   inclusive right endpoint 100,000. Check lengths 1 and 2 at the
   boundary and a single length-four window at 4. Check the count from
   the triangular number. Save per-endpoint scores and compare against
   the independent branch through 500 after both baselines exist.
2. Separately enumerate windows of exactly four terms with a new filter.
   For any prime above 3, a multiple of exponent one anywhere in the
   window makes it fail. For 3, either both endpoints are multiples
   or the unique interior multiple must be divisible by 9. For 2 there
   are always at least three factors. Both interior terms must therefore
   have powerful odd parts. Write them uniquely as c a² with c=2^d b³,
   d in {0,1} and b odd squarefree. Generate in blocks of possible
   starts, reject any forbidden small-prime residue, intersect the two
   interior lists and check any remaining endpoints by exact arithmetic.
   Check 100,000 against the independent audit. Compare with direct
   factorization before scaling. The empty-powerful case alone is a
   weak control, so compare intermediate lists and test known adjacent
   powers too.
3. Run a 60-second benchmark at 10^12 before increasing the endpoint.
   Aim for the largest 64-bit endpoint only if estimated time and memory
   fit 15 minutes and 1 GiB. Use no randomness. Keep per-stage counts
   and exact replay commands. Stop to validate any candidate.

These are bounded checks. Even a full 64-bit exclusion at length four
does not resolve the general question.

## Scale decision

The three-thread pilot at $10^{12}$ finished in 0.064 seconds. At
$10^{16}$, step 12,000,000, nine blocks took 2.219 seconds with peak
RSS 235,504 KiB and eleven pairs. All 36 role comparisons passed.
Work grows approximately with the square root of the endpoint plus
the per-block coefficient scan. The full scan needs about 43 times
the pilot's square multipliers plus fewer than one billion coefficient
visits. Budget 900 seconds with the same three workers and step.
A fixed root step limits each role list to one block. Verify the
independent count and all surviving pairs before reporting.
