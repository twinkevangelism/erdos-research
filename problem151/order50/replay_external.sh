#!/usr/bin/env bash
# Run from the research root with a clean, disposable Palomar checkout.
set -euo pipefail
checkout="$(realpath "${1:?supply a dedicated Palomar checkout}")"
if [[ "$(git -C "$checkout" rev-parse HEAD)" != 71e8ad9a24d8239e4a28acc28155cf387be6a9dd ]]; then
    exit 2
fi
git -C "$checkout" diff --quiet HEAD --
python3 problem151/order50/witnesses.py "$checkout"
lake env bash -euo pipefail -c '
    cd "$1"
    export LEAN_PATH="$PWD:$LEAN_PATH"
    lean --version
    for mod in Definitions Degeneracy ThroughTen ThroughEleven Twelve \
        RamseyBounds35And39 RamseyBound46 RamseyBound52 BikovAndSeymour
    do
        echo "$mod"
        timeout 420s lean -j 1 -o "Proofs/$mod.olean" "Proofs/$mod.lean"
    done
    timeout 180s lean -j 1 -o Solution.olean Solution.lean
    timeout 180s lean -j 1 --root="$2" -o Order50Adapter.olean "$2/Order50Adapter.lean"
    timeout 180s lean -j 1 --root="$2" "$2/VerifyExternal.lean"
' audit "$checkout" "$PWD/problem151/order50"
