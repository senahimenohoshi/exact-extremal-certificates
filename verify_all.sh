#!/usr/bin/env bash
# Verify all 4 Lean 4 certificates (against a Mathlib v4.19.0 checkout)
# and all 38 Python verification entry points (stdlib-only except three scripts needing sympy:
# verify_E7_4design.py, verify_v13.py, verify_psd_chsh_lift.py).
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

echo "=== Python Exact Verification (38 entry points) ==="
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

python3 "$repo/bell-rank-dichotomy/classical-window-witnesses-v9/certificates/verify_v9.py"
python3 "$repo/bell-rank-dichotomy/one-seed-theorem-v10/certificates/verify_v10.py"
python3 "$repo/bell-rank-dichotomy/one-seed-theorem-v10/certificates/verify_schmidt.py"
python3 "$repo/bell-rank-dichotomy/rank6-d8-clifford-v11/certificates/verify_v11.py"
python3 "$repo/bell-rank-dichotomy/schmidt-number-witness-v13/verify_fr10_qutrit.py"
python3 "$repo/bell-rank-dichotomy/schmidt-number-witness-v13/verify_d11_qutrit.py"
python3 "$repo/bell-rank-dichotomy/schmidt-number-witness-v13/verify_v13.py"
python3 "$repo/bell-rank-dichotomy/d12-rank5-intervals-v14/verify_d12_compact.py"
python3 "$repo/bell-rank-dichotomy/sparse-game-statistics-v16/code/verify_sparse_game.py"
python3 "$repo/bell-rank-dichotomy/sparse-game-statistics-v16/code/science_statistics.py"
python3 "$repo/bell-rank-dichotomy/sparse-game-statistics-v16/code/compare_d8_strategies.py"
python3 "$repo/bell-rank-dichotomy/complete-dimension-theorem-v17/run_complete_audit.py"
python3 "$repo/bell-rank-dichotomy/e7-deletion-criticality-v19/verify_v19.py"
python3 "$repo/bell-rank-dichotomy/e7-onebit-simulation-v20/verify_v20_stdlib.py"
python3 "$repo/bell-rank-dichotomy/e7-onebit-simulation-v20/verify_group_twirl_independent.py"
python3 "$repo/bell-rank-dichotomy/e7-noise-threshold-v21/verify_v21.py"
python3 "$repo/bell-rank-dichotomy/e7-noise-threshold-v21/check_extension.py"

python3 "$repo/bell-root-systems/scripts/check_bell.py"
python3 "$repo/bell-root-systems/scripts/verify_dn.py"
python3 "$repo/bell-root-systems/scripts/verify_dn_v4.py"
python3 "$repo/bell-root-systems/scripts/verify_dn_open.py"
python3 "$repo/bell-root-systems/scripts/verify_typeA.py"
python3 "$repo/bell-root-systems/scripts/verify_typeB10.py"

python3 "$repo/alkane-trees-sigma/scripts/check.py"
python3 "$repo/alkane-trees-sigma/scripts/isomers.py"

echo "All 4 Lean 4 files and 38 Python verification entry points passed."
