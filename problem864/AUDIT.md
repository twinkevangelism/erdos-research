# Lean verification

The [combined audit](../INTEGRATION.md#lean-coverage) checks 154 named
declarations across six problems, including all 20 for #864.
The project-log command below checks all 154 reports.

## Original draft verification

**The full project build and axiom audit passed.** An independent run
using Lean 4.33.1 completed 8,995 jobs, including the upstream problem
statement and [Reflection.lean](Reflection.lean). The separate run of
[Verify.lean](../Verify.lean) gave 42 reports, including all 20 new
declarations through `Erdos864.weighted_interval_explicit`. Each reported
only `propext`, `Classical.choice` and `Quot.sound`. Build warnings concerned
inherited placeholders in the archived #137 and #963 statements.

An earlier build stopped after 900 seconds while compiling dependencies.
Its attempted audit produced no reports. The completed run above supersedes it.

The committed `lean-toolchain` and `lake-manifest.json` are unchanged.
The isolated audit used Lean 4.33.1 on x86-64 Linux, commit
`819816b2e0a3bf405af45ae5c7af2491d8f5bee6`, Lake 5.0.0-src+819816b.
FormalConjectures is pinned at `f606af160664c5a10952e9a957b100a1cd45bbeb`
and Mathlib at `0df444a360eaa60ab8c11dca51a86af692955474`.

## Full project reproduction

Run from the repository root with the pinned toolchain. The last command
checks the report against all names requested by `Verify.lean`.

```bash
set -e
mkdir -p runs
lake exe cache get >runs/cache.log 2>&1
lake build >runs/build.log 2>&1
lake env lean Verify.lean >runs/verify.log 2>&1
python3 -BO problem864/audit_lean.py --project-log runs/verify.log
```

## Separate importing-module verification

[The audit program](audit_lean.py) checks the SHA-256 of the entire
pinned `FormalConjectures/ErdosProblems/864.lean` before extracting the
two input definitions. It builds `Isolated864.lean` from those exact
definitions plus the unchanged text after `namespace Erdos864` in
[Reflection.lean](Reflection.lean), using eight direct Mathlib imports.
It runs a separate `Verify864.lean` importing that compiled module. The
upstream conjecture and its nested lower-bound variant are absent from this
environment. The production import remains unchanged in the branch.

```bash
python3 -BO problem864/audit_lean.py --inventory
python3 -BO problem864/audit_lean.py --isolated
python3 -BO problem864/test_audit.py -v
```

The input file digest is
`daf645019ab16c5d48d2c699dac2583ad21755c010062ba4547c667149818c74`.
The exact proof body digest is
`5d1fa39f81370f882254cb823107a9685dee7892068218c42c75527f5388388a`.
With `lean -j1 -DautoImplicit=false -DrelaxedAutoImplicit=false` the
module build took 46.224 s and the importing audit took 292.191 s.
Both exited 0. The complete transcript is in
[isolated.txt](evidence/isolated.txt).

All 22 reports listed precisely `propext`, `Classical.choice` and
`Quot.sound`. This covers `Erdos864.sumRepresentations`,
`Erdos864.HasAtMostOneRepeatedSum` and all four new definitions and
sixteen new theorems. Among the latter are

* `Erdos864.reflection_of_distinct_starts` and
  `Erdos864.card_differenceStarts_le_two`,
* `Erdos864.weighted_difference_le_one`,
* `Erdos864.weighted_translate_bound` for arbitrary nonempty finite shifts,
* `Erdos864.weighted_interval_bound` for the candidate inequality, and
* `Erdos864.weighted_interval_explicit` for the explicit fourth-root error.

The transcript lists the two input definitions and all 20 additions.
[Verify.lean](../Verify.lean) requests the 20 additions alongside the
existing project declarations. There are no additional nested user
declarations in the proof. The checker compares fully qualified names
and multiplicities. Seven negative controls, including a changed nested
name, missing or duplicated reports and an unapproved dependency, were
rejected with Python assertions disabled. This establishes independence
from the two inherited placeholders for the checked proof body.
The count of equality cases, threshold algebra, stability and diameter
arguments remain written deductions. No finite search is used in Lean.
