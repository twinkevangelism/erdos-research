#!/usr/bin/env bash
# Deterministic C++ enumeration, raw-definition comparison and exact controls.
set -euo pipefail
export LC_ALL=C
export PYTHONHASHSEED=0
cd "$(dirname "$0")/.."
mkdir -p .scratch runs
work=$(mktemp -d runs/replay864.XXXXXXXX)
echo "Output directory $work"
TIMEFORMAT='elapsed_seconds=%3R user_seconds=%3U system_seconds=%3S'
g++ --version | head -n 1
python3 --version
echo "Single threaded, no randomized enumeration"
run_stage() {
    local name=$1
    shift
    echo "$name"
    { time timeout 600s "$@" >"$work/$name.txt" 2>"$work/$name.err"; } 2>"$work/$name.time" || {
        cat "$work/$name.time" "$work/$name.err" >&2
        return 1
    }
    cat "$work/$name.time"
}
run_stage predict python3 -BO problem864/check.py
run_stage compile g++ -std=c++20 -O3 -Wall -Wextra -Wpedantic -Wconversion -Wshadow -Werror \
    problem864/enumerate.cpp -o .scratch/enumerate864
run_stage solve .scratch/enumerate864
echo "0287f48d54d6967855a7d6812a5046b96887d8a5ec5d703e16f2d27ad881f516  $work/solve.txt" | sha256sum --check
run_stage check python3 -BO problem864/check.py "$work/solve.txt"
tail -n 3 "$work/check.txt"
run_stage rejection python3 -BO problem864/test_check.py -v
run_stage audit_tests python3 -BO problem864/test_audit.py -v
run_stage relations python3 -BO problem864/relations.py
tail -n 1 "$work/relations.txt"
run_stage completion python3 -BO problem864/completion.py
tail -n 1 "$work/completion.txt"
run_stage renewal python3 -BO problem864/renewal.py
cat "$work/renewal.txt"
run_stage increments python3 -BO problem864/increments.py
cat "$work/increments.txt"
echo "All stages passed."
