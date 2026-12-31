"""Verify the frozen replay payload. Run from an extracted copy."""
import sys,subprocess,hashlib,json
from pathlib import Path
root=Path(__file__).resolve().parent
if not __debug__: raise SystemExit('Run with assertions enabled.')
for line in (root/'SHA256SUMS').read_text().splitlines():
    key,name=line.split('  ')
    if hashlib.sha256((root/name).read_bytes()).hexdigest()!=key:
        raise SystemExit('Payload mismatch '+name)
for file,result in [('spectral.py','spectral.json'),('verify_bound.py','receipt.json'),('compare.py','compare.json')]:
    out=subprocess.check_output([sys.executable,'-B',file],cwd=root)
    if json.loads(out)!=json.loads((root/result).read_text()):
        raise SystemExit('Result mismatch '+result)
    print('PASS',file,result,flush=True)
