"""Finite exact checks for UD correlation persistence v0.1. No time stepping."""
import hashlib, json, itertools as it, math
from fractions import Fraction as F
from pathlib import Path
from sympy import Matrix, eye, zeros, ones, diag
from sympy.polys.matrices import DomainMatrix
root=Path(__file__).resolve().parent
if not __debug__: raise SystemExit("Run with assertions enabled")

def ratio(n,d):
    n,d=int(n),int(d); assert d>0
    z=F(n,d)
    return {'raw':[str(n),str(d)],'gcd':str(math.gcd(n,d)),'exact':str(z),
            'readable':format(float(z),'.9g')}

def faces(cells):
    return sorted({f for cell in cells for k in range(1,5)
                   for f in it.combinations(cell,k)},key=lambda x:(len(x),x))

def incidence(S):
    ii={x:i for i,x in enumerate(S)}
    B=zeros(len(S))
    for j,f in enumerate(S):
        if len(f)>1:
            for h in range(len(f)):
                B[ii[f[:h]+f[h+1:]],j]=(-1)**h
    assert (B*B).is_zero_matrix
    T=B.applyfunc(abs)
    assert set((T*T).todok().values())=={2}
    edges=list(B.todok())
    D=zeros(len(S),len(edges)); c=zeros(len(edges),1)
    for r,(i,j) in enumerate(edges):D[i,r]=1; D[j,r]=-1
    for a,b,sign in [((0,1,2),(0,1),1),((0,1),(0,),1),
                     ((0,1,2),(0,2),-1),((0,2),(0,),-1)]:
        c[edges.index((ii[b],ii[a]))]=sign
    assert (D*c).is_zero_matrix and c.dot(c)==4
    adj=T+T.T
    return diag(*list(adj*ones(len(S),1)))-adj, len(T.todok()),len((T*T).todok())

def solve(A):
    P,k=DomainMatrix.from_Matrix(A).to_sparse().inv_den()
    P,k=P.to_Matrix(),int(k)
    if k<0:P,k=-P,-k
    assert k>0 and A*P==k*eye(A.rows)
    return P,k

def chain(n,old):
    cells=[tuple(range(j,j+4)) for j in range(n)]
    S=faces(cells); left,right=faces(cells[:3]),faces(cells[-3:])
    L,links,diamonds=incidence(S)
    # Different ground from the prior replay. Each graph site represents one simplex.
    N,k=solve(L[:-1,:-1]); A=zeros(len(S));A[:-1,:-1]=N
    G=A.extract(list(map(S.index,left)),list(map(S.index,right)))
    b=len(left);assert b==31==len(right) and not set(left)&set(right)
    P=b*eye(b)-ones(b)
    W=P*G*P
    # Direct contrast rank via exact row reduction of integer centered block.
    rank=DomainMatrix.from_Matrix(W).rank()
    assert rank==6
    # Trace formula for the unoptimized equal-amplitude product.
    raw=4*sum(x*x for x in W); den=b**6*k**2
    sig=F(int(raw),int(den))
    t=[list(map(int,row)) for row in G.tolist()]
    total=peak=0
    for i,j in it.combinations(range(b),2):
        row=[x-y for x,y in zip(t[i],t[j])]
        peak=max(peak,max(row)-min(row))
        total+=4*sum((row[h]-row[g])**2 for h,g in it.combinations(range(b),2))
    assert sig==F(total,k*k*b**4)>0
    v=F(peak,k)
    assert v==F(old['interaction_norm']['exact']) and n==old['intervening']+6
    assert sig<=v*v and links==old['links']
    # Normal curvature and a certified fixed time, chosen from the proof bound.
    B=108*v+4*v*v
    # Rational dyadic event with B^2 s^2 <= sigma^2. Largest passing power of 1/2 <=1.
    s=F(1)
    while B*B*s*s>sig:s/=2
    assert s==1 or B*B*(2*s)**2>sig
    lower=sig*s*s/2
    return {'cells':n,'sites':len(S),'links':links,'negative_diamonds':diamonds,'moving_flux_slope':4,
            'contrast_rank':rank,'sigma_squared':ratio(raw,den),'direct':ratio(total,k*k*b**4),
            'onset':ratio(2*raw,den),'max_cross':ratio(peak,k),'curvature_bound':str(B),
            'probe':str(s),'entropy_floor':ratio(lower.numerator,lower.denominator)}

def edge_test():
    verts=tuple(range(4)); edges=list(it.combinations(verts,2));S=faces([verts])
    L,_,_=incidence(S)
    faces3=list(it.combinations(verts,3))
    code=zeros(15,6)
    for j,ed in enumerate(edges):
        code[S.index(ed),j]=1
        for i in ed:code[S.index((i,)),j]=1
    def face(F):return faces([F])
    def restrict(F):
        H=face(F)
        return Matrix(6,15,lambda i,j:int(j==S.index(H[i]))-int(j==S.index(F)))
    dets=[int((restrict(f)*code).det()) for f in faces3]
    assert list(map(abs,dets))==[1]*4
    count=0
    for perm in it.permutations(verts):
        for i,s in enumerate(S):
            for j,e in enumerate(edges):
                idx=lambda r:tuple(sorted(perm[a] for a in r))
                assert code[S.index(idx(s)),edges.index(idx(e))]==code[i,j]
        count+=1
    incoming=faces3[0]; U=[S.index(t) for t in face(incoming)]
    Q=[i for i in range(len(S)) if i not in U]
    M=L.extract(Q,Q)
    assert M.det()==15525
    H=zeros(15,7)
    for j,i in enumerate(U): H[i,j]=1
    X=-M.inv()*L.extract(Q,U)
    for j,i in enumerate(Q): H[i,:]=X[j,:]
    assert (L*H).extract(Q,range(7)).is_zero_matrix
    assert H*ones(7,1)==ones(15,1)
    mismatch=[]
    for f in faces3[1:]:
        transfer=restrict(f)*H[:,:6]
        assert abs(transfer.det())*15525==1
        mismatch.append(transfer*restrict(incoming)*code-restrict(f)*code)
    assert [a.rank() for a in mismatch]==[4,4,4]
    assert Matrix.vstack(*mismatch).rank()==6
    swap={0:1,1:0,2:2,3:3}
    def char(space,oriented):
        tr=0
        for s in space:
            t=tuple(swap[x] for x in s)
            if tuple(sorted(t))==s:tr+=-1 if oriented and t!=s else 1
        return tr
    traces=[char(face(incoming),False)-1,char(edges,False),char(edges,True)]
    assert traces==[2,2,0]
    return dict(face_determinants=dets,symmetries=count,traces=traces,
                grounded_det=int(M.det()),transfer_abs_det='1/15525',
                single_exit_defect_ranks=[4]*3,joint_defect_rank=6)

def checks():
    old=json.loads((root/'relations/verified.json').read_text())
    return {'physical_promotion':0,'cases':[chain(n,z) for n,z in zip((9,12,15,18),old['sph'],strict=True)],
            'edge_code':edge_test()}

if __name__=='__main__':
    for line in (root/'SHA256SUMS').read_text().splitlines():
        sha,fn=line.split('  ')
        if hashlib.sha256((root/fn).read_bytes()).hexdigest()!=sha:
            raise SystemExit('Changed file '+fn)
    if checks()!=json.loads((root/'dynamics.json').read_text()):
        raise SystemExit('Mismatch')
    print('PASS: exact onset, four graphs, two variance calculations, controls and edge code')
