#!/usr/bin/env bash
# Run from any directory with a Mathlib v4.19.0 checkout and its matching Lake.
set -euo pipefail
src=$(cd "$(dirname "$0")" && pwd)
mathlib=${1:?Pass the path to a Mathlib v4.19.0 checkout with its cache installed}
out=$(mktemp -d)
cd "$mathlib"
lake env lean --version
for mod in ChainSquares ChainForward ChainMellin ChainJensen ChainBound ChainCrystal E7Certificate EightVertices; do
  echo "Checking $mod"
  LEAN_PATH="$out${LEAN_PATH:+:$LEAN_PATH}" lake env lean --root="$src" -o "$out/$mod.olean" "$src/$mod.lean"
done
python3 "$src/check_bell.py"
