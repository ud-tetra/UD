"""Exact finite checks for UD Correlation beyond the windows v0.1. Python 3.11+."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
from math import gcd, factorial, comb
import json, hashlib
from sympy import Matrix, eye, zeros, ones, diag
from sympy.polys.matrices import DomainMatrix as DM

here=Path(__file__).resolve().parent
if not __debug__: raise SystemExit('Run without -O')

def rat(a,d):
    a,d=int(a),int(d)
    assert d>0
    q=F(a,d)
    return dict(raw=[str(a),str(d)],gcd=str(gcd(a,d)),exact=str(q),approx=format(float(q),'.10g'))

def sites(start,n):
    return sorted({s for i in range(start,start+n) for j in range(1,5)
                   for s in combinations(range(i,i+4),j)},key=lambda s:(len(s),s))

def graph(X):
    ix={s:i for i,s in enumerate(X)}
    E=[(ix[s[:k]+s[k+1:]],j,(-1)**k) for j,s in enumerate(X)
       if len(s)>1 for k in range(len(s))]
    D=zeros(len(X),len(E)); H=zeros(len(X),len(X)); B=zeros(len(X),len(X))
    for h,(u,v,sign) in enumerate(E):
        D[u,h]=1;D[v,h]=-1
        H[u,v]=H[v,u]=-sign
        H[u,u]+=sign;H[v,v]+=sign
        B[u,v]=sign
    assert (B*B).is_zero_matrix
    assert set((B.applyfunc(abs)**2).todok().values())=={2}
    return D*D.T,H,D,E

def inv(A):
    K,d=DM.from_Matrix(A).to_sparse().inv_den()
    K,d=K.to_Matrix(),int(d)
    if d<0:K,d=-K,-d
    assert d>0 and A*K==d*eye(A.rows)
    return K,d

def rank(A):return int(DM.from_Matrix(A).rank())

def windows():
    X=sites(0,3); L,H,D,E=graph(X)
    assert len(X)==31 and len(E)==66 and max(L.diagonal())==6
    out=[]
    for face in ((3,4,5),(0,1,2)):
        I=[i for i,s in enumerate(X) if not set(s)<=set(face)]
        M=L[I,:]
        det=int(Matrix.vstack(M,ones(1,31),(M*H)[:6,:]).det(method='domain-ge'))
        assert det!=0 and len(I)==24
        out.append(det)
    return H,D,out

def face_reduction(L,N,d,S,left,right):
    I=sorted(set(range(L.rows))-set(S))
    U,k=inv(L[I,I])
    A=k*L[S,S]-L[S,I]*U*L[I,S]
    assert A==A.T and A*ones(7,1)==zeros(7,1) and rank(A)==6
    assert all(A[i,j]<0 for i,j in combinations(range(7),2))
    assert sum(bool(L[i,j]<0) for i,j in combinations(S,2))==9
    # Every dipole basis entry. Use the common ground; differences kill its value.
    J=eye(31)[:,:30]-eye(31)[:,30]*ones(1,30)
    X=N[S,left]*J; Y=N[S,right]*J
    assert X.T*A*Y==k*d*(J.T*N[left,right]*J)
    assert rank(X[:-1,:]-ones(6,1)*X[6,:])==rank(Y[:-1,:]-ones(6,1)*Y[6,:])==6
    T=A[:-1,:-1]
    U1,W=T.LDLdecomposition(hermitian=False)
    assert U1*W*U1.T==T and all(t>0 for t in W.diagonal())
    return dict(entries=30**2,rank=6,dense_pairs=comb(7,2),direct_pairs=9,
                grounded_minor=rat(T.det(method='domain-ge'),k**6))

def chain(n):
    X=sites(0,n); N=len(X);b=31
    L,_,_,E=graph(X)
    assert N==8*n+7 and max(L.diagonal())==6
    l,r=([X.index(s) for s in sites(start,3)] for start in (0,n-3))
    assert not set(l)&set(r) and L[l,r].is_zero_matrix
    S=[i for i,x in enumerate(X) if set(x)<={3,4,5}]
    # Different pin than #628. G below stores an integer numerator.
    T,d=inv(L[1:,1:]);G=zeros(N);G[1:,1:]=T
    diagG=Matrix(list(G.diagonal()))
    R=diagG*ones(1,N)+ones(N,1)*diagG.T-2*G
    assert all(R[i,j]>0 for i,j in combinations(range(N),2))
    assert ones(N,1)*R[0,:]+R[:,0]*ones(1,N)-R==2*G
    assert 2*T==ones(N-1,1)*R[0,1:]+R[1:,0]*ones(1,N-1)-R[1:,1:]
    assert (G*L*G)==d*G
    # Pair energies and reversible populations in the counterexample.
    u,v=l[0],l[1]; Q=F(int(R[u,v]),d)
    c=((u,r[0]),(v,r[0])); h=((v,r[1]),(u,r[1]))
    assert all(not set(a)&set(b0) for a,b0 in zip(c,h))
    p=F(1,2); w=F(1,5)
    for y in (p,w):
        assert Q/2-2*y*(1-y)*Q==(2*y-1)**2*Q/2
    assert 2*((2*p-1)-(2*w-1))*Q==6*Q/5
    face=face_reduction(L,G,d,S,l,r)
    H,D,_=windows()
    P=b*eye(b)-ones(b)
    W=P*G[l,r]*P
    CW=H*W+W*H
    assert rank(W)==rank(W*D)==6 and rank(CW)==12
    assert sum(W[i,j] for i in range(b) for j in range(b))==0
    # C''=-8*CW/(b^4*d). Select lexicographically first largest entry for display.
    mag,i,j=max((abs(int(CW[i,j])),-i,-j) for i in range(b) for j in range(b))
    pi,pj=-i,-j
    a=8*mag; den=b**4*d
    width=2*4*6+2*(N-1)
    s=F(1)
    while 4*(width**4+48**4)*s*s*den>factorial(4)*a:s/=2
    assert 4*(width**4+48**4)*(2*s)**2*den>factorial(4)*a
    gap=rat(a*s.numerator**2,4*den*s.denominator**2)
    # Two sign choices, two windows. Distinct internal parents of each escaped site?
    exits=[]
    for side in (l,r):
        out=[(i,j) for i in side for j in range(N) if j not in side and L[i,j]]
        assert len(out)==len(set(j for i,j in out))==11
        exits.append(len(out))
    # Per-cut load. Check degree-in-label bound and telescoping for all dipoles.
    weights=[];A=zeros(n+2,N)
    for k in range(n+2):
        for i,x in enumerate(X):A[k,i]=int(max(x)<=k)
        weights.append(sum(abs(max(X[i])-max(X[j])) for i,j,_ in E if A[k,i]!=A[k,j]))
    assert max(weights)==21
    M=A.T*A
    times=Matrix(list(M.diagonal()))
    distances=times*ones(1,N)+ones(N,1)*times.T-2*M
    assert all(distances[i,j]==abs(max(x)-max(X[j])) and
               d*distances[i,j]<=21*R[i,j] for i,x in enumerate(X) for j in range(N))

    return dict(cells=n,sites=N,edges=len(E),wedge_dimension=comb(N,2)**2,
        sharp_comparisons=comb(N,2),Q=rat(R[u,v],d),boundary=face,
        sigma_squared=rat(4*sum(x*x for x in W),b**6*d*d),exit_links=exits,
        escape=rat(2*sum(exits),b),current_rank=6,charge_rank=12,
        sites_of_peak=[X[l[pi]],X[r[pj]]],peak_signed_second=rat(-8*CW[pi,pj],den),
        proof_time=rat(s.numerator,s.denominator),gap_lower=gap,
        max_cut_load=max(weights),all_cut_loads=weights)

def lead():
    # Finite exact control up through the displayed order only. No finite-lead inference.
    depth=7
    B=zeros(depth)
    for i in range(depth-1): B[i+1,i]=1; B[i,i+1]=-1
    assert B+B.T==zeros(depth)
    z=eye(depth)[:,0]; W=z
    even=[]
    for j in range(2*depth):
        if j%2:assert W[0]==0
        else:
            r=j//2
            a=comb(2*r,r)-(comb(2*r,r-1) if r else 0)
            assert W[0]==(-1)**r*a
            even.append(int(W[0]))
        W=B*W
    return even

def result():
    return dict(version='0.1',physical_promotion=0,window_dets=windows()[2],
                lead_even_moments=lead(),cases=[chain(n) for n in (9,12,15,18)])

if __name__=='__main__':
    for ln in (here/'SHA256SUMS').read_text().splitlines():
        digest,path=ln.split('  ')
        if hashlib.sha256((here/path).read_bytes()).hexdigest()!=digest:
            raise SystemExit('Digest mismatch: '+path)
    got=json.loads(json.dumps(result()))
    assert got==json.loads((here/'checks.json').read_text())
    print('PASS: exact finite checks on four tetrahedral chains and discrete lead moments')
