# Reproducing the finite audits

From the repository root, run the replay with Bash, GNU core utilities,
a C++20 compiler and Python 3. No third-party Python packages are needed.

```bash
set -eo pipefail
mkdir -p runs
bash problem864/replay.sh | tee runs/replay864.log
replay=$(awk '/^Output directory / {print $3; exit}' runs/replay864.log)
python3 -BO problem864/check.py "$replay/solve.txt"
```

Each replay prints a fresh directory under `runs/` and records every
stage's stdout, stderr and timing there. The final command independently
checks the generated certificate. Keep `$replay` set in the same shell for
the optional compiler checks below.

## Search and completeness

Both implementations visit $N=1,\ldots,16$ and then all integer masks in
$[0,2^N)$, in increasing order. Bit $a-1$ represents $a$. There is no
symmetry reduction, sampling, or pruning except rejection by the sum
hypothesis. Each eligible set is tested at all $h=1,\ldots,N$.

* [The C++ enumerator](enumerate.cpp) removes the lowest element $x$
  after using it. In its current suffix every $y$ satisfies $y\ge x$.
  Shifting that suffix left by $x+1$ sets bit $x+y$ for every such $y$,
  through bit 32 in a 64-bit word. Within each row there are no duplicates.
  OR-ing intersections with previous rows therefore marks exactly the totals
  with at least two representations. If there are two such bits the
  hypothesis fails. The membership test at $s-x$ recovers every endpoint
  once. A positive difference $j$ has starts given by the overlap of the
  mask with its right shift by $j$. The code checks the full histogram,
  reflections, first and second moments, deficit and Cauchy bound. Twice
  the squared moment has integer coefficients in $\mathbb Q(\sqrt2)$.
  The sign is checked before any squaring. Coefficients are below $10^6$
  in magnitude since $N,h,k\le16$, $L\le31$ and each window has at most
  16 marks. The squared comparisons fit signed 64-bit integers.
* [The independent checker](check.py) lists the unordered pairs with
  replacement and groups by total. Its predictions were run before
  comparison with solver output. For $u=k-r$ it compares the rational
  part of the gap $p=\mathrm{RHS}-u^2-r^2/2$ with $ur\sqrt2$. It rejects
  $p<0$ directly and otherwise tests $p^2-2u^2r^2$ with exact fractions.
  It derives each line again, checks all bytes, and tests EOF.
* Certificate rows are canonical unsigned decimal `N mask s Rmask`,
  separated by single spaces and terminated by LF. The Sidon sentinel is
  `s=Rmask=0`. The file has 15,057 rows, 213,125 bytes and SHA-256
  `0287f48d54d6967855a7d6812a5046b96887d8a5ec5d703e16f2d27ad881f516`.
  [Controls](test_check.py) include a fixed midpoint, a three-representation
  sum, two repeated totals, negative gaps of both sign types and 23
  malformed certificates. All malformed inputs failed with assertions disabled.

## Coverage and timing

Debian 13, x86-64, GNU g++ 14.2.0-19, Python 3.12.16 and Bash 5.2.37.
All computations here are single-threaded, deterministic and have no
random seed. The replay sets `PYTHONHASHSEED=0`, `LC_ALL=C`, with
`timeout 600s` per stage. Compiler command and other flags are in the
executable script. The initial checker prediction, solver and comparison
took 2.607, 0.067 and 2.791 seconds respectively. All ranges completed.
No counterexample was found. The 19 ties are explained by (1).

| N | Masks | Eligible | Sidon | Exceptional | Maximum k | Windows | Ties |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 2 | 2 | 0 | 1 | 2 | 2 |
| 2 | 4 | 4 | 4 | 0 | 2 | 8 | 2 |
| 3 | 8 | 8 | 7 | 1 | 3 | 24 | 2 |
| 4 | 16 | 15 | 13 | 2 | 3 | 60 | 1 |
| 5 | 32 | 27 | 22 | 5 | 4 | 135 | 1 |
| 6 | 64 | 50 | 36 | 14 | 4 | 300 | 1 |
| 7 | 128 | 89 | 57 | 32 | 5 | 623 | 1 |
| 8 | 256 | 150 | 91 | 59 | 5 | 1200 | 1 |
| 9 | 512 | 244 | 140 | 104 | 5 | 2196 | 1 |
| 10 | 1024 | 394 | 216 | 178 | 5 | 3940 | 1 |
| 11 | 2048 | 631 | 317 | 314 | 6 | 6941 | 1 |
| 12 | 4096 | 999 | 463 | 536 | 6 | 11988 | 1 |
| 13 | 8192 | 1539 | 668 | 871 | 6 | 20007 | 1 |
| 14 | 16384 | 2335 | 962 | 1373 | 6 | 32690 | 1 |
| 15 | 32768 | 3469 | 1359 | 2110 | 7 | 52035 | 1 |
| 16 | 65536 | 5101 | 1919 | 3182 | 7 | 81616 | 1 |
| **All** | **131070** | **15057** | **6276** | **8781** | **7** | **213765** | **19** |

The exceptional count includes 4,861 rows with a midpoint. In the final
[replay](evidence/replay.txt), prediction took 2.972 s, compilation 0.579 s,
enumeration 0.058 s, independent verification 2.832 s and certificate
controls 0.242 s. The report parser controls took 0.274 s.
The per-stage logs are generated in the replay directory.

A `-DNDEBUG` build and an instrumented build reproduced identical bytes.
LeakSanitizer reported that it could not run under ptrace. With leak
detection disabled the address and undefined-behavior checks finished in
0.155 s. For a separate I/O control writing to `/dev/full` yielded exit 1.

```bash
g++ -std=c++20 -O3 -DNDEBUG problem864/enumerate.cpp -o .scratch/nd864
.scratch/nd864 >"$replay/nd864.txt" && cmp "$replay/solve.txt" "$replay/nd864.txt"
g++ -std=c++20 -O1 -g -D_GLIBCXX_ASSERTIONS -fsanitize=undefined,address \
  -fno-sanitize-recover=all -fno-omit-frame-pointer problem864/enumerate.cpp \
  -o .scratch/asan864
ASAN_OPTIONS=detect_leaks=0 .scratch/asan864 >"$replay/asan864.txt" && cmp "$replay/solve.txt" "$replay/asan864.txt"
if .scratch/nd864 >/dev/full; then echo "Expected write failure" >&2; exit 1; fi
```

## Extensions and limits

* [relations.py](relations.py) rebuilt the sets independently from sums
  and tested both moments and the blended projection using integer
  coefficients in $\mathbb Q(\sqrt{17})$. All 8,781 exceptional rows
  passed at $1\le h\le2N+1$, with 126,525 tests through $N$ and 135,306
  above $N$ (7.621 s). Exactly 110 rows had a hit, each with a single
  $x=y=z$ relation. A larger control, $\{1,2,3,7,19,53,75\}$ at $h=69$,
  has four hits with $hP_h=96$. The initial hand tally overlooked
  $3\cdot19=4+53$. The corrected control checks the actual four tuples.
* [completion.py](completion.py) checked the finite signed coefficients
  of (10) separately at each nonzero displacement, over every subset of
  the outsiders in each exceptional row (1.037 s). Of the 20,277 choices,
  20,093 remained admissible after reflection and 184 failed the raw sum
  condition. All coefficient tests passed. Checking a signed coefficient
  bound at every displacement suffices for the corresponding weighted
  sum for any nonnegative even triangular kernel.
* [renewal.py](renewal.py) checked 1,020 exact tables, $m=1,\ldots,20$
  and diameters $0,\ldots,50$, 26,520 translates, 1,840 kernel tests,
  726 endpoint tests and 14,520 increments (1.240 s).
* [increments.py](increments.py) included all 255 sets of diameters
  1 through 8 with both endpoints fixed. It checked 1,793 window pairs,
  2,048 projections, 26,365 increments and 28,413 averages (1.048 s).

The last two scripts test finite identities. Neither the asymptotic
estimates nor sparsity at growing scales follow from these data.
There were no interrupted computational subranges. The separate Lean
build status is in [AUDIT.md](AUDIT.md).
