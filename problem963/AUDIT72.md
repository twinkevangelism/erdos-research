# Independent witness audit for issue 2

## Plan

[Issue 2](https://github.com/twinkevangelism/erdos-research/issues/2)
assigns the checker and the pruning review to researcher B. The target
is [`Erdos963.erdos_963.parts.ii`](Parity.lean), with the original
[problem statement](https://www.erdosproblems.com/963). The
[search plan](PLAN.md) gives the earlier window and witness sources.

1. Preserve the size-24 control in $[1,64]$. Check proposed sets of a
   declared size in $[1,72]$, including improvements and the size-32
   target. Reject duplicates, missing values and out-of-range values.
2. Visit six-subsets in input combination order. For each, enumerate
   all 64 subset sums with ordinary Python integers, independent of
   bit packing, parity and pruning. Stop on the first dissociated six.
3. Compare both signed-span rules to direct sums on boundary cases,
   including 64, 65, 72, large odd-pair sums and sums beyond bit 384.
   Include invalid candidates and a known dissociated six.
4. Use a single deterministic Python process with a 60-second limit
   per command. No search for an upper bound is part of this audit.

## Mathematical review

For any set of distinct reals, two different subsets have equal sum
exactly when a nonzero vector of coefficients in $\{-1,0,1\}$ sums
the elements to zero. Cancel their intersection for the forward
direction. For the reverse direction use the positive and negative
coefficient supports, allowing either to be empty.

For distinct positive integers $P$, a dissociated subset of $\pm P$
cannot contain both $p$ and $-p$ since their sum equals the empty
sum. Taking absolute values is then injective and preserves dissociation
by flipping the corresponding coefficients. The opposite inequality
for the largest dissociated size follows from $P\subseteq\pm P$.
Dissociation passes to subsets. Hence 32 positives with no dissociated
six would give 64 distinct reals with no dissociated set larger than
five, so `Erdos963.f_le` would give $f(64)\le5<6$. A 25-set would only
improve this finite search's lower bound.

The following pruning rules still hold in $[1,72]$.

* Divide a nonempty candidate by the largest common power of two.
  This preserves all subset-sum equalities, stays in the window and
  leaves an odd member. A dissociated five of evens extends with any
  odd member since a relation using it would be odd. The odds must
  themselves avoid a dissociated six. With **proved** upper bounds
  $E,O$ for the two classes in this window, the even count for a
  normalized 25-set lies in $[\max(0,25-O),\min(24,E)]$. The old
  64-window counts alone do not justify the same splits at 72.
* For a forced dissociated set $D$ one short of the forbidden size,
  adding a new $x$ causes a collision exactly when $x$ lies in the
  signed span of $D$. Any relation must use $x$, and reversing all
  signs lets its coefficient be $-1$. The span equals all differences
  of subset sums by the cancellation argument. It includes $D$.
* For four dissociated evens $D$ and distinct odds $x,y$, parity
  forces a relation to use both odds. Thus the six has a collision
  exactly when $x+y$ or $|x-y|$ belongs to the span of $D$.
  Intersecting the allowed pairs for any collection of forced anchors
  retains every solution. The odds must form a clique, whose size
  cannot exceed the number of colors in any proper coloring.
  Surviving cliques still need direct checks.

Value $v$ occupies bit $v-1$, so 65 is the first value beyond a
64-bit mask. Full six-sum tables need indices 0 through 417, the sum
of 67 through 72. A single-value span test needs distances through 72.
The two largest distinct odds sum to 140. A diagonal lookup can reach
142. For $D=\{4,8,56,72\}$, $69+71=140$ belongs to the span but
$71-69=2$ does not. Truncating the pair table at 126 would lose this
allowed pair.

## Reproduction and results

Run from the repository root in Bash with Python 3.13.5.

```bash
time timeout 60s python3 -BOO problem963/check_witness.py
time timeout 60s python3 -BOO problem963/check_witness.py --size 24 {1..21} 24 25 27
time timeout 60s python3 -BOO problem963/check_witness.py --size 7 1 2 4 8 64 65 72
time timeout 60s python3 -BOO -m unittest -v problem963.test_witness
```

Both 24-set checks covered all 134,596 six-subsets (1.69 and 1.61 s).
The seven-element boundary control passed all seven (0.55 s).
Five tests passed (1.12 s including startup), including all 630 odd
pairs for each of two even anchors. No timeouts. The following
negative controls must exit 2 and print a dissociated six.

```bash
timeout 60s python3 -BOO problem963/check_witness.py --size 6 59 65 68 70 71 72
timeout 60s python3 -BOO problem963/check_witness.py --size 25 {1..21} 24 25 27 72
```

The first six has 64 distinct sums up to 405. The appended 72 in
the second example gives the obstruction $\{1,2,4,8,16,72\}$.
To check a proposed witness, pass its claimed size and its values
as separate integer arguments. A successful size-25 check must
report 177,100 six-subsets, a size-32 check 906,192. These checks
certify individual sets only. A timeout gives no verdict.

## Independent enumeration plan

Extend [audit.cpp](audit.cpp) with a 72-window build. Run the 64-window
regression first, including its fault fixtures. In the wider mode use
36-bit parity-class masks, lexicographic search, and a table mapping
increasing parity-class subsets to the final elements that would make
them dissociated. Use all dissociated four-even anchors and direct
six-set sums to test each odd pair, then enumerate admissible completions.
Compare the totals with the parity solver only after the run. Budget 360
seconds for this deterministic single-thread cross-check. Stop if the
14-even or 15-odd boundary fails, as more splits may then be needed.

## Independent enumeration and result

For a parity class use indices $0,\ldots,w-1$ with $w=32$ or $36$.
The blocked table records which larger index completes a dissociated
five-set of evens or six-set of odds. Index the first $k$ sorted
indices $x_1<\dots<x_k$ by $\sum_{i=1}^k\binom{x_i}{i}$. This is
injective since $\binom{x_k}{k}$ counts all $k$-sets ending below
$x_k$, and the preceding terms rank its prefix recursively.
Only $\binom{36}{5}=376,992$ entries are needed for the largest table.

The recursion takes indices in increasing order. When adding the next
index it removes all possible final indices completing a forbidden set
whose penultimate index was just chosen. Every forbidden set is
therefore tested before its last element can enter. Every solution
follows one path because the test only removes proven conflicts.

For each surviving even selection the audit tests every odd pair
against the dissociated four-even anchors using direct subset-sum
tables. It prunes when the remaining graph has no clique of the
required size. The final recursion tests each added odd value against
all five-subsets already selected. This check catches every new
dissociated six. The search shares the parity argument with the first
solver but uses neither its signed-span pruning nor its branching code.

Run from the repository root with GCC 14.2.0 and Bash.

```bash
set -e
mkdir -p runs
g++ -O3 -std=c++20 -march=native -Wall -Wextra -Wpedantic -Werror -DAUDIT72 problem963/audit.cpp -o runs/audit72
time nice -n 10 timeout 360s runs/audit72 >runs/audit72.log
diff -u problem963/audit72.log runs/audit72.log
```

On 13 December 2026 the first pass established the counts used in the
72-window reference. The final checked replay took 15.979 seconds,
exit 0, and agreed on every row. The [log](audit72.log) excludes 14
evens and 15 odds for the separate forbidden sizes. Of 2, 59 and
3,240 even candidates respectively at sizes 13, 12 and 11, only
1, 22 and 148 passed the pair test. None had a valid completion.
There is no new positive witness. This is an exhaustive computation,
with the logical reductions above subject to review.
