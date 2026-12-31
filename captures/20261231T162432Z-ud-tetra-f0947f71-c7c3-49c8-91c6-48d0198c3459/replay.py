"""Run all three finite checks and compare the saved receipts."""
import json
from pathlib import Path
import subprocess
import sys
if not __debug__: raise SystemExit('Run with assertions enabled')
root=Path(__file__).resolve().parent
subprocess.run([sys.executable,'-B','check.py'],cwd=root,check=True)
for name in ['mini','full9']:
    result=subprocess.check_output([sys.executable,'-B',name+'.py'],cwd=root)
    if json.loads(result)!=json.loads((root/(name+'.json')).read_text()):
        raise SystemExit('Mismatch in '+name)
    print('PASS: '+name+' direct unrestricted wedge and both controls',flush=True)
print('Physical Promotion = 0. Analytic arguments require separate review.')
