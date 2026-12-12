#!/usr/bin/env bash
# From the repository root. No finite CPU cutoff unless LIMIT is set in seconds.
set -euo pipefail
mkdir -p .scratch runs
work=$(mktemp -d "$PWD/.scratch/generate272.XXXXXXXX")
out=$(mktemp -d "$PWD/runs/generate272.XXXXXXXX")
echo "Writing generation logs and raw certificates to $out"
trap 'rm -rf -- "$work"' EXIT
for n in 13 14; do
    g++ -DORDER="$n" -std=c++20 -O3 -march=native -Wall -Wextra -pedantic \
        problem272/core.cpp -o "$work/core$n"
done
cat > "$out/ranges" <<'LIST'
13 0 299 plain
14 0 583 plain
14 584 584 reverse
14 585 600 avoid
14 601 678 reverse
14 679 681 avoid
14 682 699 reverse
14 700 741 reverse
14 742 742 reverse
14 743 743 plain
14 744 744 plain
14 745 747 plain
14 748 751 plain
LIST
export work out
export LIMIT="${LIMIT:-0}"
# The worker exit code distinguishes a witness, timeout and completion.
xargs -n4 -P "${JOBS:-1}" bash -ec '
    stem="$out/$1-$2"
    "$work/core$1" "$2" "$3" "$LIMIT" "$stem.bin" "$4" > "$stem.log"
    grep -Fxq "canonical_excluded=$2..$3" "$stem.log"
    echo "completed $1 $2..$3 $4"
' _ < "$out/ranges"
while read -r n lo hi mode; do
    cat "$out/$n-$lo.bin" >> "$out/$n.bin"
done < "$out/ranges"
for n in 13 14; do
    gzip -dc "problem272/evidence/$n.bin.gz" | cmp - "$out/$n.bin"
    sha256sum "$out/$n.bin"
done
echo 'Both complete proof streams match.'
