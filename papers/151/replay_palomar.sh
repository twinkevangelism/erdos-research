#!/usr/bin/env bash
# Usage: bash papers/151/replay_palomar.sh /path/to/pinned/palomar-checkout
set -euo pipefail

if [[ $# -ne 1 ]]; then
    printf 'Usage: %s /path/to/pinned/palomar-checkout\n' "$0" >&2
    exit 2
fi
external="$(realpath "$1")"
commit=71e8ad9a24d8239e4a28acc28155cf387be6a9dd
[[ "$(git -C "$external" rev-parse HEAD)" == "$commit" ]]
[[ -z "$(git -C "$external" status --porcelain --untracked-files=no)" ]]
cd "$(dirname "$0")/../.."
adapter="$PWD/papers/151/PalomarOrder41.lean"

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
    timeout 180s lean -o Solution.olean Solution.lean
    timeout 180s lean "$2"
' audit "$external" "$adapter"
