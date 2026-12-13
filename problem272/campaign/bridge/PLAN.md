# Erdős 272 · coupled counting experiment

Private local follow-up to the order 17 and first-cut work. Base 1566d69.
The team B checkout at bf04103 is unavailable on this machine. Do not
import numerical conclusions from that calculation into the new checker.

For distinct subsets of [n] with nonempty AP pairwise intersections, test
the upper bound B = 1 + choose(n,2) + floor((n-1)/4). Focus on the case
where nonprogressions through size floor(n/12) have no common point. Test
n=805 first, then 300..805 and explore 100..299. Treat the complementary
case separately. For each n take the first size m with empty intersection,
and v the shortest member. Range 2 ≤ v ≤ m ≤ floor(n/12). For each pair
combine lower bounds on the number of triples with unfilled AP hull,
the possible progressions by step, the weight carried by pairs of hits
in small members, and the scarcity of near-progressions. Try to exploit
joint constraints which separate checks miss. Visit large or dangerous
cases first if helpful. A case is excluded only by a sufficient inequality.
All unexplored and failed cases are left open. Compare to a weakened
variant and use direct tests on small sets and independent arithmetic
as controls. One CPU thread, no GPU, exploratory computations under 10
minutes per run. Use integer checks after any floating-point exploration.
No public push or interaction with ongoing team checkouts.

Inputs include the repo's pair-degree.md and Li Xiang's Erdos272
development sources at e73774037872e5668a87099153c070d812d2c9f9.
Keep contributions here separate from any external Lean theorem or
claim of priority.
