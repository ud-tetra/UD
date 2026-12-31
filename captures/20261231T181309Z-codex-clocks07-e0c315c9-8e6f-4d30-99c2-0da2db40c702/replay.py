"""Integrity and generation checks. Do not modify any recorded inputs."""
from pathlib import Path
import json,hashlib,math,subprocess,sys,os
ROOT=Path(__file__).resolve().parent
def compare(a,b,key):
    assert type(a)==type(b),key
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
    for line in (ROOT/'SHA256SUMS').read_text().splitlines():
        digest,n=line.split('  ',1)
        assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==digest,n
    assert hashlib.sha256((ROOT/'PLAN.md').read_bytes()).hexdigest()==json.loads((ROOT/'sources.json').read_text())['plan_sha256']
    print('PASS inventory and plan',flush=True)
    jobs='timing aliases refine admissible audit prefix single return_path'.split()
    for stem in jobs:
        args=[sys.executable,'-B',str(ROOT/(stem+'.py'))]
        res=json.loads(subprocess.check_output(args,env=dict(os.environ,OPENBLAS_NUM_THREADS='1')))
        compare(json.loads((ROOT/(stem+'.json')).read_text()),res,stem)
        print('PASS',stem,flush=True)
    print('PASS',len(jobs),'result files')
