#!/usr/bin/env bash
# Usage: bash problem151/verify_order41.sh [--check] GENG DRAT_TRIM PALOMAR_CHECKOUT
set -euo pipefail

preflight=false
if [[ ${1:-} == --check ]]; then
    preflight=true
    shift
fi
if [[ $# -ne 3 ]]; then
    printf 'Usage: %s [--check] GENG DRAT_TRIM PALOMAR_CHECKOUT\n' "$0" >&2
    exit 2
fi
geng="$(realpath "$1")"
drat="$(realpath "$2")"
palomar="$(realpath "$3")"
cd "$(dirname "$0")/.."
bash problem151/verify_clique4.sh --check "$geng" "$drat"
bash papers/151/replay_palomar.sh --check "$palomar"
if "$preflight"; then
    lake --version
    exit 0
fi

printf '%s\n' '=== Clique-four proof evidence ==='
bash problem151/verify_clique4.sh "$geng" "$drat"
printf '%s\n' '=== Catalogue input to the clique-five proof ==='
timeout 30s python3 problem151/audit_r36_catalogue.py problem151/ramsey_36_17.g6 problem151/ramsey_35_13.g6
printf '%s\n' '=== Public K4-free theorem and order-41 specialization ==='
bash papers/151/replay_palomar.sh "$palomar"
printf '%s\n' 'Order-41 replay passed. See problem151/AUDIT.md for the written arguments and published inputs.'
