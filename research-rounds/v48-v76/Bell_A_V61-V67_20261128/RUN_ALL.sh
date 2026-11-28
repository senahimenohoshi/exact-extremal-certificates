#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
for f in verify_v61_v64.py verify_v64_optimum.py verify_v67_scaling.py verify_small_integer_witnesses.py verify_finite_13_exact.py verify_rank6_20_exact.py verify_lower_cardinality.py verify_rank6_lower_cardinality.py; do
  echo "================= $f ================="
  python "$f"
done
