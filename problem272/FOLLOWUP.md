# Erdős #272 · Bounds and certificates for review

**The general question is still open in this work.** This packet contains a computer-assisted proof for a class of families at every order, plus a separate certificate at order 15. Both results are ready for mathematical review. No claim of priority is made.

The [additional results](FRONTIER.md) include a [straddling-AP bound](STRADDLING.md) for all orders, an [intersection-length bound](codegree-quadratic.md) and a [second certificate at order 15](residual/README.md).

## Two sharp bounds

Take distinct subsets of the numbers 1 through n. Every two different sets must overlap in an arithmetic progression, meaning the numbers in the overlap are evenly spaced. An overlap of one or two numbers counts. Here we also require that no single number lies in every set.

| Extra condition | Largest possible number of sets |
| --- | ---: |
| Some set contains all but one number, for any n ≥ 3 | 1 + n(n−1)/2 |
| n = 15 and some set has at least 10 numbers | 106 |

Both answers are attained. Pick a number x, take every two- and three-element set containing x, and add the set of all numbers except x. This is Albayrak's complement construction.

For the first result, deleting x from each other set exposes its overlap with the large set. Those overlaps are all arithmetic progressions. The proof uses their consecutive terms to count the original sets. It also shows that for n ≥ 15, every hypothetical larger family without a common point must have multiple members that fail to be progressions after deleting any specified x.

At n = 15, a family with no common point and 107 or more members would have to consist entirely of sets of size at most nine. The second certificate also rules out all such families with a nine-term AP member. The remaining case is open here. The unrestricted problem also allows a common point. Do not describe 106 as the unrestricted maximum.

## How to review

1. Read [the all-order proof](deletion/DELETION.md). The [replay instructions](deletion/DELETION.md#replay-and-limitations) give one command sequence for the primary and independent calculations. The large-order argument starts at 5,000. The finite computations cover every smaller order required by the proof.
2. Read [the order-15 argument](order15/README.md). Run `python3 -B order15/verify.py` from this folder to check the construction, recompute the fixed-centre bound and replay the exclusion trees. Adding `--regenerate` also compares a fresh search with all recorded streams. Both the replay and regeneration passed.
3. See [the Lean verification instructions](deletion/DELETION.md#lean-check-and-its-scope). A separate [interval argument](INTERVAL.md) treats the case where, for some x, the sets avoiding x have a common point and their pairwise intersections are intervals. It is not required for either computation.
4. See [the search plan](EXTENSION_PLAN.md) and [the source notes for the earlier work](https://github.com/twinkevangelism/erdos-research/blob/3f320070842a3b290c5d5586a4c9316aef009763/problem272/SOURCES.md). The problem is [Erdős #272](https://www.erdosproblems.com/272). [Yang](https://arxiv.org/abs/2607.23004) treats the common-point maximum. [Albayrak](https://zenodo.org/records/24780738) asks the stronger question for families with no common point.

Independent computations checked the finite inequalities and the 395,382 colouring cases. They are ordinary programs, not Lean certificates. Lean 4.33.1 checked the construction for every n ≥ 3 and a conditional counting result. The upper bounds are not formalized in Lean. No outside peer review has been obtained.
