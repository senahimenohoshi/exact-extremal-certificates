#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
echo '[1/7] V22 E7 finite exact proof'
python3 V22/verify_v22.py
echo '[2/7] V22 protocol Weyl subgroup sampling'
python3 V22/sample_v22.py >/dev/null
echo '[3/7] V23 D4-D18 exact finite certificates'
python3 V23/verify_v23.py
echo '[4/7] V23 ADE rank-two exact checks'
python3 V23/verify_ade_local.py
echo '[5/7] V24 independent finite Bell objective checks'
python3 V24/verify_v24_finite.py
echo '[6/7] V25 E6 full matrix and E8 strict inequality'
python3 V25/verify_v25.py
echo '[7/7] V25 E6 51,840-chamber exhaustive check'
python3 V25/search_E6_onebit.py
printf '\nPASS: all finite verification scripts completed.\n'
