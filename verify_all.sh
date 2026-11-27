#!/usr/bin/env bash
# Verify all Lean 4 certificates (against a Mathlib v4.19.0 checkout) and Python scripts.
set -euo pipefail

repo=$(cd "$(dirname "$0")" && pwd)
mathlib=${1:?Pass the path to a Mathlib v4.19.0 checkout with its cache installed}

echo "=== Lean 4 Verification ==="
(
  cd "$mathlib"
  lake env lean --version
  for f in \
    "$repo/bell-e7-fr10/lean/E7Certificate.lean" \
    "$repo/alkane-trees-sigma/lean/Carbon.lean" \
    "$repo/alkane-trees-sigma/lean/Cells.lean" \
    "$repo/alkane-trees-sigma/lean/EightVertices.lean"
  do
    echo "Checking $(basename "$f")"
    lake env lean "$f"
  done
)

echo "=== Python Exact Verification ==="
python3 "$repo/bell-e7-fr10/scripts/check_bell.py"
python3 "$repo/alkane-trees-sigma/scripts/check.py"
python3 "$repo/alkane-trees-sigma/scripts/isomers.py"
echo "All checks passed."
