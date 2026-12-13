# Erdős 272 at order 100

## What the calculation covers

The computer-assisted arguments now cover **10 of 27 groups** in one branch at $N=100$. The earlier method covered two. The 17 outstanding groups have different difficulties. This count cannot estimate the time to a proof.

Take a family of distinct subsets of $[100]$. Every pair of distinct members must intersect in a nonempty arithmetic progression (AP), allowing one or two points. The target upper bound is $1+\binom{100}{2}+\lfloor 99/4\rfloor=4975$.

Consider the branch where the non-AP members of size at most eight have no common point. Let $m$ be the first size at which this happens and $v$ the shortest member size. Non-AP witnesses have at least three points. A singleton would force a common point, so $3\le m\le8$ and $2\le v\le m$. These ranges give 27 groups. Each entry below lists values of $v$.

| First size $m$ | Covered | Remaining |
|---:|:---|:---|
| 3 | 2, 3 | None |
| 4 | 2, 3, 4 | None |
| 5 | 2, 3 | 4, 5 |
| 6 | 2 | 3, 4, 5, 6 |
| 7 | 2 | 3, 4, 5, 6, 7 |
| 8 | 2 | 3, 4, 5, 6, 7, 8 |

## Arguments and additional restrictions

- [Two anchors](TWO100.md) and [the extension to eight](TWO8.md) apply whenever a pair of sites meets every member. For $v=2$ the shortest member supplies this pair. Any counterexample still under consideration here must avoid having such a pair.
- The [ordered witness count](BRIDGE.md) gives at most 675 non-APs for $(3,3)$. Adding at most 4,230 APs gives 4,905.
- [Joint counting by step and pair](STEP100.md) covers $(4,3)$, $(4,4)$ and independently $(6,2)$.
- [Splitting by triples](TRIPLE100.md) covers $(5,3)$. At $(6,3)$ only the case with exactly one triple remains. At $(7,3)$ it handles triples with empty total intersection or two triples meeting at a single site.
- The [density argument](RECT100.md) gives a separate sufficient condition across groups. Overlaps and partial results count only once or contribute zero to the tally.

The counting arguments depend on the written [fixed-pair bound](../../pair-degree.md) and the [interval restrictions](INTERIOR_PAIR.md). See [the plan](PLAN100.md), [incidences](INCIDENCE100.md), [short members](SMALLROW.md) and [divisor estimates](DIVREVIEW.md) for additional methods and limitations.

## Reproduce the arithmetic

From this directory, using the Python standard library, run both commands.

~~~text
python -B order100.py
python -B audit100.py
~~~

The first program lists all ten groups and the 17 remaining ones. The second uses the same archived integer weights and recomputes the bounds by a separate implementation. It checks 23 weighted blocks and their tails, 28 pairs of exclusive witness sizes and 1,646 separate deficit cases. Both completed in a single thread on Python 3.12.16 in about 2.3 and 23 seconds respectively. There is no random seed or solver dependency for verification. The scripts check consequences of the written lemmas. They do not mechanically prove the lemmas.

## Remaining work

Prioritize $(6,3)$ with a unique triple and $(5,4)$. Test stronger constraints on the members missing a point shared by all smaller non-APs. Repeating the same weighted pair estimates alone has not closed these cases.

Even a complete table would leave the branch where the small non-APs share a point, including when there are none. A threshold of 100 requires the unrestricted result at **every** $N\ge100$. Check both branches or an equivalent argument, coverage without gaps up to a verified eventual result, and independent review of the logic and arithmetic. The [earlier larger-order results](README.md) cover specific ranges only.
