"""Synthetic circuit checkout, with explicit SI capacitor voltages and inductor currents."""
from pathlib import Path
from copy import deepcopy
import random,sys,json,tempfile,csv
import numpy as np
from scipy.linalg import expm
from scipy.integrate import solve_ivp
import score
HERE=Path(__file__).resolve().parent
V=.01;L=.01;C=1e-6;T=(L*C)**.5;I=V*(C/L)**.5
def circuit(arm):
    # Units C,L,V,I. Index 0 is reference. Each coil row gives source, sink, inductance, current.
    if arm=='chain':
        return [1]*4,[3,3,1,-1],[(1,2,1,0),(2,3,1,0),(3,4,1,0),(1,0,1/3,0),(2,0,1/2,0),(3,0,1/2,0),(4,0,1/3,0)]
    coils={'coupled':[(0,1,1/15,6),(0,2,1/10,-6)],
           'disconnected':[(2,1,1/6,6)],'hold':[(0,1,1/6,6)]}
    return [3,2],[1,0],coils[arm]
def deck(arm):
    caps,v,coils=circuit(arm)
    a=['UD v0.5 ideal '+arm+' | k=+1 | generated example, no measured data']
    for i,(c,x) in enumerate(zip(caps,v),1):a.append('C%d %d 0 %.16e IC=%.16e'%(i,i,c*C,x*V))
    for j,(u,w,h,b) in enumerate(coils,1):a.append('L%d %d %d %.16e IC=%.16e'%(j,u,w,h*L,b*I))
    intervals,span=(768,24) if arm=='chain' else (112,7/4)
    a.extend(['.tran %.16e %.16e 0 %.16e uic'%(span*T/intervals,span*T,span*T/(4*intervals)),'.print tran V(1) V(2)','.end'])
    return '\n'.join(a)+'\n'
def model(text,k=1,loss=0,dev=0):
    # Assemble Kirchhoff's equations directly from the C and L lines of the netlist.
    caps=[];volts=[];coils=[];amps=[]
    for row in text.splitlines()[1:]:
        if row.startswith('.'):continue
        part,u,w,value,initial=row.split()
        if part.startswith('C'):
            assert int(u)==len(caps)+1 and w=='0'
            caps.append(float(value)*(1+(-1)**len(caps)*dev));volts.append(k*float(initial[3:]))
        else:
            assert part.startswith('L')
            coils.append((int(u),int(w),float(value)*(1-(-1)**len(coils)*dev)))
            amps.append(k*float(initial[3:]))
    n=len(caps)
    A=np.zeros((n+len(coils),)*2)
    for j,(u,w,h) in enumerate(coils,n):
        for idx,sign in [(u,1),(w,-1)]:
            if idx:
                A[idx-1,j]=-sign/caps[idx-1];A[j,idx-1]=sign/h
        A[j,j]=-loss/T
    G=np.diag(caps+[r[-1] for r in coils])
    if loss==0:assert np.max(abs(G@A+A.T@G))<1e-12
    return A,np.array(volts+amps)
def simulate(arm,k=1,loss=0,dev=0,noise=0,dual=False):
    A,init=model((HERE/(arm+'.cir')).read_text(),k,loss,dev)
    time=np.linspace(0,(24 if arm=='chain' else 7/4)*T,769 if arm=='chain' else 113)
    step=expm(time[1]*A)
    X=[init]
    for _ in time[1:]:X.append(step@X[-1])
    X=np.array(X)
    defect=None
    if dual:
        sol=solve_ivp(lambda t,x:A@x,(0,time[-1]),init,t_eval=time,method='DOP853',rtol=2e-12,atol=1e-16)
        assert sol.success
        scale=np.array([V]*(4 if arm=='chain' else 2)+[I]*(A.shape[0]-(4 if arm=='chain' else 2)))
        defect=float(np.max(abs(X-sol.y.T)/abs(k)/scale))
        assert defect<1e-9
    y=X[:,:2].copy()
    if noise:y+=V*abs(k)*noise*np.column_stack([(-1.)**np.arange(len(y)),(-1.)**(np.arange(len(y))//3)])
    return [tuple(float(z) for z in row) for row in np.column_stack([time,y])],defect
def write_json(p,val):p.write_text(json.dumps(val,indent=2,sort_keys=True)+'\n')
def fixture(root):
    root.mkdir(exist_ok=False)
    design=list(score.design().elements())
    random.Random(504).shuffle(design) # repeatable synthetic scramble only
    key={};trials=[];worst=0
    for j,(label,k) in enumerate(design):
        i='S%02d'%j
        key[i]=label
        rows,d=simulate(label,k,dual=True);worst=max(worst,d)
        f=root/(i+'.csv')
        with f.open('w',newline='') as out:
            w=csv.writer(out,lineterminator='\n');w.writerow(['time_s','v1_V','v2_V']);w.writerows(rows)
        trials.append(dict(id=i,name=f.name,sha256=score.sha(f.read_bytes()),test='chain' if label=='chain' else 'transfer',
                           bound=1/16 if label=='chain' else 1/32,k=k,clipped=False,launch_verified=True))
    kfile=root/'synthetic-key.json';write_json(kfile,key)
    meta=dict(source='synthetic',qualified=True,V_unit_V=V,T0_s=T,protocol_sha256=score.sha((HERE/'BENCH.md').read_bytes()),
              key_sha256=score.sha(kfile.read_bytes()),trials=trials)
    write_json(root/'block.json',meta)
    return worst
def sweep():
    rows=[]
    for arm in (*score.LABELS,'chain'):
        for mode,values in [('loss',[0,1/200,1/50,1/10,1/5]),('dev',[-.01,-.001,.001,.01]),('noise',[1/64])]:
            for p in values:
                raw,_=simulate(arm,**{mode:p})
                chain=arm=='chain'
                a=score.measure(raw,'chain' if chain else 'transfer',1,V,T,1/16 if chain else 1/32)
                err=max(max(abs(x/V-u),abs((y if chain else -y)/V-v)) for (t,x,y) in raw for u,v in [score.truth(t/T,arm)])
                assert a['label'] in [arm,'reject']
                rows.append(dict(arm=arm,perturbation=mode,value=p,outcome=a['label'],max_voltage_error=round(err,8),
                     raw_feature=a.get('counts',a.get('feature','outside'))))
    return rows
def checks(root):
    b=score.score(root);kb=(root/'synthetic-key.json').read_bytes()
    assert score.reveal(b,kb)['status']=='SYNTHETIC_PASS'
    src=(root/'block.json').read_bytes();meta=json.loads(src)
    def rejected(f):
        try:f()
        except (ValueError,KeyError,TypeError,OSError):return True
        return False
    assert rejected(lambda:score.reveal(b,kb+b' '))
    tests=['wrong_key_hash']
    for test in ('missing_calibration','excess_error','clipped','bad_digest','missing_record','repeated_record','unverified_launch'):
        m=deepcopy(meta);one=m['trials'][0]
        if test=='missing_calibration':m['source']='hardware'
        if test=='excess_error':one['bound']=.5
        if test=='clipped':one['clipped']=True
        if test=='bad_digest':one['sha256']='0'*64
        if test=='missing_record':m['trials'].pop()
        if test=='repeated_record':m['trials'][1]=one.copy()
        if test=='unverified_launch':one['launch_verified']=False
        write_json(root/'block.json',m)
        assert rejected(lambda:score.score(root)),test
        tests.append(test)
    (root/'block.json').write_bytes(src)
    wrong=json.loads(kb)
    i,j=[next(r['id'] for r in meta['trials'] if r['k']==1 and wrong[r['id']]==a) for a in score.LABELS[:2]]
    wrong[i],wrong[j]=wrong[j],wrong[i];data=json.dumps(wrong).encode()
    t=deepcopy(b);t['key_sha256']=score.sha(data)
    assert sorted(score.reveal(t,data)['mismatches'])==sorted([i,j])
    tests.append('swapped_labels')
    sim,_=simulate('coupled')
    v,a,g=sim[4];sim[4]=(v,a+.1*V,g+.1*V)
    r=score.measure(sim,'transfer',1,V,T,1/32)
    assert r['feature']=='coupled' and r['label']=='reject'
    tests.append('correct_return_wrong_waveform')
    return tests
def main():
    assert __debug__
    assert score.sha((HERE/'BENCH.md').read_bytes())=='ccf7983c231528b463eb6aa6a99b1aae953b79626ae391bd0ba4bf1c2d205e84'
    for arm in (*score.LABELS,'chain'):
        p=HERE/(arm+'.cir')
        if '--check' in sys.argv or '--example' in sys.argv:assert deck(arm)==p.read_text()
        else:p.write_text(deck(arm))
    if '--example' in sys.argv:
        root=Path(sys.argv[sys.argv.index('--example')+1]);fixture(root);print('SYNTHETIC ONLY',root);return
    with tempfile.TemporaryDirectory() as tmp:
        root=Path(tmp)/'synthetic'
        err=fixture(root)
        tests=checks(root)
    a=sweep()
    ans=dict(scope='Synthetic SI circuits only. No hardware validation.',physical_promotion=0,
        nominal=20,dual_solver_error_less_than=1e-9,negative_controls=tests,
        accepted=sum(x['outcome']==x['arm'] for x in a),rejected=sum(x['outcome']=='reject' for x in a),sweep=a)
    p=HERE/'bench.json'
    if '--check' in sys.argv:assert json.loads(p.read_text())==ans
    else:write_json(p,ans)
    print('PASS',len(tests),'controls. Solver discrepancy',err,'sweep',ans['accepted'],ans['rejected'])
if __name__=='__main__':main()
