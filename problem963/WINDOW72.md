# Issue 2 — extending the parity search to 72

## Plan before implementation

Starting at `95a3176`, Researcher A will look for 25 positive integers
in $[1,72]$ containing no dissociated six-set. Use the criterion from
[Parity.lean](Parity.lean) and the [original plan](PLAN.md). The known
24-set is a lower bound. An exhaustive exclusion at 25 also excludes
32 in this window by heredity. The real-valued question remains separate.

* Keep the no-flag 64-bit archive driver and its recorded counts. Build a
  sequential version of the same search at endpoints 64 and 72. Use a
  128-bit unsigned mask in these builds, indexed from bit zero, with
  the even and odd universes clipped to the requested endpoint $B$.
  The sum bitset needs indices 0 through $6B$. Signed differences for
  one candidate need distances through $B$, and an odd pair may require
  indices through $2(B-1)$ including the diagonal.
* Normalize by dividing out the common power of two. A normalized
  candidate has at least one odd value, so its evens must avoid a
  dissociated five-set. The odds must avoid a dissociated six-set.
  Use 14 evens and 15 odds as the first **queries** from the 64 control.
  If a query succeeds, increase its target until exclusion or target 25.
  Derive fresh upper bounds $E,O$ from completed exclusions. Enumerate
  all splits with $\max(0,25-O)\le e\le\min(24,E)$, largest $e$ first.
* Reuse the exact search. A forced dissociated prefix one short of the
  forbidden size restricts extra elements to its signed span. Otherwise
  adding an element outside that span would preserve dissociation.
  For each forbidden set branch on the first omitted optional element,
  forcing earlier options. Disjoint optional parts demand distinct omissions.
  When no conflicts remain, enumerate all target-sized completions.
* On each even part use the existing odd-pair graph. For any chosen
  dissociated four-even anchor, a relation on the anchor plus two odds
  must use both odds by parity. Their sum or absolute difference must
  be a subset-sum difference of the anchor. Testing a selection of
  anchors only weakens pruning. Greedy coloring bounds the clique size.
  Each odd addition is checked for a new dissociated six-set by the
  subset-sum oracle. A completed exclusion requires all necessary splits.
* Check the known 24-set and the powers-of-two control, then exercise
  boundary positions 64, 65, 71 and 72, including a subset sum above 384.
  Run one deterministic process at a time at reduced priority. Give
  the control and pilot 60 seconds each, then extend only within the
  assigned 15-minute total budget. No random seeds. A timeout proves
  nothing about unfinished cases. Send any candidate to Researcher B
  for a direct check from the definition.

## Completed search

The **maximum is 24 for every endpoint from 27 through 72**.
The witness $\{1,\ldots,21,24,25,27\}$ works throughout that interval.
The [direct checker](check_witness.py) tests all 134,596 choices of six
elements using all 64 subset sums. At the upper end, excluding a valid
25-set also excludes every larger set by taking subsets. Restriction
to the smaller windows requires no further enumeration.

The first pilots on 12 December 2026 interrupted both windows during
the 11-even split. The 64 pilot had seen 1,549 candidates in that split
and the 72 pilot had seen 2,160. Neither gives an exclusion for that
split. On 13 December both windows were rerun from the beginning,
each with one worker, no randomness and no timeout in the completed
runs. The two single-thread jobs overlapped in wall time.

| Window | Time | Nodes to exclude 14 evens | Nodes to exclude 15 odds | Even candidates at sizes 13, 12, 11 |
| --- | ---: | ---: | ---: | --- |
| 64 | 112.799 s | 6,536 | 55,104 | 2, 56, 2,264 |
| 72 | 118.650 s | 15,464 | 141,861 | 2, 59, 3,240 |

The 64 run matched the corresponding [archive rows](parity-tight.log).
The [72 log](parity72.log) records all 3,301 even candidates across the
necessary splits. None admits a completion. The [independent enumeration](AUDIT72.md)
agrees on all counts and on the exclusion. Both solvers rely on the
parity reduction. These computations do not formally prove the finite
upper bound in Lean or resolve the unrestricted problem. Further searches
beyond 72 are outside this completed task.

## Reproduction from the repository root

Use Bash and a GCC-compatible C++20 compiler supporting unsigned
128-bit integers. The recorded version is GCC 14.2.0 on Linux.
The no-flag build retains the original 64-window protocol, with
separate bound and worker checks. The optional window builds accept
a time limit in seconds, checked periodically between search steps.
Exit codes are 0 for exclusion, 1 for an error or mismatch, 2 for
interruption, and 3 for a candidate requiring validation.

```bash
set -e
mkdir -p runs
for b in 64 72; do
  g++ -std=c++20 -O3 -march=native -Wall -Wextra -Wpedantic -pthread \
    -DPARITY_WINDOW="$b" problem963/parity.cpp -o "runs/verify$b"
done
time nice -n 10 runs/verify64 180 >runs/full64.log
time nice -n 10 runs/verify72 360 >runs/full72.log
diff -u problem963/parity72.log runs/full72.log
diff -u <(grep '^mixed ' problem963/parity-tight.log | sort) \
        <(grep '^mixed ' runs/full64.log | sort)
if runs/verify72 0 >runs/interrupted72.log; then exit 1; else test "$?" -eq 2; fi
grep -Fx 'final target=25 result=interrupted' runs/interrupted72.log
python3 -BOO problem963/check_witness.py
python3 -BOO -m unittest problem963.test_witness
```

Replay [the second solver](AUDIT72.md#independent-enumeration-and-result)
separately. A timeout or missing completion line leaves that run open.
