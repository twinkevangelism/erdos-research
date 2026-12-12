#!/usr/bin/env bash
# Run this from the repository root. JOBS is the number of replay processes.
set -euo pipefail
mkdir -p .scratch runs
work=$(mktemp -d "$PWD/.scratch/verify272.XXXXXXXX")
trap 'rm -rf -- "$work"' EXIT
cd problem272
g++ -std=c++20 -O3 -march=native -Wall -Wextra -pedantic -DNDEBUG replay.cpp -o "$work/replay"
python3 -OB test_checker.py -v
python3 -OB test_replay.py "$work/replay" -v
python3 -OB witnesses.py
python3 -OB check_lower.py evidence/positive.log
python3 -OB check_short.py
python3 -OB check_tables.py
python3 -OB classify.py
python3 -OB check_options.py
python3 -OB checker.py graph --n 13
for n in 1 2 3 4 5 6; do python3 -OB checker.py brute --n "$n"; done
for n in 9 10 11 12 13; do python3 -OB audit_clique.py "$n" evidence/n"$n"*.log; done
python3 -OB audit_certificates.py "$work/replay" --jobs "${JOBS:-1}"
