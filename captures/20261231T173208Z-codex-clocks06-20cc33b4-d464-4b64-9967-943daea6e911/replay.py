"""Verify payload and regenerate results, without editing the supplied record."""
from pathlib import Path
import argparse,json,hashlib,math,subprocess,sys,os
ROOT=Path(__file__).resolve().parent
def compare(a,b,key=''):
    if isinstance(a,dict):
        assert set(a)==set(b),key
        for n,t in a.items():compare(t,b[n],key+'/'+n)
    elif isinstance(a,list):
        assert len(a)==len(b),key
        for i,(x,y) in enumerate(zip(a,b)):compare(x,y,key+f'/{i}')
    elif isinstance(a,float):
        assert math.isfinite(b) and math.isclose(a,b,rel_tol=2e-6,abs_tol=1e-9),(key,a,b)
    else:assert a==b,(key,a,b)
if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable checks")
    ap=argparse.ArgumentParser();ap.add_argument('--exe',default='ngspice');ap.add_argument('--math-only',action='store_true')
    p=ap.parse_args()
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        digest,n=line.split('  ',1)
        assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==digest,n
    print('PASS inventory',flush=True)
    for script,stem in [('clock_check','clock'),('joint','joint'),('packet_check','packet'),('circuit','circuit')]:
        if p.math_only and script=='circuit':print('SKIP circuit');continue
        args=[sys.executable,'-B',str(ROOT/(script+'.py'))]
        if script=='circuit':args.extend(['--exe',p.exe])
        res=json.loads(subprocess.check_output(args,env=dict(os.environ,OPENBLAS_NUM_THREADS='1')))
        compare(json.loads((ROOT/(stem+'.json')).read_text()),res)
        print('PASS',stem,flush=True)
