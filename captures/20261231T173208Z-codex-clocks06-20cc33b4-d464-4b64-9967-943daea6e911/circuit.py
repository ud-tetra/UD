"""UD v0.6. Generate and simulate SI netlists, score all nominal and adverse traces."""
import math, numpy as np, json, hashlib, tempfile, subprocess, shutil, sys, argparse
from pathlib import Path
from itertools import product
from collections import Counter
ROOT=Path(__file__).resolve().parent
L=.01; C=1e-6; V=.01; I=V*math.sqrt(C/L); T0=math.sqrt(L*C)
S=2*math.pi/math.sqrt(5); T=S*T0
z=np.linspace(0,2*np.pi,257)
settings={'balanced':(1,1),'sum':(1,.5),'difference':(.5,1),'both':(.5,.5)}
def expected(board,i,name):
    """Unit positive launch in normalized coordinates, nominal branch currents pointing out."""
    a,b=settings[name];P,Q=1-i,i
    if board=='tanks':
        return np.array([P*np.cos(a*z),Q*np.cos(b*z),3*P*math.sqrt(5)*a*np.sin(a*z),2*Q*math.sqrt(5)*b*np.sin(b*z)])
    d=(P-Q)*np.cos(a*z);h=(3*P+2*Q)*np.cos(b*z)
    return np.array([(2*d+h)/5,(h-3*d)/5,6*a*(P-Q)*np.sin(a*z)/math.sqrt(5),b*(3*P+2*Q)*np.sin(b*z)/math.sqrt(5)])

def netlist(board,i,k,name,steps,loss=0.,cap=0.):
    a,b=settings[name];tanks=board=='tanks'
    lines=['UD v0.6 passive response test, zero inductor currents',
           f'CA a 0 {3*C*(1+cap):.16g} ic={(1-i)*k*V}',
           f'CB b 0 {2*C*(1-cap):.16g} ic={i*k*V}']
    if tanks:
        coils=[('d','a','0',L/(15*a*a)),('m','b','0',L/(10*b*b))]
    else:
        # i(EA)=i(EB)=-i(Lm). The two primary currents draw 3m and 2m.
        lines+=['EA sec mid a 0 3','EB mid 0 b 0 2','FA a 0 EA -3','FB b 0 EB -2']
        coils=[('d','a','b',L/(6*a*a)),('m','sec','0',L/(b*b))]
    for tag,x,y,ind in coils:
        r='sr'+tag if loss else y
        lines.append(f'L{tag} {x} {r} {ind:.16g} ic=0')
        if loss:lines.append(f'R{tag} {r} {y} {loss*ind/T0:.16g}')
    lines+=['.options method=trap reltol=1e-7 vntol=1e-11 abstol=1e-13 chgtol=1e-18',
            '.control','set wr_singlescale','set numdgt=16',
            f'tran {T/steps:.16g} {T*1.001:.16g} 0 {T/steps:.16g} uic',
            'wrdata trace.dat v(a) v(b) i(ld) i(lm)','quit','.endc','.end']
    return '\n'.join(lines)+'\n'

def run(exe,code,i,k):
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp);(d/'test.cir').write_text(code)
        res=subprocess.run([exe,'-n','-b','test.cir'],cwd=d,text=True,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=25)
        if res.returncode or not (d/'trace.dat').exists():raise RuntimeError(res.stdout[-1500:])
        arr=np.loadtxt(d/'trace.dat').T
    assert arr.shape[0]==5 and np.isfinite(arr).all() and arr[0,-1]>=T and np.all(np.diff(arr[0])>0)
    # UIC starts just after zero. Supply the imposed initial row only at t = 0.
    t=np.r_[0.,arr[0]]
    data=np.column_stack(([1.-i,i,0.,0.],arr[1:]/(k*np.array([[V,V,I,I]]).T)))
    return np.array([np.interp(np.linspace(0,T,257),t,row) for row in data])

def score(data,board,i):
    """Score without knowing the setting. Input is a calibrated 4 × 257 array in units kV*, kI*."""
    if board not in ('pair','tanks') or i not in (0,1) or data.shape!=(4,257) or not np.isfinite(data).all():
        raise ValueError("invalid record")
    p,q,j,m=data;rec=data[1-i];donor=(3,2)[i];receive=5-donor
    e=receive*rec**2/donor
    if board=='pair':
        w=[float(np.trapezoid(rec*x,dx=S/256)*2/donor) for x in [(-j if i else j),-receive*m]]
    else:w=[]
    options=[];err={}
    for name,(a,b) in settings.items():
        miss=np.max(abs(data-expected(board,i,name)),axis=1)
        err[name]=list(map(float,miss))
        if np.max(miss[:2])>1/32 or np.max(miss[2:])>1/16:continue
        energy=3*p*p+2*q*q
        if board=='pair':
            energy+=j*j/(6*a*a)+m*m/(b*b)
            tgt={'sum':[32/25,-8/25],'difference':[-8/25,32/25]}.get(name,[0.,0.])
            if max(abs(t-x) for t,x in zip(tgt,w))>1/8 or abs(sum(w)-e[-1]+e[0])>1/16:continue
            if (a!=b and e[-1]<7/8) or (a==b and e[-1]>1/64):continue
        else:
            energy+=j*j/(15*a*a)+m*m/(10*b*b)
            if np.max(abs(rec))>1/32 or e[-1]>1/64:continue
        if np.max(abs(energy/donor-1))>1/16:continue
        options.append(name)
    return dict(compatible=options,receiver=float(rec[-1]),fraction=float(e[-1]),work=w,errors=err)

def successful(sc,board,key):
    return key in sc['compatible'] and (board=='tanks' or len(sc['compatible'])==1)

def adversarial():
    base=expected('pair',0,'sum')
    assert successful(score(base,'pair',0),'pair','sum')
    def fails(x,tag='sum'):
        try:return not successful(score(x,'pair',0),'pair',tag)
        except ValueError:return True
    a=base.copy();a[3]*=-1
    b=base.copy();b[1,121]+=.13
    c=base.copy();c[2,100]=float('nan')
    bad=dict(sign=fails(-base),wrong_setting=fails(base,'difference'),independent=fails(expected('tanks',0,'sum')),
             branch_sensor=fails(a),midpoint=fails(b),missing=fails(base[:,:-1]),nonfinite=fails(c))
    assert all(bad.values())
    return bad

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--exe',default='ngspice')
    ap.add_argument('--export',type=Path,help='Fresh directory for SI decks and synthetic normalized traces')
    args=ap.parse_args()
    exe=shutil.which(args.exe)
    if not exe:raise SystemExit('Pass --exe with the path to ngspice')
    exe=str(Path(exe).resolve())
    version=subprocess.check_output([exe,'--version'],text=True,stderr=subprocess.STDOUT)
    ver=next(t.strip('* ') for t in version.splitlines() if 'ngspice-' in t)
    if args.export:args.export.mkdir(exist_ok=False,parents=True)
    def simulate(board,i,k,name,steps=2048,loss=0.,cap=0.):
        code=netlist(board,i,k,name,steps,loss,cap);data=run(exe,code,i,k)
        if args.export and steps==2048:
            stem=f"{board}_{'AB'[i]}_{k}_{name}_{loss:g}_{cap:g}"
            (args.export/(stem+'.cir')).write_text(code)
            np.savetxt(args.export/(stem+'.csv'),np.column_stack([np.linspace(0,T,257),data.T]),delimiter=',',header='time_s,p,q,j,m',comments='')
        return data,score(data,board,i)
    errors=[];records=[];qa=[]
    for steps in (512,2048):
        high=0.
        for board,i,k,name in product(('pair','tanks'),(0,1),(-1,1),settings):
            data,sc=simulate(board,i,k,name,steps)
            high=max(high,max(sc['errors'][name]))
            assert successful(sc,board,name) and len(sc['compatible'])==(2 if board=='tanks' else 1)
            if steps==2048:
                records.append(dict(board=board,donor='AB'[i],sign=k,setting=name,**{t:v for t,v in sc.items() if t!='errors'},max_err=max(sc['errors'][name])))
        errors.append(high)
    assert errors[-1]<1e-4
    for loss,cap in ((.005,0),(.02,0),(.1,0),(0,.01),(0,.05)):
        for i,name in product((0,1),settings):
            data,sc=simulate('pair',i,1,name,2048,loss,cap)
            # Terminal-only compares the signed receiver level at the fixed time.
            end=bool(abs(sc['receiver']-expected('pair',i,name)[1-i,-1])<=1/32)
            qa.append(dict(gamma=loss,delta=cap,donor='AB'[i],setting=name,terminal=end,
                    whole=successful(sc,'pair',name),max_error=max(sc['errors'][name]),fraction=sc['fraction']))
    result=dict(protocol_sha256=hashlib.sha256((ROOT/'BENCH.md').read_bytes()).hexdigest(),simulator=ver,
        max_error=errors,nominal=len(records),adverse_rejected=adversarial(),sensitivity_n=len(qa),
        terminal=sum(q['terminal'] for q in qa),whole=sum(q['whole'] for q in qa),
        misleading=sum(q['terminal'] and not q['whole'] for q in qa),runs=records,sensitivity=qa)
    print(json.dumps(result,indent=2,allow_nan=False))

if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable checks")
    main()
