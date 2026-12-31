"""Symbolic reconstruction, reduction and energy-transfer integral. No fit."""
from itertools import combinations
import sympy as s
import json

def check():
    cells=list(combinations(range(5),4));faces=list(combinations(range(5),3))
    D=s.zeros(10,5)
    for c,T in enumerate(cells):
        for i in range(4):D[faces.index(T[:i]+T[i+1:]),c]=(-1)**i
    U=s.Matrix([0,0,-1,1,-1]);V=s.Matrix([1,-1,0,0,0]);w=U-V;Y=D*U
    assert D*V==Y and D*w==s.zeros(10,1) and D.T*D==5*s.eye(5)-w*w.T
    assert Y.dot(Y)==6 and D.T*Y==2*U+3*V
    assert D[:,2:].T*D[:,2:]*U[2:,:]==2*U[2:,:]
    assert D[:,:2].T*D[:,:2]*V[:2,:]==3*V[:2,:]
    # Orthogonal 16-space with scaled, reciprocal incidence at two channels.
    A,B=s.symbols('alpha beta',positive=True)
    T=s.zeros(16);T[10:15,:10]=A*D.T;T[15,10:15]=B*w.T;T=T-T.T
    assert (T*T)[10:15,10:15]==(-5*A*A*s.eye(5)+(A*A-B*B)*w*w.T)
    E=s.zeros(16,4);E[10:15,0]=U;E[10:15,1]=-V;E[:10,2]=-Y/(6*A);E[15,3]=1/B
    G=s.Matrix([[0,0,-s.Rational(1,3),-1],[0,0,s.Rational(1,2),-1],[6*A*A,-6*A*A,0,0],[3*B*B,2*B*B,0,0]])
    H=s.diag(3,2,1/(6*A*A),1/(B*B))
    assert E.T*E==H and T*E==E*G and G.T*H+H*G==s.zeros(4)
    H0=H.subs({A:1,B:1});G0=G.subs({A:1,B:1})
    W=s.Matrix([[1,0,0,0],[0,1,0,0],[0,0,1,3],[0,0,-1,2]])
    J=s.Matrix([[0,0,-s.Rational(1,3),0],[0,0,0,-s.Rational(1,2)],[15,0,0,0],[0,10,0,0]])
    assert W.det()==5 and W*G0==J*W and W.T*s.diag(3,2,s.Rational(1,15),s.Rational(1,10))*W==H0
    assert W[:,:2]==s.eye(4)[:,:2]
    u,v,z=s.symbols('P Q theta',real=True)
    d=(u-v)*s.cos(A*z);h=(3*u+2*v)*s.cos(B*z)
    state=s.Matrix([(2*d+h)/5,(h-3*d)/5,6*A*(u-v)*s.sin(A*z)/s.sqrt(5),B*(3*u+2*v)*s.sin(B*z)/s.sqrt(5)])
    assert (state.diff(z)*s.sqrt(5)-G*state).applyfunc(s.simplify)==s.zeros(4,1)
    assert state.subs(z,0)==s.Matrix([u,v,0,0])
    rows=[]
    for a,b in [(1,1),(1,s.Rational(1,2)),(s.Rational(1,2),1),(s.Rational(1,2),s.Rational(1,2))]:
        for donor in (0,1):
            st=state.subs({u:1-donor,v:donor,A:a,B:b})
            end=st.subs(z,2*s.pi)
            assert end[2]==end[3]==0
            i=1-donor;C=(3,2);e0=s.Rational(C[donor],2)
            frac=C[i]*end[i]**2/(2*e0)
            # Integrate the two independent currents entering the receiving capacitor.
            currents=[(-1 if donor else 1)*st[2],-C[i]*st[3]]
            work=[s.simplify(s.integrate(st[i]*j,(z,0,2*s.pi))/(s.sqrt(5)*e0)) for j in currents]
            assert sum(work)==frac
            if a!=b:
                assert frac==s.Rational(24,25)
                assert work==[frac*a**2/(a*a-b*b),-frac*b**2/(a*a-b*b)]
            else:assert frac==0 and work==[0,0]
            rows.append(dict(alpha=str(a),beta=str(b),donor='AB'[donor],end=list(map(str,end)),
                             energy_fraction=str(frac),work_fractions=list(map(str,work))))
    return dict(full_dimension=T.rows,reduced_dimension=G.rows,readout_det=int(W.det()),conditions=rows)

if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable checks")
    print(json.dumps(check(),indent=2))
