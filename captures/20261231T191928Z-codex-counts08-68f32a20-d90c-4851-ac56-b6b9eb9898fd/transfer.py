"""Exact incidence replay. No eigensolver and no time discretization."""
from itertools import combinations as choose
from collections import Counter
from math import factorial
import sympy as s

def pair_check():
    a,b,p,q,j,m=s.symbols('a b p q j m', positive=True)
    L=s.Matrix([[0,0,-s.Rational(1,3),-1],[0,0,s.Rational(1,2),-1],
                [6*a*a,-6*a*a,0,0],[3*b*b,2*b*b,0,0]])
    M=s.diag(3,2,1/(6*a*a),1/(b*b))
    assert (L.T*M+M*L).applyfunc(s.factor)==s.zeros(4)
    C=s.Matrix([[1,-1],[3,2]])
    assert C.det()==2+3
    assert (C*(L*L)[:2,:2]+5*s.diag(a*a,b*b)*C).expand()==s.zeros(2)
    d,h=s.symbols('d h')
    ports=C.inv()*s.diag(d,h)*C
    assert s.expand(5*ports[1,0]-3*(h-d))==s.expand(5*ports[0,1]-2*(h-d))==0
    assert ports.subs(h,d)==s.eye(2)*d
    # The balanced terminal change of currents.
    I=s.Matrix([[1,3],[-1,2]])
    assert I*L[2:,:2].subs({a:1,b:1})==s.diag(3*5,2*5)
    assert I.T*s.diag(s.Rational(1,15),s.Rational(1,10))*I==s.diag(s.Rational(1,6),1)
    # Protocol alpha=1, beta=1/2. Use the integer extrema of the two phases.
    peak=5*ports.subs({d:1,h:-1})
    assert peak==s.Matrix([[-1,-4],[-6,1]])
    assert peak.T*s.diag(3,2)*peak==25*s.diag(3,2)
    # Direct integration of original A or B launch branch work.
    x=s.symbols('x', real=True)
    work=[]
    for a0,b0 in ((s.Integer(1),s.Rational(1,2)),(s.Rational(1,2),s.Integer(1))):
        for k in (0,1):
            v=ports[:,k].subs({d:s.cos(a0*x),h:s.cos(b0*x)})
            jd=6*a0*(1-2*k)*s.sin(a0*x) # sqrt(5) times j
            mm=b0*(3-k)*s.sin(b0*x)     # sqrt(5) times m
            wd=2*s.integrate(v[1-k]*(1-2*k)*jd,(x,0,2*s.pi))
            wm=2*s.integrate(v[1-k]*(-2 if k==0 else -3)*mm,(x,0,2*s.pi))
            den=(3-k)*5*5
            assert int(wd*5)==wd*5 and int(wm*5)==wm*5
            assert (wd+wm)*5==(72 if k==0 else 48)
            work.append([int(wd*5),int(wm*5),den])
    return dict(scaled_terminal_matrix=peak.tolist(),signed_work_difference_sum_and_whole=work,
        launch_A=[2*(3*(1-(-1)))**2,3*(3+2)**2],launch_B=[3*(2*(1-(-1)))**2,2*(3+2)**2])

core=list(choose(range(5),4))
def column(t):
    return [(t[:k]+t[k+1:],(-1)**k) for k in range(len(t))]
def dot(x,y):return sum(a*b for a,b in zip(x,y,strict=True))
def add(x,y,k=1):return tuple(a+k*b for a,b in zip(x,y,strict=True))
def scale(k,x):return tuple(k*a for a in x)
def mask(t,apex):return [f+(apex,) for j,f in enumerate(bases) if t>>j&1]
def cone(n):return [f+(k,) for k in range(5,5+n) for f in bases]
def apply(columns,x):
    f={}
    for a,col in zip(x,columns,strict=True):
        if a:
            for i,c in col:f[i]=f.get(i,0)+c*a
    return {i:v for i,v in f.items() if v}
U0=(0,0,-1,1,-1);V0=(1,-1,0,0,0)
Y=apply([column(t) for t in core],U0)
bases=sorted(Y)
assert len(Y)==6 and set(map(abs,Y.values()))=={1}
assert core==sorted(f for f,_ in column(tuple(range(5))))
assert add(U0,V0,-1)==tuple(-dict(column(tuple(range(5))))[f] for f in core)
assert not apply([column(t) for t in Y],tuple(Y.values()))

def exterior(ext,detail=False):
    cells=core+list(ext)
    assert len(cells)==len(set(cells)) and all(len(set(t))==4 and t==tuple(sorted(t)) for t in cells)
    cols=[column(t) for t in cells]
    D=lambda x:apply(cols,x)
    DT=lambda f:tuple(sum(a*f.get(i,0) for i,a in col) for col in cols)
    U,V=U0+(0,)*len(ext),V0+(0,)*len(ext)
    w=add(U,V,-1)
    H=lambda t:add(DT(D(t)),w,dot(w,t))
    assert D(U)==D(V)==Y and not D(w) and H(w)==scale(5,w)
    E=add(H(U),U,-5)
    assert E==add(H(V),V,-5) and E[:5]==(0,)*5
    r=dot(E,E);DE=D(E);a=sum(v*v for v in DE.values())
    assert dot(U,V)==dot(V,H(U))==0
    # g(s)=V^T t(s). Differentiate first-order equations directly.
    z,t,c={},U,0;series=[]
    for step in range(7):
        series.append(dot(V,t))
        z,t,c={i:-v for i,v in D(t).items()},add(DT(z),w,-c),dot(w,t)
    assert series==[0,0,0,0,r,0,-(2*5*r+a)]
    # Compare to face counts and a purely combinatorial edge cut at each apex.
    n=Counter();adj=Counter()
    for C in ext:
        for f in choose(C,3):
            if f in Y:
                n[f]+=1; apex=next(i for i in C if i not in f)
                for e in choose(f,2):adj[apex,e]+=1
    cuts=sum(i==1 for i in adj.values())
    assert r==sum(n.values()) and a==sum(i*i for i in n.values())+cuts
    residual=6*a-r*r
    assert residual==sum((n[f]-n[g])**2 for f,g in choose(bases,2))+6*cuts
    per=Counter(k for k,e in adj for _ in range(adj[k,e]))
    full=all(v==3*6 for v in per.values())
    assert (residual==0)==full
    if full:
        m=len(per)
        assert r==6*m and DE=={f:m*y for f,y in Y.items() if m}
        X5=add(scale(2,U),scale(3,V))
        assert H(H(X5))==scale(5+m,H(X5))
        if m==15:
            # At pi/sqrt(5), frequencies 0 and sqrt(20) return X,
            # frequency sqrt(5) reverses w. Check both port signs.
            assert add(X5,w,-3)==add(scale(-1,U),V,6)
            assert add(X5,w,2)==add(scale(4,U),V,1)
    if detail:
        return dict(exterior=len(ext),contacts=r,base_counts=[n[f] for f in bases],
            side_cut=cuts,DE_squared=a,g_derivatives=series,closure_defect=residual,
            complete=full,coefficient_b4=[r,2*factorial(4)],coefficient_b6=[series[-1],2*factorial(6)])
    return r,full,series[6]

def check():
    import math
    groups=Counter();passing=[]
    for mask_id in range(1<<(2*len(Y))):
        r,ok,k6=exterior(mask(mask_id&63,5)+mask(mask_id>>6,6))
        groups[r,ok]+=1
        if ok:passing.append(mask_id)
    assert passing==[0,63,4032,4095]
    for r in range(13):assert groups[r,True]+groups[r,False]==math.comb(12,r)
    tests={'none':[],'single':mask(1,5),'one_cone':cone(1),
           'six_tips':[f+(5+i,) for i,f in enumerate(bases)],'below':cone(15)[:-1],
           'threshold':cone(15),'redistributed':cone(15)[:-1]+[bases[-1]+(20,)],
           'threshold_with_noncontact':cone(15)+[(0,1,5,20)],'odd':cone(40),'even':cone(75)}
    out={k:exterior(v,True) for k,v in tests.items()}
    assert out['one_cone']['g_derivatives'][6]==-66
    assert out['six_tips']['g_derivatives'][6]==-84
    assert out['redistributed']['closure_defect']==36
    assert out['threshold']['g_derivatives'][6]==-2250
    # For a general positive m the full-cone condition is 5+m=5*(2h)^2.
    for h in (1,2):assert 5+(15 if h==1 else 75)==5*(2*h)**2
    return dict(circuit=pair_check(),mask_cases=sum(groups.values()),zero_defect_mask_ids=passing,
                Y=[[''.join(map(str,f)),Y[f]] for f in bases],controls=out)

if __name__=='__main__':print(check())
