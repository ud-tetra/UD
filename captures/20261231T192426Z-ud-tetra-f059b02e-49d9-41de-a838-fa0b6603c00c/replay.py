"""Verify all finite receipts. Saved-witness mode is the default."""
from pathlib import Path
import hashlib, sys, json
if not __debug__: raise SystemExit('Enable assertions')
base=Path(__file__).resolve().parent
assert sys.argv[1:] in ([],['--search'])
for line in (base/'SHA256SUMS').read_text().splitlines():
    sha,f=line.split('  ')
    if hashlib.sha256((base/f).read_bytes()).hexdigest()!=sha:
        raise SystemExit('File changed: '+f)
import pair_and_cuts as pair
import origins, dual, ud_integer_provenance as policy
read=lambda f: json.loads((base/f).read_text())
g=read('governance.json')['sources']
assert g[0]['digests']==g[1]['digests']
assert g[0]['worked_output_sha256']==g[1]['worked_output_sha256']
assert hashlib.sha256((base/'ud_integer_provenance.py').read_bytes()).hexdigest()==g[0]['digests']['scripts/ud_integer_provenance.py']
r=pair.result()
assert r==read('pair_and_cuts.json')
doc=policy.load(base/'origins.json')
assert doc==origins.make(r)
lines=policy.verify(doc)
assert (base/'arithmetic.txt').read_text().splitlines()==lines+['PASS arithmetic and branch checks only']
print("PASS: pinned checker, unreduced ledger, covers and exact one-pair trial",flush=True)
cert=read('dual.json')
if '--search' in sys.argv:
    current=dual.check()
    print('Search witness SHA-256:',current['witness_sha256'])
    print('Identical original witness:',current['witness_sha256']==cert['witness_sha256'])
else:
    path=base/'Y.i32'
    if not path.exists(): raise SystemExit('Use the complete replay ZIP for Y.i32 or run replay.py --search.')
    assert hashlib.sha256(path.read_bytes()).hexdigest()==cert['witness_sha256']
    current=dual.check(source=path)
    assert current==cert
assert current['green_pin_determinant']==r['trial']['det']
assert current['shift_raw']==r['trial']['comparison']
assert int(current['direct_minimum_raw'][0])>0 and int(current['direct_minimum_raw'][1])>0
assert int(current['enclosed_minimum_integer_row_margin'])>0
print('PASS: 3081 rows, direct and enclosed lower certificates')
print('PASS: two full pair copies < separator < four-slot energy. Fixed signed links only.')
print('Physical Promotion = 0. Analytic sections require separate review.')
