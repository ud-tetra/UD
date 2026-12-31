"""Exact one-pair upper trial, signs, cut counts and versioned arithmetic.
All inputs to the decisive comparison are integers. No eigensolver is needed.
"""
from itertools import combinations
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
import sympy as sp

if not __debug__:
    raise SystemExit('Assertions required')
root = Path(__file__).resolve().parent

def graph(n):
    X = sorted({s for j in range(n) for k in range(1,5)
                for s in combinations(range(j,j+4),k)},key=lambda s:(len(s),s))
    index={s:i for i,s in enumerate(X)}
    boundary=np.zeros((len(X),len(X)),dtype=np.int64)
    for b,s in enumerate(X):
        if len(s)>1:
            for k in range(len(s)):
                boundary[index[s[:k]+s[k+1:]],b]=(-1)**k
    assert not (boundary@boundary).any()
    unsigned=abs(boundary)@abs(boundary)
    assert set(np.unique(unsigned))=={0,2}
    h=-boundary-boundary.T
    M=np.diag(abs(h).sum(axis=0))-abs(h)
    return X,h,M,int((unsigned==2).sum())

def parts(n):
    X,h,M,diamonds=graph(n)
    d=int(max(M.diagonal()))
    a=np.abs(h)
    m=int(np.triu(a).sum())
    assert d==6 and m==28+(n-1)*(28-9) and len(X)==15+8*(n-1)
    # For ordered positions i,j count how many possible removed edges touch neither.
    degrees=M.diagonal()
    count=m-degrees[:,None]-degrees[None,:]+a
    np.fill_diagonal(count,m-degrees)
    assert count.min()>=m-2*d and (a@a-np.diag(degrees)).max()<=2
    # Direct second method for extremal counts. Also check each directed hop.
    k=np.zeros((len(X),len(X)),dtype=np.int64)
    for u,v in zip(*np.triu(a).nonzero()):
        b=np.ones(len(X),dtype=np.int64)
        b[[u,v]]=0
        k+=np.outer(b,b)
    assert np.array_equal(k,count)
    assert max(sum(a[i,w] for w in range(len(X)) if w!=j)
               for i,j in zip(*a.nonzero()))<=d-1
    # Compare (d-1)*2*d/(m-2*d)+2/(2*2**2) against 2 by cross-products.
    assert m-2*d>0
    left=(d-1)*2*d*(2*2**2)+2*(m-2*d)
    right=2*(m-2*d)*(2*2**2)
    assert left<right
    return dict(n=n,sites=len(X),covers=m,diamonds=diamonds,
                max_degree=d,min_retained=int(k.min()),left=str(left),right=str(right))

def adjugate(M):
    A=sp.Matrix(M[:-1,:-1])
    d=int(A.det(method='domain-ge'))
    assert d>0
    # Exact canonical inverse only as an algorithm for adjugate construction.
    # Restore its determinant scale before any use. AM = d I identifies adj(A).
    g=sp.zeros(M.shape[0])
    g[:-1,:-1]=d*A.inv(method='DM')
    assert all(x.is_Integer for x in g)
    assert A*g[:-1,:-1]==d*sp.eye(A.rows) and g==g.T
    assert sp.Matrix(M[1:,1:]).det(method='domain-ge')==d
    z=sp.Matrix(list(g.diagonal()))
    R=z*sp.ones(1,g.rows)+sp.ones(g.rows,1)*z.T-2*g
    assert min(R)==0 and max(R)<=d*(len(M)-1)
    return d,R

def trial():
    X,h,M,_=graph(9)
    d,R=adjugate(M)
    # Integer ray construction only. All shifts, scales and iteration counts
    # are solver controls. The proof below recomputes the true quadratic.
    S=2**18
    A=np.array([int(r)*S//(2*d) for r in R],np.int64).reshape(h.shape)
    assert all(0<=S*int(r)-2*d*int(a)<2*d for r,a in zip(R,A.flat))
    bound=(2+2*6)*S*S+int(A.max())*S
    assert S*bound<2**63
    Y=S*np.eye(len(X),dtype=np.int64)
    rescale=[]
    for k in range(2**8):
        assert np.array_equal(Y.T,Y) and abs(Y).max()<=S
        B=h@Y
        Z=S*(2*Y-B-B.T)-A*Y
        peak=int(abs(Z).max())
        assert 0<peak<=bound
        rescale.append(str(peak))
        Y=(S*Z)//peak
    q=Y.tolist()
    assert np.array_equal(Y,Y.T)
    # First compute the raw exact identity, restoring all physical-model scales.
    m=int((Y*Y).sum())
    hop=int((Y*(h@Y+Y@h)).sum())
    assert 0<m<=len(X)**2*S*S and 2*6*len(X)**2*S*S<2**63
    pot=sum(int(r)*int(y)**2 for r,y in zip(R,Y.flat))
    # Independent signed cover sum with Python integers and explicit two slots.
    assert hop==sum(2*int(h[i,j])*sum(q[i][k]*q[j][k]+q[k][i]*q[k][j]
                   for k in range(len(X))) for i,j in zip(*np.triu(h).nonzero()))
    num=2*d*hop+pot
    den=2*d*m
    # Two separate full-graph pair copies, same signed field with zero Wilson cost.
    mu=(-2750,2**8)
    cross_gap=mu[0]*den-2*num*mu[1]
    assert den>0 and mu[1]>0 and cross_gap>0
    return dict(ground=list(X[-1]),det=str(d),norm_squared=str(m),hop=str(hop),
        potential_numerator=str(pot),pair_rayleigh=[str(num),str(den)],
        two_copy_upper=[str(2*num),str(den)],comparison=[str(x) for x in mu],
        strictly_positive_raw_gap=[str(cross_gap),str(mu[1]*den)],
        grid=str(S),floor_peaks=rescale,
        ray_sha256=sha256(json.dumps(q,separators=(',',':')).encode()).hexdigest())

def result():
    return dict(version="0.1",physical_promotion=0,
                cuts=[parts(n) for n in [9,12,15,18]],trial=trial())

if __name__=='__main__':
    assert result()==json.loads((root/'pair_and_cuts.json').read_text())
    print("PASS: edge removal counts, one-pair integer trial and strict cross-product")
