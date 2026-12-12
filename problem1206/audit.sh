#!/usr/bin/env bash
# Focused private + public import audit using the exact commands in Verify.lean.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p .scratch
out=.scratch/Audit1206.lean
{
  printf 'module\n\nimport all problem1206.PrefixDensity\nimport all problem1206.Gap\nimport Lean\n\n'
  sed -n '/^-- Begin #1206 audit$/,/^-- End #1206 audit$/p' Verify.lean
} > "$out"
grep -q '^run_cmd do' "$out"
if [ "${1:-}" = --prepare-only ]; then exit 0; fi
lake build problem1206.Gap
lake env lean "$out"
