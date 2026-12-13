# Two-vertex extensions

Search plan, 13 December 2026. Screen WOWII 189 and 199 together.
Use five fixed ten-vertex cores (Petersen, its complement, a pentagonal
prism, a ten-cycle and K(4,6)). These include sparse, dense, bipartite
and nonbipartite cores with very different obstructions. For each add
vertices 10 and 11 with arbitrary links to each of 0–9 and each other.
All 21 bits are independent. No isomorphism reduction. Include a case
only if the resulting graph is connected. This is a bounded family,
not all graphs of order twelve.

For each of 1,024 links of vertex 10, compute possible endpoints of
Hamiltonian paths for each nonempty subset of the first 11 vertices.
If vertex 11 ends a spanning path it sees one endpoint for the full set.
If internal, removing it splits the path into paths on complementary
nonempty subsets. It must see an endpoint of each. The converse joins
those paths, so the test is exact. Group sufficient endpoint pairs by
their first endpoint. Test all 2,048 final masks. On connected failures
check every distance by BFS, then the largest allowed induced tree size
using the exact connectivity from vertex deletions. One tree of order
connectivity plus three rules out 199. Save any candidate for separate
verification. Test the Hamiltonian filter against the existing Python
subset DP on a deterministic sample including disconnected cases and
positive controls. Single thread, no random seed. Benchmark Petersen
first and allow at most five minutes per core. Stop on a candidate.

## Results

GCC 14.2.0, C++20, one thread, no random seed. All runs exited zero.
Counting assignments with multiplicity, there were 10,485,760 cases,
10,475,520 connected cases and 77,750 connected cases without a
Hamiltonian path. None met either counterexample criterion.

| Core | Nontraceable connected | Of those with connectivity ≥3 | Seconds |
| --- | ---: | ---: | ---: |
| Petersen | 40 | 0 | 0.045 |
| Petersen complement | 10 | 0 | 0.039 |
| Pentagonal prism | 10 | 0 | 0.041 |
| Ten-cycle | 3,962 | 0 | 0.031 |
| K(4,6) | 73,728 | 37,496 | 0.193 |

All cores are connected. With the new edge present there are 1024²−1
connected assignments per core and without it there are 1023². A
separate endpoint DP on the whole graph reproduced 120 sampled path
decisions. This is a control, not independent validation of the full
enumeration. The first four families offered no high-connectivity
nontraceable cases. For 199 change the core family before scaling.
In particular K(4,6) already contains an induced seven-vertex star, so
for connectivity at most four that core cannot help.

~~~bash
set -e
mkdir -p runs
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror extensions.cpp -o runs/extensions
for i in 0 1 2 3 4; do
  timeout 300s runs/extensions "$i" >"runs/$i.log"
done
python3 -BOO check_extensions.py runs
~~~
