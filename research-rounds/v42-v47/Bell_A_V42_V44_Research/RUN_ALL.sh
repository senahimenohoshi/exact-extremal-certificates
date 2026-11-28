#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python verify_v42_v43.py
python verify_v42_numeric_full_hessian.py
python verify_v44_variance.py
python verify_v45_bivector_sector.py
python verify_v46_sharpener.py
python verify_v47_14th_gap.py
