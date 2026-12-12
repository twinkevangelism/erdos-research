#!/usr/bin/env bash
# Audit a prepared checkout. Keep stdout of the importing module pristine.
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p .scratch
run=$(mktemp -d .scratch/integration.XXXXXXXX)
echo "Verification logs: $run"
lake build 2>&1 | tee "$run/build.log"
lake env lean Verify.lean > "$run/root.log"
python3 -B problem151/check_axioms.py root "$run/root.log"
python3 -B problem272/audit_lean.py "$run/root.log"
python3 -B problem864/audit_lean.py --project-log "$run/root.log"
bash problem1206/audit.sh > "$run/modules.log"
grep -Fx 'checked 46 declarations in problem1206.PrefixDensity' "$run/modules.log"
grep -Fx 'checked 21 declarations in problem1206.Gap' "$run/modules.log"
python3 -B problem272/deletion/check_lower.py "$PWD" > "$run/lower.log"
tail -1 "$run/lower.log"
python3 -BOO problem151/test_check_axioms.py
python3 -BOO problem151/test_dimacs_coverage.py
python3 -BOO problem151/test_projection_certificates.py
python3 -BOO problem151/order50/test_swap_cap.py
python3 -B test_python_verifiers.py
python3 -BOO problem963/check_witness.py
python3 -BOO problem963/test_worker_status.py > "$run/workers.log"
echo "Lean audits and verifier regression checks passed."
