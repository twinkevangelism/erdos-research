# Erdős 272 · two verified ranges for review

[Order 100 update](ORDER100.md) covers ten of the 27 groups in the branch without a common point among the small non-APs.

In this problem, every two sets must meet in an evenly spaced sequence. We want to know how large the family can be. One way to split the problem is to look only at the small sets that are themselves **not** evenly spaced.

| Question | What the current calculations cover |
|---|---|
| What if those small sets have no shared point? | All the required cases at 800, 801, 802, 803, 804 and 805. Small means size at most the order divided by 12, rounded down. |
| What if the shared point first disappears at size 21 and the shortest set has size 16? | That one configuration at every order from 300 through 805. |
| What if the small sets do share a point? | A separate argument is required. This package does not certify that branch or the overall cutoff. |

The useful change is a restriction on where the extra points of an almost evenly spaced set can go. Existing intervals force large parts of the set to be evenly spaced. An extra point in the wrong position violates an intersection rule. We count the positions still available and use them jointly with the other bounds. This makes it possible to check many orders together.

[Mathematical argument](BRIDGE.md) · [Verification instructions and comparison](REPRODUCE.md)

The smaller claim across 506 orders used 35 order blocks and 4,096 integer certificates. Generation took 240.11 seconds. The command **python -B slice21.py** checks this claim alone. The code checks every span and every possible number of missing intervals for this fixed pair of sizes. The six overlapping orders are also covered by the main calculation. The results are not additive.

SHA-256 of **slice21.gz**

~~~text
75bfc4e90b81e701ba988a3df450b47ef1cfcc6d4953aa0952b843b3805de078
~~~

Both results rely on the written inequalities. The machine checks recompute the integer arithmetic, with a second implementation for combining coefficients in the six-order result. Outside mathematical review and verification of the separate shared-point branch remain important before changing the overall threshold.
