# Verification record · 12 December 2026

The [combined audit](../INTEGRATION.md#lean-coverage) checks 154 named
declarations across six problems, including 23 for #1206. The separate
module audit still covers 67 constants, including those 23.

## Original draft verification

**The full repository build and axiom audit passed.** An independent
reviewer applied the #1206 changes to base
`099e6a40bb820ece1d9f9a7479789a630da315cb` with the pinned dependencies.
`lake build` completed all 8,995 jobs. Warnings about `sorry` came from
the inherited #137 and #963 statements. The importing run of
[`Verify.lean`](../Verify.lean) checked 45 named declarations, including
the 23 added here. The module traversal also checked all 67 constants
in the two new modules, including 40 private ones. These counts overlap.
Every audited dependency was among `propext`, `Classical.choice` and
`Quot.sound`.

The Lean checks include the uniform criterion and the upper bound at 51.
The matching witness, first strict gap and full table rely on the
[finite certificates](#finite-certificates). The analytic arguments
remain separate written results. Run all commands from the repository root.

## What is kernel checked

The two new modules compile with Lean 4.33.1 (commit
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6`), Lake 5.0.0-src+819816b and
the project options `autoImplicit=false` and `relaxedAutoImplicit=false`.
The formalization uses the pinned definitions from the two
`FormalConjecturesForMathlib` modules. Its left-hand proposition is the
one in the [pinned problem](SOURCES.md#exact-formal-target), including
`A.Infinite`, `A.lowerDensity` and the image of the natural cube map.
Neither new file imports the upstream problem file. Both inherited
placeholders and the other problems' files are untouched.

* Formal Conjectures `f606af160664c5a10952e9a957b100a1cd45bbeb`.
  SHA-256 of `FormalConjectures/ErdosProblems/1206.lean` is
  `576f322b1d9cce5e674127aab62adfbfe376d64e775bffe6b8bb774a3bc90fbe`.
* Mathlib `0df444a360eaa60ab8c11dca51a86af692955474`.
  Both `lean-toolchain` and `lake-manifest.json` match the base.
* [Targeted build](runs/targeted-build.log) passed, 3016 jobs including
  cached dependencies, 342.068 s. [Full #1206 audit](runs/private-audit.log)
  passed on Lake's object files. The audit imports both modules with
  `import all` and extracts the same commands as [Verify.lean](../Verify.lean).
  It prints axiom dependencies for all 23 named source declarations, then
  enumerates all module constants, prints their axioms and rejects every
  dependency outside `propext`, `Classical.choice` and `Quot.sound`.
  All 46 names in `problem1206.PrefixDensity` and 21 in `problem1206.Gap`
  passed, including 40 private and four other generated names. Earlier
  public-only checks are [here](runs/core-audit.log) and [here](runs/combined-audit.log).

The following commands are the standard build and two separate audit entry points.

```sh
lake exe cache get
lake build
lake env lean Verify.lean
bash problem1206/audit.sh
```

The last command builds just the required modules, generates
`.scratch/Audit1206.lean` and runs the importing audit. It can also be
replayed with `bash problem1206/audit.sh --prepare-only` followed by
`lake build problem1206.Gap` and `lake env lean .scratch/Audit1206.lean`.

### Earlier build attempts

The logs below document the original runs before the successful independent
full build and importing audit reported above.

Elan 4.5.0 and the pinned toolchain were installed locally under
`.scratch/elan`. See [bootstrap](runs/bootstrap.log). The
[first cache attempt](runs/cache.log) ran out of disk while extracting
files. After making space locally, [cache retry](runs/cache-retry.log)
completed all 8,690 entries, 6,496 previously decompressed and 2,194
remaining. The [dependency build](runs/prebuild.log) also passed. The
local checkout of Mathlib was made shallow at the same commit to save space.
No dependency was upgraded. Under heavy filesystem contention the retry and
targeted runs used one Lean thread and a temporary memory-backed mirror
of unmodified Lean and Mathlib files. This is a local read cache only.
For the direct audit the pinned `lean -j1 .scratch/Audit1206.lean` read the
Lake-built objects with the project dependency paths. Logs use `$REPO`
in place of the local path where needed. Initial disk-full output is abridged.

The [first repository-wide build](runs/build-initial.log)
was interrupted after about six minutes under I/O pressure. The
[second run](runs/build-retry.log) ended at the 360 s cap (exit 124).
At that point only 41 of the 266 utility modules imported by the
inherited aggregate had built. Both [first](runs/verify-initial.log) and
[second](runs/verify-retry.log) invocations of `lake env lean Verify.lean`
stopped at the missing inherited `137.olean` before reaching the new
commands. The later independent review completed both root commands.

The [focused invocation](runs/lake-audit.log) using the default command
path also reached its 260 s limit. [Retried under Lake](runs/lake-audit-retry.log)
with the pinned binary and the memory-backed read path explicitly
selected, the complete #1206 audit passed in 24.188 s. Its 67-name
result agrees with the independent direct import above. The wrapper
only prepends the read paths and executes the same pinned compiler,
as recorded in that log.

## Finite certificates

Run `bash problem1206/reproduce.sh` offline. The checked-in
[combined replay](runs/reproduction.log) also used the comparison option
below. No external Python packages, optimization library or website are needed
for the default replay. The scripts use Python 3.12.16 with `-B -O`, one
thread and `PYTHONHASHSEED=0`. The linked replay took 12.735 s. The [final offline
run](runs/offline.log) also passed with site packages disabled (`-S`) in
11.623 s, including the comparison of all 53 small curve rows integrated
from [this cross-check](runs/checker_aux.log).
For the historical comparison, the [b-file](https://oeis.org/A401479/b401479.txt)
used in this run had SHA-256
`59bdc4f527be645852057bdcf33ecfbfb8739fc0f5a3c970eeebbeab1242fdfa`.

```sh
mkdir -p .scratch
curl -fLsS https://oeis.org/A401479/b401479.txt -o .scratch/b401479.txt
bash problem1206/reproduce.sh --oeis .scratch/b401479.txt
```

1. [Predictions](runs/checker_predictions.txt) were made independently
   before seeing solver results. The correction at $N=16$ for small $M$
   is retained. [Exhaustive controls](runs/checker_tests.log) covered
   all 131,070 subsets in $1\le N\le16$, comparing all 136 choices of
   $1\le M\le N$. An independent search by minimal omission sets checks
   the two curves through 64. Tests cover diagonal pairs, 1729, the first
   gap, packing and weighted leaves, missing branches, bad bounds, malformed
   numbers and duplicate keys. Negative tests run with assertions disabled.
2. [checker.py](checker.py) validates each witness from scratch by
   enumerating every unordered pair including the diagonal and evaluating
   its rational minimum. The next higher rational candidate after $d<1$
   is $\min_{M\le m\le N}(\lfloor dm\rfloor+1)/m$.
   At $p/q$ the allowed omissions through $m$ are
   $\lfloor m(q-p)/q\rfloor$. The checker validates each conflict at the
   point of use and checks every branch. See [the pruning proof](runs/solver-notes.md).
   A missing collision in heuristic generation cannot validate a bad
   witness or make an upper bound unsound.
3. [profile.py](profile.py) checks that the 31 consecutive intervals
   cover 12 through 256 without a gap. On each, monotonicity combines
   the upper certificate at its left end and a lower witness at its
   right end. It independently establishes the *running minimum* of
   separate optima. The 18 record endpoints have matching certificates.
   Restrictions of those witnesses plus 22 additional sets meet the
   current record at **each** intervening endpoint. This does not claim
   exact individual maxima at every nonrecord. The OEIS comparison agrees
   on all 245 running minima and supplies no premise to the proof.
4. [replay_differences.py](replay_differences.py) imports neither solver
   nor primary checker. It checks unique positive cube differences and
   works with strict-improvement budgets. Its [log](runs/differences.log)
   records 35 simultaneous and 18 separate certificates, 5,098 branches,
   848 packing and 4,857 weighted leaves, plus nine negative tests.
   [evidence.py](evidence.py) tests five more envelope corruptions.
   The final shell step also checks the small tables for the written
   dilation argument.

## Regeneration and failed attempts

The [solver record](runs/solver-notes.md) gives complete commands, flags,
versions, seeds, pilot limits, branching logic, times and interrupted
probes. All six primary cases finished in the initial bounded pass.
The 5 s witness, 15 s sizing and 90 s boundary probes at 256 gave
no exclusions. The successful method separated candidate optimization
from exact integer replay of proof trees. No endpoints are missing
from the reported interval.

The optional regeneration dependencies were already present. To isolate
them on another machine and rebuild the separate envelope into scratch use

```sh
python3 -m venv .scratch/venv
. .scratch/venv/bin/activate
python3 -m pip install -r problem1206/requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
timeout 540 python3 -u problem1206/envelope.py --out problem1206/.scratch/rebuilt/envelope
python3 -B -O problem1206/profile.py --root problem1206/.scratch/rebuilt --envelope-only
python3 -B problem1206/plot.py
```

[Endpoint pilot](runs/endpoint-pilot.log) records a 3 s heuristic limit
per mixed-integer call, using library defaults for the HiGHS seed and
internal thread count. Its timeouts at 240, 256, 268, 273 and 300 establish
nothing. [A certificate pilot](runs/envelope-pilot.log) then tested selected
records with a 120 s process cap. The first envelope run failed while
writing [extra witnesses](runs/envelope-diskfull.log) on a full disk.
The [successful rerun](runs/envelope.log) used
`OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 timeout 540 python3 -u problem1206/envelope.py`,
one thread, seed 0, and a 60 s cap per extra witness suggestion.
There are no claims from interrupted probes or for simultaneous $N>256$.
The plot uses the checked CSV. No visual measurement enters the results.
