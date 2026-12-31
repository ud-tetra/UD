"""Single-record selection and resonance examples, UD v0.7."""
import sympy as s
import numpy as np
from itertools import combinations
from scipy.linalg import expm,hankel
import json
def oriented_carrier(cells):
    U=[tuple(sorted(c)) for c in cells]
    faces=sorted({f for c in U for f in combinations(c,3)})
    D=s.zeros(len(faces),len(U))
    for j,T in enumerate(cells):
        p=(-1)**sum(x>y for x,y in combinations(T,2))
        for i in range(4):
            D[faces.index(U[j][:i]+U[j][i+1:]),j]=p*(-1)**i
    return D

def exact():
    # Degree-3 triangular prism from consecutive edges of an oriented path joined to a cycle.
    cells=[e+f for e in [(0,1),(1,2),(2,0)] for f in [(3,4),(4,5)]]
    D=oriented_carrier(cells);H=D.T*D
    e=s.ones(6,1);z=s.Matrix([1,1,-1,-1,0,0])
    assert H*e==e and H*z==4*z and set(H).issubset({4,0,-1})
    assert all(abs(v)<1 for v in z/2)
    # t'=D^T c2. Initial t=0. Gives sin(s)*e + sin(2s)*z/4.
    init=D*(e+z/8)
    assert D.T*init==e+z/2
    # Pair: two positive rows with the same long-run frequency and different zeros.
    D2=oriented_carrier([(0,1,2,3),(1,2,3,4)])
    pair=D2.T*D2
    assert pair*s.ones(2,1)==3*s.ones(2,1)
    assert pair*s.Matrix([1,-1])==5*s.Matrix([1,-1])
    assert s.Rational(1,3)**2*5<3
    # Krylov ranks for the four-cell witness, no hidden missing frequencies.
    P=oriented_carrier([tuple(range(i,i+4)) for i in range(4)])
    M=P.T*P;x=s.Matrix([3,3,1,-1])
    def krylov(v):
        return int(s.Matrix.hstack(*(M**j*v for j in range(4))).det())
    dets=[krylov(x)]+[krylov(s.eye(4)[:,i]) for i in range(4)]
    assert all(dets)
    return dict(prism_charpoly=str(s.factor(H.charpoly().as_expr())),row_and_launch_determinants=dets,
                pair_perturbation='1/3',prism_perturbation='1/4')

def estimate(samples,step):
    r=len(samples)//2
    H=hankel(samples[:r],samples[r-1:2*r-1])
    p=np.linalg.solve(H,-samples[r:])
    roots=np.roots(np.r_[1.,p[::-1]])
    phase=np.angle(roots)
    amp=np.linalg.solve(roots[None,:]**np.arange(r)[:,None],samples[:r])
    positive=np.flatnonzero((phase>1e-9)&(phase<np.pi-1e-9))
    err=float(max(abs(abs(roots)-1)))
    ok=len(positive)==r//2 and err<1e-5
    out=dict(cond=float(np.linalg.cond(H)),root_unit_error=err,diagnostic_pass=bool(ok))
    if ok:
        j=positive[np.argmin(phase[positive])]
        out.update(slowest=float(phase[j]/step),coefficient=[float(amp[j].real*2),float(-amp[j].imag*2)])
    return out

def check():
    M=4*np.eye(4)-np.eye(4,k=1)-np.eye(4,k=-1)
    G=np.block([[np.zeros((4,4)),np.eye(4)],[-M,np.zeros((4,4))]])
    x=np.array([3,3,1,-1,0,0,0,0])
    target=np.sqrt((7-np.sqrt(5))/2)
    out=[]
    for step in (1.,.5,.25):
        samples=np.array([(expm(G*(step*k))@x)[0] for k in range(16)])
        for noise in (0.,1e-8):
            result=estimate(samples+noise*(-1.)**np.arange(16),step)
            if result['diagnostic_pass']:result['error']=abs(result['slowest']-float(target))
            out.append(dict(step=step,alternating_error=noise,**result))
    assert out[0]['error']<1.e-8
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable checks')
    print(json.dumps(dict(exact=exact(),numerical=check()),indent=2))
