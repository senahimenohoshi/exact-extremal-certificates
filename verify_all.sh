#!/usr/bin/env bash
# Verify all 4 Lean 4 certificates (against a Mathlib v4.19.0 checkout)
# and all 21 exact Python verification scripts (stdlib-only except verify_E7_4design.py using sympy).
set -euo pipefail

repo=$(cd "$(dirname "$0")" && pwd)
mathlib=${1:?Pass the path to a Mathlib v4.19.0 checkout with its cache installed}

echo "=== Lean 4 Verification (4 files) ==="
(
  cd "$mathlib"
  lake env lean --version
  for f in \
    "$repo/bell-root-systems/lean/E7Certificate.lean" \
    "$repo/alkane-trees-sigma/lean/Carbon.lean" \
    "$repo/alkane-trees-sigma/lean/Cells.lean" \
    "$repo/alkane-trees-sigma/lean/EightVertices.lean"
  do
    echo "Checking $(basename "$f")"
    lake env lean "$f"
  done
)

echo "=== Python Exact Verification (21 scripts) ==="
python3 "$repo/bell-rank-dichotomy/scripts/verify_v8.py"
python3 "$repo/bell-rank-dichotomy/scripts/verify_analytic_bounds.py"
python3 "$repo/bell-rank-dichotomy/scripts/verify_rank6.py"
python3 "$repo/bell-rank-dichotomy/scripts/verify_fixed_dim.py"
python3 "$repo/bell-rank-dichotomy/scripts/verify_infinite_d8.py"
python3 "$repo/bell-rank-dichotomy/scripts/verify_gaussian_projection.py"
python3 "$repo/bell-rank-dichotomy/finite-rank5-d13-d15/verify_v15.py"
python3 "$repo/bell-rank-dichotomy/finite-rank5-d13-d15/verify_d15.py"
python3 "$repo/bell-rank-dichotomy/finite-rank5-d13-d15/verify_d15_independent.py"
python3 "$repo/bell-rank-dichotomy/three-families-and-e7-v18/verify_v18.py"
python3 "$repo/bell-rank-dichotomy/three-families-and-e7-v18/verify_crossroot_tail.py"
python3 "$repo/bell-rank-dichotomy/three-families-and-e7-v18/verify_E7_4design.py"
python3 "$repo/bell-rank-dichotomy/three-families-and-e7-v18/verify_E7_statistics.py"

python3 "$repo/bell-root-systems/scripts/check_bell.py"
python3 "$repo/bell-root-systems/scripts/verify_dn.py"
python3 "$repo/bell-root-systems/scripts/verify_dn_v4.py"
python3 "$repo/bell-root-systems/scripts/verify_dn_open.py"
python3 "$repo/bell-root-systems/scripts/verify_typeA.py"
python3 "$repo/bell-root-systems/scripts/verify_typeB10.py"

python3 "$repo/alkane-trees-sigma/scripts/check.py"
python3 "$repo/alkane-trees-sigma/scripts/isomers.py"

echo "All 4 Lean 4 files and 21 Python exact scripts passed."
