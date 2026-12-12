# Erdős 864 · Research plan

Start from [the pinned definition of Erdos864.HasAtMostOneRepeatedSum](SOURCES.md).
For A in [1,N], count unordered pairs with replacement. At most one total s
may have more than one pair. Its endpoints comprise R, empty for Sidon sets.
Write k = |A|, r = |R|. Check for every integer h ≥ 1 whether

    (k-r+r/√2)² ≤ (N+h-1)(1+(k-r/2-1)/h).

1. Resolve the distinct-cross-pair step including equal and shared endpoints.
   Prove the multiplicity cap and derive the shifted second moment. Audit a Lean
   reflection reduction separately. Preserve all pins and imported placeholders.
2. Enumerate every bit mask at each N = 1,…,16 and every h = 1,…,N for
   eligible masks, in increasing order. Reject only by the defining sum test.
   Check exact integer comparisons in Q(√2), including zero right sides.
   Independently generate predictions by unordered pairs before comparison.
   Controls include ∅, a singleton, {1,2,4}, {1,2,3}, {1,2,3,4},
   {1,2,4,5}. Check coverage and malformed certificates under python -O.
   Deterministic, one thread per implementation, 600 s cap per initial run.
   Preserve any interrupted range as unresolved. Keep raw logs under runs/.
3. Optimize h near N^(3/4), solve for the precise leading r/k threshold,
   then seek stronger stability via unused distances and location. Compare the
   literature and check for overlap. Separate written, formal and numerical
   results. Any extension needs an explicit proof or a labelled experiment.

## Second pass after the first comparison

The first two implementations agree. The weighted estimate already appears
as equation (4) of Plasma's notes. Pivot to a distinct finite estimate.
For each exceptional set write D = A ∖ R. Count the collisions
x+y+z = s+w in D with x ≤ y, retaining triangular multiplicities at each
shift length. Compare the signed difference and sum supports directly.
Test the proposed extra moment inequality and its projection after mixing
on all exceptional rows, first for 1 ≤ h ≤ N and then N < h ≤ 2N+1.
Use integer and rational operations, one thread, no RNG, 600 s limit.
Derive a stability theorem for saturation and check whether reflection
completion can preserve most outsiders. Treat these as written arguments.
