#!/usr/bin/env bash
# Usage: bash problem151/verify_clique4.sh [--check] /path/to/geng /path/to/drat-trim
set -euo pipefail

preflight=false
if [[ ${1:-} == --check ]]; then
    preflight=true
    shift
fi
if [[ $# -ne 2 ]]; then
    printf 'Usage: %s [--check] /path/to/geng /path/to/drat-trim\n' "$0" >&2
    exit 2
fi
geng="$(realpath "$1")"
drat="$(realpath "$2")"
for executable in "$geng" "$drat"; do
    if [[ ! -x "$executable" || -d "$executable" ]]; then
        printf 'Expected an executable file at %s\n' "$executable" >&2
        exit 2
    fi
done
for program in g++ python3 timeout cmp mktemp lake; do
    command -v "$program" >/dev/null || { printf 'Missing %s\n' "$program" >&2; exit 2; }
done
python3 - <<'PY'
from importlib.metadata import PackageNotFoundError, version
import sys

if not __debug__ or sys.version_info < (3, 10):
    sys.exit("Replay requires Python 3.10+ with assertions enabled")
try:
    pysat_version = version("python-sat")
except PackageNotFoundError:
    pysat_version = None
if pysat_version != "1.9.dev25":
    sys.exit("Install python-sat==1.9.dev25 to regenerate the archived CNFs")
PY
if "$preflight"; then
    printf '%s\n' 'Clique-four replay prerequisites found'
    exit 0
fi
cd "$(dirname "$0")/.."
run="$(mktemp -d)"
trap 'rm -rf -- "$run"' EXIT

printf '%s\n' '=== Independent census, density and controls ==='
timeout 30s python3 problem151/audit_counts.py
timeout 30s python3 problem151/audit_controls.py --drat-trim "$drat"
timeout 30s python3 problem151/profile_screen.py --json > "$run/census.json"
cmp "$run/census.json" problem151/profile_census.json

printf '%s\n' '=== Sparse catalogue and required SAT proofs ==='
g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic problem151/zero_lone_audit.cpp -o "$run/sparse"
timeout 60s "$geng" -q -D6 13 8:14 | timeout 60s "$run/sparse" --survivors \
    > "$run/sparse.g6" 2> "$run/sparse.csv"
cmp "$run/sparse.csv" problem151/zero13/sparse.csv
cmp "$run/sparse.g6" problem151/zero13/sparse-survivors.g6
timeout 120s python3 problem151/replay_zero13.py "$drat" --catalogue "$run/sparse.g6"

printf '%s\n' '=== Exact profile certificates and minimum residuals ==='
timeout 30s python3 problem151/profile_support_certificates.py problem151/profile_support_certificate.jsonl
timeout 30s python3 problem151/shared_residuals.py --replay problem151/shared_residual_certificates.jsonl
timeout 30s python3 problem151/fourteen.py
timeout 30s python3 problem151/sixteen.py --replay problem151/sixteen_certificate.json
timeout 30s python3 problem151/eighteen_theta.py --replay problem151/eighteen_theta_certificate.json
timeout 30s python3 problem151/profile_wedges.py --replay problem151/profile_wedge_certificates.jsonl
timeout 30s python3 problem151/pure_catalogues.py
timeout 30s python3 problem151/profile_exclusive.py --replay problem151/profile_exclusive_certificates.jsonl
timeout 30s python3 problem151/profile_shared_slots.py --replay problem151/profile_shared_slot_certificates.jsonl
python3 problem151/clique4_coverage.py

printf '%s\n' '=== Lean reduction audit ==='
lake build
lake env lean Verify.lean | tee "$run/axioms"
python3 - "$run/axioms" <<'PY'
import re
import sys
from pathlib import Path

expected = set(re.findall(r"^#print axioms (Erdos151\.\w+)$", Path("Verify.lean").read_text(), re.M))
found = {}
for name, axioms in re.findall(r"'(Erdos151\.\w+)' depends on axioms: \[([^\]]*)\]",
                               Path(sys.argv[1]).read_text()):
    found[name] = set(filter(None, (value.strip() for value in axioms.split(","))))
for name in re.findall(r"'(Erdos151\.\w+)' does not depend on any axioms", Path(sys.argv[1]).read_text()):
    found[name] = set()
assert expected and found.keys() == expected
assert all(axioms <= {"propext", "Classical.choice", "Quot.sound"} for axioms in found.values())
print(f"Audited axioms of {len(expected)} Lean reduction declarations")
PY

printf '%s\n' 'All 92 clique-four profiles covered by the documented proof and replay chain'
