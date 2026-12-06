#!/usr/bin/env bash
# Usage: bash papers/151/replay_palomar.sh [--check] /path/to/pinned/palomar-checkout
set -euo pipefail

preflight=false
if [[ ${1:-} == --check ]]; then
    preflight=true
    shift
fi
if [[ $# -ne 1 ]]; then
    printf 'Usage: %s [--check] /path/to/pinned/palomar-checkout\n' "$0" >&2
    exit 2
fi
external="$(realpath "$1")"
commit=71e8ad9a24d8239e4a28acc28155cf387be6a9dd
if [[ "$(git -C "$external" rev-parse HEAD)" != "$commit" ]]; then
    printf 'Expected Palomar HEAD %s at %s\n' "$commit" "$external" >&2
    exit 2
fi
for program in tar mktemp timeout tee python3 lake; do
    command -v "$program" >/dev/null || { printf 'Missing %s\n' "$program" >&2; exit 2; }
done
if "$preflight"; then
    printf 'Palomar replay prerequisites found at %s\n' "$commit"
    exit 0
fi
cd "$(dirname "$0")/../.."
adapter="$PWD/papers/151/PalomarOrder41.lean"
run="$(mktemp -d)"
trap 'rm -rf -- "$run"' EXIT
mkdir "$run/source"
git -C "$external" archive "$commit" | tar -xf - -C "$run/source"
audit="$run/axioms"

# Use our pinned 4.33.1 cache, as also used in the upstream author's
# local check. The public Comparator run uses the package's own pin.
lake env bash -c '
    set -euo pipefail
    cd "$1"
    export LEAN_PATH="$PWD:$LEAN_PATH"
    lean --version
    for module in Definitions Degeneracy ThroughTen ThroughEleven Twelve \
        RamseyBounds35And39 RamseyBound46 RamseyBound52 BikovAndSeymour
    do
        printf "%s\n" "$module"
        timeout 420s lean -o "Proofs/$module.olean" "Proofs/$module.lean"
    done
    timeout 180s lean -o Solution.olean Solution.lean | tee "$3"
    timeout 300s lean -j 1 "$2" | tee -a "$3"
' audit "$run/source" "$adapter" "$audit"

python3 - "$audit" <<'PY'
import re
import sys
from pathlib import Path

reports = dict(re.findall(r"'([\w.]+)' depends on axioms: \[([^\]]*)\]",
                          Path(sys.argv[1]).read_text()))
expected = {"Erdos151.cliqueTransversal_partial"} | {
    f"Erdos151Order41Audit.{name}" for name in
    ("H41_eq_ten", "order41_cliqueFreeFour", "order41_from_high_clique_exclusions")
}
assert __debug__ and expected <= reports.keys()
for name in expected:
    assert set(reports[name].split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}
print("Palomar theorem and order-41 adapter passed the axiom audit")
PY
