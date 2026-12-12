#!/usr/bin/env bash
# Run from the repository root with the pinned toolchain and dependencies.
# This checks the proof bodies with reduced imports. It does not test the
# full dependency graph, module boundaries, or any finite search result.
set -euo pipefail

src=.lake/packages/formal_conjectures/FormalConjectures/ErdosProblems/272.lean
printf '%s  %s\n' 0cb0ce577a44238bf48789de396bba72ce5ffedef6a3572a4a233561a3596418 "$src" | sha256sum -c -
grep -Fxq 'import FormalConjectures.ErdosProblems.«272»' <(head -1 problem272/Graph.lean)
grep -Fxq 'import problem272.Graph' <(head -1 problem272/Structural.lean)
mkdir -p .scratch
d=$(mktemp -d "$PWD/.scratch/compact272.XXXXXXXX")
echo "Writing compact check inputs to $d"

# Copy the upstream license and definitions verbatim, ending before the
# placeholder answer. Drop only the first import line in each proof file.
{
  sed -n '1,15p' "$src"
  echo 'import Mathlib.Combinatorics.SimpleGraph.Clique'
  echo 'import Mathlib.Order.Interval.Finset.Nat'
  echo 'import Mathlib.Data.Finset.Powerset'
  echo 'import FormalConjecturesForMathlib.Combinatorics.AP.Basic'
  echo 'open Finset'
  sed -n '/^namespace Erdos272/,/^  sSup /p' "$src"
  echo 'end Erdos272'
  tail -n +2 problem272/Graph.lean
  tail -n +2 problem272/Structural.lean
} > "$d/Test.lean"
{
  echo 'import Test'
  echo
  grep '^#print axioms Erdos272\.' Verify.lean
} > "$d/VerifyTest.lean"
sha256sum "$d/Test.lean" "$d/VerifyTest.lean"
test "$(grep -c '^#print axioms Erdos272\.' "$d/VerifyTest.lean")" = 19

lake env lean -DautoImplicit=false -DrelaxedAutoImplicit=false -R "$d" -o "$d/Test.olean" "$d/Test.lean"
LEAN_PATH="$d" lake env lean -R "$d" "$d/VerifyTest.lean" | tee "$d/axioms.log"
python3 -OB problem272/audit_lean.py "$d/axioms.log"
