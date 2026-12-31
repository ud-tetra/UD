"""UD relations v0.1. Exact finite checks only. Python >=3.10, SymPy 1.14."""
from pathlib import Path
from itertools import combinations as C, combinations_with_replacement as CWR
import hashlib, json, sys, math
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy import Matrix, Rational as Q

root=Path(__file__).resolve().parent
if not __debug__: raise SystemExit('Assertions required. Omit -O.')

def frac(n,d):
    n,d=int(n),int(d)
    assert d>0
    x=Q(n,d)
    return dict(raw=[str(n),str(d)],gcd=str(math.gcd(abs(n),d)),
                exact=str(x),display=str(x.evalf(10)))

def union(tops):
    return sorted({x for top in tops for k in range(1,len(top)+1)
                    for x in C(top,k)},key=lambda t:(len(t),t))

def path(n):
    return [tuple(range(i,i+4)) for i in range(n)]

def graph(S):
    D=sp.zeros(len(S))
    for j,y in enumerate(S):
        if len(y)==1:continue
        for x in C(y,len(y)-1):
            i=S.index(x)
            D[i,j]=D[j,i]=-1; D[i,i]+=1; D[j,j]+=1
    return D

def solve_numer(A):
    N,d=DomainMatrix.from_Matrix(A).to_sparse().inv_den()
    N,d=N.to_Matrix(),int(d)
    if d<0: N,d=-N,-d
    assert d>0 and A*N==d*sp.eye(A.rows)
    return N,d

def pb5():
    S=union([tuple(sorted((i,(i+1)%5,5,6))) for i in range(5)])
    n=len(S); ix=S.index
    B=sp.zeros(n); B0=sp.zeros(n)
    mark=lambda x:{0,1}<=set(x)
    for j,c in enumerate(S):
        if len(c)>1:
            for k in range(len(c)):
                a=c[:k]+c[k+1:]; i=ix(a)
                B[i,j]=(-1)**k
                if mark(c)==mark(a): B0[i,j]=B[i,j]
    assert n==43 and len(B.todok())==97 and len((B-B0).todok())==8
    assert (B*B).is_zero_matrix and (B0*B0).is_zero_matrix
    A=B-B.T; A0=B0-B0.T
    u=Matrix([(-1 if x[:2]==(0,4) else 1) if sum(j<5 for j in x)==2 else 0 for x in S])
    v=Matrix([0 if u[i] else (1 if len(x)>1 else (-2 if x[0]<5 else 5))
              for i,x in enumerate(S)])
    assert -A*A*u==2*u and -A*A*v==7*v
    assert all((not u[i] and not (A*u)[i]) or (not v[i] and not (A*v)[i]) for i in range(n))
    p,m=v+u,v-u
    assert p.dot(p)==m.dot(m)==106
    def flows(x):return Matrix(2*A).multiply_elementwise(x*x.T)
    jp,jm=flows(p),flows(m)
    assert jp.applyfunc(abs)==jm.applyfunc(abs)
    diff=jp-jm
    assert diff*sp.ones(n,1)==sp.zeros(n,1)
    changed=set((i,j) for i,j in diff.todok() if i<j)
    assert len(changed)==40
    loops=[]
    for P in [(),(5,),(6,),(5,6)]:
        route=[]
        for i in range(5):
            route.extend([ix((i,)+P),ix(tuple(sorted((i,(i+1)%5)))+P)])
        for i,j in zip(route,route[1:]+route[:1]):
            changed.remove(tuple(sorted((i,j))))
            assert jp[j,i]==-jm[j,i]==(2 if P else -4)
        loops.append(dict(poles=list(P),edges=len(route),forward=int(jp[route[1],route[0]])))
    assert not changed
    def deriv(x,T):return [int(2*x[i]*(T*x)[i]) for i in (0,1)]
    dg=[deriv(x,A0) for x in (p,m)]
    assert dg==[[4,12],[12,4]] and deriv(p,A)==deriv(m,A)==[8,8]
    L=(-A0*A0)[:7,:7]; d=sp.eye(7)[:,0]-sp.eye(7)[:,1]; g=sp.eye(7)[:,4]-sp.eye(7)[:,2]
    assert L*d==3*d-g and L*g==4*g-d
    assert u[:7,:]==sp.zeros(7,1) and (A0*u)[:7,:]==d
    for a in (v[:7,:],(A0*v)[:7,:]):
        assert L*a==7*a and a[0]==a[1]==-2
    return dict(sites=n,incidences=len(B.todok()),changed=40,loops=loops,
        gated_incidences=len((B-B0).todok()),closed_slopes=deriv(p,A),
        gated_slopes=dg,antisymmetric_block=[[3,-1],[-1,4]])

def contract(k):
    # Middle slab, embedded in a chain with at least three cells on each side.
    A=union([(0,1,2)]); B=union([(k,k+1,k+2)])
    full=union([tuple(range(i,i+4)) for i in range(-3,k+3)])
    D=graph(full)
    I=[x for x in union(path(k)) if x not in A]
    block=lambda a,b: D.extract([full.index(t) for t in a],[full.index(t) for t in b])
    M=block(I,I); E=-block(I,A)
    exterior=[x for x in full if x not in I and x not in A]
    F=-block(I,exterior)
    assert all(I[i] in B for i,j in F.todok())
    N,d=solve_numer(M); assert min(N)>=0
    H=N*E
    assert (H.row_join(N*F))*sp.ones(len(A)+len(exterior),1)==d*sp.ones(len(I),1)
    rows=[list(H.row(I.index(x))) for x in B];assert min(map(sum,rows))>0
    # Common denominator for each pair is the product of both integer row sums.
    pairs=[]
    for v,w in C(rows,2):
        a,b=sum(v),sum(w); overlap=sum(min(y*b,z*a) for y,z in zip(v,w))
        pairs.append((Q(a*b-overlap,a*b),a*b-overlap,a*b))
    q,num,den=max(pairs); assert 0<q<1
    return dict(shifts=k,solved=len(I),output_pairs=len(pairs),coefficient=frac(num,den))

def moment(W):
    a=sp.zeros(31)
    for (i,j),(re,im) in zip(CWR(range(31),2),W,strict=True):
        assert i!=j or not im
        a[i,j]=a[j,i]=re**2+im**2
    assert min(a)>0
    S=2*(sp.diag(*list(a*sp.ones(31,1)))-a)
    assert S*sp.ones(31,1)==sp.zeros(31,1)
    return a,sum(a),S

def test_state(G,d):
    f=root/'trial.json'
    assert hashlib.sha256(f.read_bytes()).hexdigest()=='2c3f8e29121deefb41678ea09a433d0a395891023ee6947900db5897d9bb4596'
    (a,wa,L),(b,wb,R)=map(moment,json.loads(f.read_text())['pair_triangles'])
    var=(L*G*R*G.T).trace(); den=wa*wb*d*d
    assert var>0
    # Separate integer summation over all 31^4 joint occupations.
    T=[list(map(int,row)) for row in G.tolist()]
    b=[list(map(int,row)) for row in b.tolist()]; count=total=0
    for i,j in C(range(31),2):
        row=[r-s for r,s in zip(T[i],T[j])]
        total+=4*a[i,j]*sum(b[k][l]*(row[k]-row[l])**2 for k,l in C(range(31),2))
        count+=4*math.comb(31,2)
    assert total==var and count==31**2*30**2
    return dict(norms=[int(wa),int(wb)],noncoincident_terms=count,
        variance=frac(var,den),energy_split_at_unit_control=frac(4*var,den+var))

def sph(m):
    cells=path(m+6); S=union(cells); n=len(S)
    L,R=union(cells[:3]),union(cells[-3:])
    A,B=union([(3,4,5)]),union([(3+m,4+m,5+m)])
    assert len(L)==len(R)==31 and set(L).isdisjoint(R)
    W=graph(L)
    assert graph(R)==W and max(W.diagonal())==6
    seen=sp.eye(31)
    adj=sp.eye(31)+sp.diag(*W.diagonal())-W
    for _ in range(5): seen=seen*adj
    assert min(seen)==0 and min(seen*adj)>0
    D=graph(S); assert max(D.diagonal())==6
    def cut(W):
        return {x for x in W if any(D[S.index(x),j] for j,y in enumerate(S) if y not in W)}
    assert cut(L)==set(A) and cut(R)==set(B)
    p=S.index((5,6)); ids=[i for i in range(n) if i!=p]
    N,d=solve_numer(D.extract(ids,ids))
    def ind(t):return ids.index(S.index(t))
    G=N.extract(list(map(ind,L)),list(map(ind,R)))
    # The determinant and all factor checks are on contrast coordinates.
    def contrasts(s,t):
        P=G.extract([L.index(i) for i in s],[R.index(j) for j in t])
        return Matrix(len(s)-1,len(t)-1,lambda i,j:P[i,j]-P[i,-1]-P[-1,j]+P[-1,-1])
    A,B=sorted(A),sorted(B)
    J=contrasts(A,B)
    P=contrasts(L,B); Qb=contrasts(A,R)
    inv,e=solve_numer(J)
    assert P*inv*Qb==e*contrasts(L,R)
    det=J.det(method='domain-ge');assert det!=0
    # Infinity norm of the diagonal interaction by the right-hand range.
    vmax=max(max(r)-min(r) for r in ((G.row(i)-G.row(j)) for i,j in C(range(31),2)))
    out=dict(intervening=m,sites=n,links=sum(map(int,D.diagonal()))//2,
             contrast_rank=J.rows,interaction_norm=frac(vmax,d))
    if m==3:
        cross=contrasts([(4,),(5,)],[(6,),(7,)])[0,0]
        assert cross>0
        out.update(port_det=frac(det,d**6),sample_45_67=frac(cross,d),trial=test_state(G,d))
    return out

def checks():
    return dict(pb5=pb5(),contraction=[contract(k) for k in (3,6)],
                sph=[sph(m) for m in (3,6,9,12)],physical_promotion=0)

if __name__=='__main__':
    for line in (root/'SHA256SUMS').read_text().splitlines():
        digest,name=line.split('  ')
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise SystemExit('Checksum mismatch: '+name)
    actual=checks()
    if actual!=json.loads((root/'verified.json').read_text()):
        raise SystemExit('Receipt mismatch')
    print('PASS: manifest, PB5, harmonic transfers, M9/M12/M15/M18, M9 joint contrast')
