#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python verify_v93_exact_blocks.py
python verify_v94_120.py
python verify_v95_phase.py
