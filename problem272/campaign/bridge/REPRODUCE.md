# Replaying the first-cut calculations

For scope and the mathematical argument start with [BRIDGE.md](BRIDGE.md). The default commands below read the accompanying archives without modifying them. Run from this directory. The negative tests in **checks.py** deliberately print two incomplete-coverage lines and check that each is rejected.

~~~text
python -B replay.py
python -B audit.py
python -B slice21.py
python -B checks.py
python -B apfast.py
~~~

Each check uses the Python standard library. The main and secondary replay require the complete range 800 through 805. The separate slice check requires exactly the range 300 through 805 for $m=21,v=16$ only. Passing the slice test cannot fill any other pair. These commands do not call a proof assistant.

## Discovery

The exploratory runs used Python 3.12.16 on Windows, one solver thread and single-threaded numerical libraries per job. At most two numerical jobs ran concurrently. There was no GPU, external service, random seed, compiled project executable or formal build. NumPy 2.3.5 and highspy 1.16.1 are needed only to find new multipliers or run the comparison. The solver minimizes the negative sum of column counts subject to the given inequalities over nonnegative reals. Each suggested positive dual multiplier above the numerical inclusion threshold is scaled by $10^{13}$ and rounded up. Every retained output then passes through integer arithmetic.

To repeat discovery use a working copy. A fixed-size experiment, a comparison and the independent multi-order experiment used these commands.

~~~text
python -B generate.py first.gz 805,21,21,16,16 805,21,21,2,12 805,21,21,13,15 805,21,21,17,21
python -B benchmark.py
python -B slice21.py --build
~~~

The last command rebuilds **slice21.gz** in the working copy. The script starts at 805, proposes integer order blocks, bisects the proposed width on failure and stops only after reaching 300. Always replay before accepting a new archive.

In the 800–805 run the roots in **bridge.gz** are the exact inclusive input list. The following command extracts them and attempts a fresh search on the same regions with the final inequalities. This can produce a different tree from the archived one. The archived search reused some old trees and initially used the weaker local pool bound.

~~~text
python -B -c "from replay import read; from generate import generate; generate('fresh.gz',[tuple(a) for a,t in read('bridge.gz')])"
python -B replay.py fresh.gz 800 805
~~~

The generator records only trees it closes. It reports a narrow unresolved box if depth 19 is insufficient. A successful process exit by itself has no force. The archive checker requires complete coverage independently of any generation log. For a transfer test use **python -B transfer.py test.gz bridge.gz 798 799** in a working copy, then **python -B replay.py test.gz 798 799**. No result for all pairs at either of those orders is asserted here.

## What changed

At order 805 with $m=21,v=16$, here is the signed upper bound minus $B(805)$ from **benchmark.py**. Each row is a point in the auxiliary parameters. Both columns use the refined local cost. The unrestricted-position column switches off the interval-zone restriction in the mark calculation only.

| Span $w$ | Missing $H$ | With restricted positions | With unrestricted positions |
|---:|---:|---:|---:|
|710|5,000|−15,274|+14,428|
|760|15,000|−15,895|+11,695|
|800|20,000|−24,144|+4,181|
|804|20,000|−25,966|+2,661|
|804|30,000|−17,416|+9,419|

Negative or zero suffices to exclude a violation. Positive entries indicate an inconclusive upper bound. These comparisons do not constitute an independent proof for a whole parameter range. They isolate one useful improvement and do not estimate a general speedup.

Early attempts to cover wide rectangles, including a direct embedding from 770 into 805, left unresolved boxes. The combined 800–805 run split the affected parameter ranges. No required region is omitted in the final 800–805 claim. Further work should first check compatibility with the complementary branch, then target the unverified order 799 for all first sizes and shortest sizes.
