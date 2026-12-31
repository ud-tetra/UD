"""UD v0.7 fixed address extension. Reconstruct B3 and run symbolic and flow checks."""
from itertools import combinations,product
import json,math
import numpy as np
import sympy as sp
from scipy.linalg import expm

def deletion(rows,cols):
    return sp.Matrix([[(-1)**next(i for i,x in enumerate(T) if x not in f) if set(f)<set(T) else 0 for T in cols] for f in rows])
base=list(combinations(range(5),4))
tri=list(combinations(range(5),3))
U0=sp.Matrix([0,0,-1,1,-1]);V0=sp.Matrix([1,-1,0,0,0])
Y0=deletion(tri,base)*U0
outside=[f for f,y in zip(tri,Y0) if y]
assert len(outside)==6

def fixture(ext):
    tops=base+ext
    faces=sorted({f for T in tops for f in combinations(T,3)})
    edges=sorted({f for F in faces for f in combinations(F,2)})
    D=deletion(faces,tops)
    assert (deletion(edges,faces)*D).is_zero_matrix
    U=U0.col_join(sp.zeros(len(ext),1)); V=V0.col_join(sp.zeros(len(ext),1))
    w=U-V;Y=D*U
    assert D*V==Y
    H=D.T*D+w*w.T
    X=(2*U+3*V)/5
    z=H*X-5*X
    r=sum(t[:3] in outside for t in ext)
    assert X.dot(X)==sp.Rational(6,5) and H*w==5*w
    assert all(a==0 for a in z[:5,:]) and z.dot(z)==r
    assert V.dot(H*U)==0 and V.dot(H*H*U)==r
    if not r:assert H*U==5*U
    return D,H,U,V,w,z,r

def partitions(labels=(0,)):
    if len(labels)==6:yield labels
    else:
        for j in range(max(labels)+2):yield from partitions(labels+(j,))

def main():
    # Each subset with distinct extra vertices. Then all ways to identify the six apices.
    by_r=[0]*7
    for choices in product((0,1),repeat=6):
        ext=[f+(5+k,) for k,f in enumerate(outside) if choices[k]]
        r=fixture(ext)[-1]
        assert r==sum(choices)
        by_r[r]+=1
    numbers=0
    for labels in partitions():
        ext=[f+(5+k,) for k,f in zip(labels,outside)]
        assert fixture(ext)[-1]==6
        numbers+=1
    assert numbers==203
    internal=[f for f in tri if f not in outside]
    assert fixture([f+(5+i,) for i,f in enumerate(internal)])[-1]==0
    # All three-sector checks against direct first-order skew dynamics.
    systems={};mx=0;cx=0
    for mode in ('isolated','one','six','cone'):
        ext=dict(isolated=[],one=[outside[0]+(5,)],six=[f+(5+i,) for i,f in enumerate(outside)],cone=[f+(5,) for f in outside])[mode]
        D,H,U,V,w,E,r=fixture(ext)
        f,n=D.shape
        G=sp.zeros(f+n+1);G[f:f+n,:f]=D.T;G[-1,f:f+n]=w.T;G=G-G.T
        assert (G*G)[f:f+n,f:f+n]==-H
        if mode in ('six','cone'):
            d=4 if mode=='six' else 1
            assert H*E==2*U+3*V+d*E
            if d==1:assert D*E==D*U
        a,b=sp.symbols('a b')
        mu=sp.symbols('lambda')
        x0=sp.zeros(G.rows,1);x0[f:f+n,:]=U
        vals=[]
        for s in (0.,.2,.4,1.,math.pi/math.sqrt(6),12*math.pi/math.sqrt(6)):
            x=expm(np.asarray(G,dtype=float)*s)@np.asarray(x0,dtype=float).ravel()
            c=math.cos(math.sqrt(5)*s)
            T=x[f:f+n];obs=(float(T[0])-float(T[1]))/2
            if mode=='cone':pred=(1+5*math.cos(math.sqrt(6)*s)-6*c)/10
            if mode=='isolated':pred=0.
            if mode=='one':pred=(2*math.cos(math.sqrt(6)*s)+math.cos(math.sqrt(3)*s)-3*c)/12
            if mode=='six':
                q=math.sqrt(21)
                F=sum((1+k/q)*math.cos(math.sqrt((9+k*q)/2)*s)/2 for k in (-1,1))
                pred=3*(F-c)/5
            mx=max(mx,abs(obs-pred));cx=max(cx,abs(float(x@x)-3))
            vals.append([s,obs,2*obs**2/3])
        systems[mode]=dict(dim=G.rows,attachments=r,charpoly=str(sp.factor(H.charpoly(mu).as_expr())),observed=vals)
    assert mx<1e-11 and cx<1e-11
    pell=[]
    n,k=0,1
    for j in range(5):
        n,k=11*n+12*k,10*n+11*k
        assert 6*k*k-5*n*n==6 and n%2==0 and k%2==1
        # Avoid subtractive cancellation in k - sqrt(k^2 - 1).
        delta=sp.pi/(k+sp.sqrt(k*k-1))
        frac=sp.Rational(6,25)*(1+sp.cos(delta))**2
        deficit_bound=sp.Rational(12,25)*sp.Rational(22,7)**2/k**2
        pell.append([n,k,str(sp.N(frac,16)),str(deficit_bound)])
    return dict(triangles=outside,counts=by_r,partitions=numbers,internal_controls=internal,examples=systems,
                recurrence=pell,max_discrepancy=mx,max_norm_drift=cx)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable checks')
    print(json.dumps(main(),indent=2))
