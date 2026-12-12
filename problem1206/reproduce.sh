#!/usr/bin/env bash
# Replay the archived finite results without external packages or network access.
set -euo pipefail
cd "$(dirname "$0")/.."
export PYTHONHASHSEED=0 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p problem1206/.scratch
out=$(mktemp -d problem1206/.scratch/controls.XXXXXX)
trap 'rm -rf -- "$out"' EXIT
set -x
python3 -VV
python3 -B -O problem1206/profile.py
python3 -B -O problem1206/replay_differences.py
python3 -B -O problem1206/evidence.py "$@"
python3 -B -O problem1206/solver.py --controls --output "$out"
python3 -B -O problem1206/test_checker.py -v --controls "$out"
python3 -B -O - <<'PY'
from pathlib import Path
src = Path("problem1206/REVIEW.md").read_text()
exec(compile(src.split("```python\n", 1)[1].split("\n```", 1)[0], "REVIEW.md §5", "exec"))
PY
echo 'PASS: finite replay, controls and dilation arithmetic'
