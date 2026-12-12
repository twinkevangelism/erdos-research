# Finite prefix solver and run record

The endpoint search covers $M=12$ and every $12\le N\le256$. It
produced 31 constant intervals and 35 endpoint certificates, including
the six planned checkpoints. All 245 values replayed successfully. See
[checker_main.log](checker_main.log) for the independent integer check
and [profile.log](profile.log) for the comparison with separate optima.

## Reproduction

Run in `problem1206/`. Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0,
bundled HiGHS 1.8.0. Each job uses one thread. The numerical solvers
use seed 0, with zero relative MIP gap. No other randomness is used.
The witness MILP limit is 120 s per call and the candidate boundary
search allows 90 s per feasibility call. Any failure raises an exception.
Replay uses only the Python standard library.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
python3 -B -O checker.py --M 12 --N 256 --plateaus certificates/plateaus.json

# Regenerate all 35 proofs with the supplied witness suggestions.
python3 -B -u solver_plateaus.py --manifest certificates/plateaus.json --output .scratch/solver-rebuild
python3 -B -O checker.py --M 12 --N 256 --plateaus .scratch/solver-rebuild/plateaus.json

# To rediscover the intervals and witnesses too, omit --manifest.
python3 -B -u solver_plateaus.py --limit 256 --output .scratch/solver-fresh
python3 -B -O checker.py --M 12 --N 256 --plateaus .scratch/solver-fresh/plateaus.json

# Small controls or individual endpoints
python3 -B solver.py --controls --output .scratch/solver-controls
python3 -B solver.py --output .scratch/solver-main 12 16 32 64 128 256
```

The proposed intervals come from descending endpoint searches. For fixed
$N$, minimize $t$ with binary omission variables $x_v$, subject to
$\sum_{v\in e}x_v\ge1$ for every collision support $e$ and
$\sum_{v\le m}x_v\le mt$ for every required prefix. Compute the achieved
density $d$ back from the witness using exact rational arithmetic. Search
backward for the greatest earlier endpoint admitting the least $k/m>d$
over the current window. This uses binary search over conflict endpoints.
Between them, appending all new integers preserves the pair condition
and cannot lower any prior minimum. All proposed boundaries and values
are checked separately.

The upper certificate at a left endpoint rules out the next larger
rational with any permitted denominator **at that endpoint**. For
$N\le64$ the solver branches on an unhit edge, in decreasing incidence
order, returning one child per possible omission in sorted vertex order.
The branches may overlap. Each disjoint unhit edge in a prefix costs an
additional omission. A packing that exceeds the remaining budget closes
that branch.

At larger $N$ each split assigns one free vertex both ways. A linear
relaxation helps choose that vertex and proposes nonnegative weights
for leaves. At target $q$, let $b_m=\lfloor m(1-q)\rfloor$ minus the
omissions already fixed by $m$. For weights $w_e$ on unhit conflicts and
$u_m$ on prefix budgets, a valid completion would satisfy

$$
\sum_e w_e-\sum_m u_m b_m
\le\sum_{v\ \mathrm{free}}
\max\left(0,\sum_{e\ni v}w_e-\sum_{m\ge v}u_m\right).
$$

Indeed the weighted left side is at most the sum of those coefficients
times the unknown omission bits. Each weighted leaf certifies the strict
reverse inequality with integers. The checker validates each collision
from its support, both children at every split, and the witness by direct
enumeration of unordered pairs with repetition. The floating-point
optimizer supplies no premise in this argument. Monotonicity then fills
the gaps between a left-end upper proof and the corresponding right-end
witness.

## Run history, 12 December 2026 UTC

The exploratory pilot completed the six primary cases by 12:27:51.
The 136 controls took 0.033 s. The separate pilot commands
`python3 solver.py 12 16 32 64` and `python3 -u solver.py 128 256`
took 0.023 s and 40.155 s. For cross-checking, the pilot also swept all
$N=12,\ldots,64$ (0.384 s) and $65,\ldots,127$ (30.699 s). Interrupted
development probes were confined to $N=256$. A 5 s witness MILP, a 15 s
proof-tree sizing probe and a 90 s alternative joint optimization of
the plateau boundary timed out. The final methods closed that endpoint
and the entire interval with no interrupted ranges.

[Discovery log](solver-discovery.log) records two overlapping descents.
The lower run took 11.624 s. The upper run reused the pilot witness at
256 and took 180.234 s. At their overlap the left endpoint 120 and
value $97/120$ agreed, so the witness through 164 superseded the one
through 128. The archived command without `--manifest` does both
descents as a single pass, solving for the witness at 256 too.

Three one-thread jobs built the final proofs using disjoint slices of
the combined manifest. Some ran concurrently. The logs show the exact
invocations, elapsed wall time and uncompressed bytes per endpoint.
The temporary input files contain the rows of `certificates/plateaus.json`
whose endpoints lie in the stated ranges.

| Endpoints | Constant intervals | Elapsed | Log |
| --- | ---: | ---: | --- |
| 12–166 | 21 | 4.403 s | [low](solver-low.log) |
| 167–206 | 5 | 17.427 s | [middle](solver-middle.log) |
| 207–256 | 5 | 97.896 s | [high](solver-high.log) |

All 35 endpoint files matched the job outputs in the original run.
The generator compresses simultaneous certificates over 100,000 bytes
with gzip and a zero timestamp. This distribution stores the N = 228
certificate as plain JSON for inspection. Its bytes match the decompressed
solver output exactly. For regeneration, use a fresh directory and compare
the uncompressed records. Both readers accept either format, with one
file per endpoint. Numerical suggestions may differ on other versions.
The verifier checks the mathematics independently of those choices.

## A weighted proof at the first gap

For each row below, $a^3+d^3=b^3+c^3$. Thus a valid set must omit
at least one of $a,b,c,d$. The last column gives 30 units of required
omission weight in total.

| $(a,b,c,d)$ | Common sum | Weight |
| --- | ---: | ---: |
| (1,9,10,12) | 1729 | 3 |
| (2,9,15,16) | 4104 | 3 |
| (2,18,20,24) | 13832 | 1 |
| (10,19,24,27) | 20683 | 4 |
| (4,18,30,32) | 32832 | 5 |
| (2,15,33,34) | 39312 | 3 |
| (9,16,33,34) | 40033 | 1 |
| (17,26,36,39) | 64232 | 3 |
| (12,31,33,40) | 65728 | 1 |
| (4,36,40,48) | 110656 | 2 |
| (6,27,45,48) | 110808 | 1 |
| (12,38,43,51) | 134379 | 3 |

The sum of weights mentioning a vertex is at most 7 on $[1,14]$, 6 on
$[15,21]$, 5 on $[22,36]$ and 3 thereafter. Let $h(m)$ count omissions
through $m$. A minimum density strictly above $44/51$ implies
$h(14)\le1$, $h(21)\le2$, $h(36)\le4$, $h(51)\le6$.
Counting weight by omitted vertices therefore gives

$$
30\le h(14)+h(21)+2h(36)+3h(51)\le1+2+8+18=29,
$$

a contradiction. The complement of $\{9,18,27,33,39,48,51\}$ in
$[1,51]$ attains $44/51$. Its direct pair-sum check is in the
independently replayed endpoint certificate. The weighted contradiction
is an alternative to that certificate's upper tree.
