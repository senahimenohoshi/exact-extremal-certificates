#!/usr/bin/env python3
"""Full consecutive n>=10 certificate audit. No PDFs, no numerical optimizers.

All scripts are included to verify finite n=10..13 and new n>=14 / V10 tail.
Uses Python standard library. Proof obligations in V17_PROOF.md and
*.tex included as editable text, not automatically checked by these scripts.
"""
from pathlib import Path
import subprocess, sys
root=Path(__file__).resolve().parent
scripts=[
 'early/verify_fr10_qutrit.py',
 'early/verify_d11_qutrit.py',
 'early/verify_d12_compact.py',
 'early/verify_v15.py',
 'verify_v17.py'
]
with (root/'COMPLETE_AUDIT.log').open('w') as logfile:
 for name in scripts:
  result=subprocess.run([sys.executable,str(root/name)],capture_output=True,text=True,timeout=100)
  logfile.write('\n===== '+name+' exit='+str(result.returncode)+' =====\n'+result.stdout+result.stderr)
  assert result.returncode==0,(name,result.stdout,result.stderr)
  print('PASS',name)
print('All consecutive n>=10 analytical dependencies have passed their claimed arithmetic checks.')
