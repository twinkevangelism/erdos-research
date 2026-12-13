# Bounded path-cache experiment

The optional flag `--learn-paths` stores the internal row edges used
by successful bounded path searches. Within one incidence matrix,
all cross edges stay fixed. Any later partial graph containing that
row-edge set already contains the same spanning path. The cache is
cleared before each new matrix, keeps at most 256 entries, and removes
supersets of an existing certificate. Forgetting entries affects speed
only. Defaults are unchanged.

Both quick and guided searches construct certificates on the successful
recursion unwind. Failed or budget-exhausted searches never store a
certificate. Tests reconstructed the graph containing just the fixed
cross edges and each learned row-edge set, independently checked its
spanning path by subset DP, and checked cache reuse.

The [plan](PLAN_PATH_CACHE.md) bounded this experiment to two benchmarks.
The 2,000-profile starting prefix was too fast to time reliably.
On the harder order-14 connectivity-four range [66000,67000), one
paired run took **47.218 seconds without learning and 44.558 seconds
with it**, using GCC 14.2.0, one worker and no seed. This is a modest
single-run timing difference, not a general speed guarantee.

Both modes explored exactly 3,173,714 branches and found no candidate.
Learning reused 4,922 certificates, with 2,825 insertions over the
run. It saved repeated bounded path checks without reducing branches
in this sample. The feature remains optional.

The [records](evidence/path-cache/) include both modes. The successful
baseline run covers [66000,67000), extending the earlier confirmed
connectivity-four prefix to [0,67000). The full case is still open.

## Reproduce

From the repository root, compile the search and witness tests.

```bash
mkdir -p counterexamples/runs
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror counterexamples/independent.cpp -o counterexamples/runs/cache
g++ -O3 -std=c++20 -Wall -Wextra -Wpedantic -Werror counterexamples/test_path_cache.cpp -o counterexamples/runs/test_cache
counterexamples/runs/test_cache
```

The witness test validated 550,048 successful paths and cache hits,
using both bounded path methods on small graphs with independent
column sets. The existing `verify.py` default regression suite passed.

Repeat the following command first without the last flag, then with it.
Each recorded run exited zero.

```bash
timeout 120 counterexamples/runs/cache 14 4   --row-symmetry --all-path-starts --guided-paths   --prefix-connectivity --possible-connectivity   --profile-range 66000 67000 --learn-paths
```

Compare counters with `evidence/path-cache/hard-base.log` and
`hard-learn.log`. Times vary. A timeout does not complete the range.
