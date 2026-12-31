"""UD v0.6. Finite incidence checks and a numerical check of the angular laws."""
from itertools import combinations
from collections import Counter,deque
from math import sin,cos,sqrt,acos,asin,pi
import numpy as np
import sympy as sy
from scipy.integrate import quad
from scipy.linalg import expm
import json

def complex_data(tops):
    # Increasing deletion signs before a consistent reorientation of the columns.
    faces={}
    for j,t in enumerate(tops):
        for k in range(4):
            hits=faces.setdefault(t[:k]+t[k+1:],[])
            if len(hits)==2:return 'face_overfull'
            hits.append((j,(-1)**k))
    n=len(tops); nbr=[{} for i in range(n)]
    for f in faces.values():
        if len(f)==2:
            (i,b),(j,c)=f
            nbr[i][j]=nbr[j][i]=-b*c
    ori={0:1}; stack=[0]; bad=False
    while stack:
        i=stack.pop()
        for j,sign in nbr[i].items():
            if j not in ori:ori[j]=ori[i]*sign;stack.append(j)
            elif ori[j]!=ori[i]*sign:bad=True
    if len(ori)<n:return 'disconnected'
    if bad:return 'orientation_conflict'
    D=np.zeros((len(faces),n),dtype=np.int64)
    for r,f in enumerate(faces.values()):
        for j,b in f:D[r,j]=b*ori[j]
    A=np.zeros((n,n),dtype=np.int64)
    for i in range(n):
        for j in nbr[i]:A[i,j]=1
    M=D.T@D
    assert np.array_equal(M,4*np.eye(n,dtype=int)-A)
    if not any(len(f)==1 for f in faces.values()):
        assert not np.any(M@np.ones(n,dtype=int))
        return 'closed'
    return D,M,nbr

def path(n):
    return [tuple(range(i,i+4)) for i in range(n)]
def ring(n):
    return [tuple(sorted([0,1,2+i,2+(i+1)%n])) for i in range(n)]

def distances(nbr,i):
    d={i:0};p=Counter({i:1});q=deque([i])
    while q:
        a=q.popleft()
        for b in nbr[a]:
            if b not in d:d[b]=d[a]+1;q.append(b)
            if d[b]==d[a]+1:p[b]+=p[a]
    return d,p

def finite():
    cells=list(combinations(range(6),4)); counts=Counter(); hist=Counter()
    panels={'six_labels':(list(t) for k in range(1,16) for t in combinations(cells,k)),
            'paths':[path(n) for n in range(7,33)],
            'rings':[ring(n) for n in range(5,33)]}
    out={}
    for panel,seq in panels.items():
        counts.clear();hist.clear();mult=0;largest=0
        for top in seq:
            res=complex_data(top)
            if isinstance(res,str):counts[res]+=1;continue
            D,M,nbr=res;n=len(nbr);counts['admitted']+=1
            # Python integers avoid overflow. Compare (−D^T D)^k with BFS.
            T=-M.astype(object);power=np.eye(n,dtype=object)
            first={}
            for i in range(n):
                d,p=distances(nbr,i)
                for j in range(i+1,n):first[i,j]=(d[j],p[j])
            for k in range(1,1+max((d for d,m in first.values()),default=0)):
                power=power@T
                for (i,j),(d,m) in first.items():
                    if k<=d:assert power[i,j]==(m if k==d else 0)
            for d,m in first.values():
                hist[d]+=1;mult+=int(m>1);largest=max(largest,m)
        out[panel]=dict(cases=dict(counts),pairs=sum(hist.values()),by_distance=dict(sorted(hist.items())),multiple_shortest=mult,max_shortest=largest)
    assert sum(out['six_labels']['cases'].values())==2**15-1
    return out

def analytic():
    # Direct check using all nonempty simplex slots, independent of adjacency construction.
    slots=sorted({w for t in path(4) for r in range(1,5) for w in combinations(t,r)},key=lambda s:(len(s),s))
    B=sy.zeros(len(slots))
    for j,s in enumerate(slots):
        if len(s)>1:
            for a,x in enumerate(s):B[slots.index(tuple(t for t in s if t!=x)),j]=(-1)**a
    G=B.T-B;M=-(G*G)[-4:,-4:]
    assert B*B==sy.zeros(39) and M==sy.Matrix(complex_data(path(4))[1])
    p=(1+sy.sqrt(5))/2
    V=sy.Matrix([[1,p,p,1],[p,1,-1,-p],[p,-1,-1,p],[1,-p,p,-1]])
    L=[4-p,5-p,3+p,4+p]
    assert (M*V-V*sy.diag(*L)).applyfunc(sy.simplify).is_zero_matrix
    P=sy.eye(4)
    for a in L[1:]: P=P*(a*sy.eye(4)-M)/(a-L[0])
    v=V[:,0]
    assert (P-v*v.T/v.dot(v)).applyfunc(sy.simplify).is_zero_matrix
    assert (v.dot(V[:,1]))==0
    # Recheck the two strict dominance bounds in v0.5 using rational enclosures.
    # p in (161/100,13/8), |R|/P < 2/21. Port 1 dominant is mode 2,
    # port 2 dominant is mode 1. Frequency quotients bounded by 13/10 or 8/5.
    q=sy.Rational;l,u=q(161,100),q(13,8)
    assert l*l-l<1<u*u-u and (4-2*l)/(2+4*l)<q(2,21)
    assert (4+u)/(5-u)<q(13,10)**2 and (4+u)/(4-u)<q(8,5)**2
    assert (5-u)/(4-u)<q(6,5)**2 # increasing in p
    bounds=[(1+q(2,21)*(u+1)*q(13,10))/l,(q(6,5)+q(2,21)*(u+1)*q(8,5))/l]
    assert max(bounds)<1
    assert sy.simplify(L[1]/L[0]-(29+sy.sqrt(5))/22)==0
    # The two-cell counterexample also has a silent coherent mode.
    A=sy.Matrix(complex_data(path(2))[1])
    assert A*sy.Matrix([1,-1])==5*sy.Matrix([1,-1])
    return dict(dimension=len(slots),filter_rank=1,dominance_upper=list(map(str,bounds)),old_ratio_squared='(29+sqrt(5))/22')

def numeric():
    radius=0;worst=0;ball=0
    for tops in [path(i) for i in range(2,33)]+[ring(i) for i in range(3,33)]:
        D,M,nbr=complex_data(tops)
        for i in range(len(M)):
            d,p=distances(nbr,i)
            last=10.
            for r in range(max(d.values())+1):
                J=[j for j in d if d[j]<=r]; b=M[np.ix_(J,J)]
                val,V=np.linalg.eigh(b)
                assert min(V[:,0]*np.sign(V[0,0]))>0 and 0<val[0]<last-1e-11
                last=val[0];ball+=1
                if tops==path(len(M)):
                    worst=max(worst,abs(last-(4-2*cos(pi/(1+len(J))))))
            radius+=1
    # Compare two-time covariance from a first-order flow with the spectral expansion.
    checks=[];mx=0
    for tops in (path(4),path(19),ring(8)):
        D,M,nbr=complex_data(tops);m,n=D.shape
        G=np.block([[np.zeros((m,m)),-D],[D.T,np.zeros((n,n))]])
        lam,V=np.linalg.eigh(M)
        # Verify marginal intensities from finite angular bins at 3 resolutions.
        for k in (4,7,10):
            h=2.**(-k)
            r=expm(G*h)[-n:,-n:]
            err=np.max(abs(np.arccos(np.diag(r))/(pi*h)-2/pi))
            checks.append([n,k,float(err)])
        for h in (0.,.1,.5,1.25):
            E=expm(G*h)
            for k in range(3):
                ph=np.sqrt(lam)*h
                weights=(np.cos(ph),-np.sqrt(lam)*np.sin(ph),-lam*np.cos(ph))[k]
                mx=max(mx,np.max(abs(E[-n:,-n:]-(V*weights)@V.T)));E=G@E
    # Independent angular integral for E|UV| with normal marginals.
    ae=0
    for rho in [-.98,-.25,0,.15,.5,.99]:
        gamma=acos(rho)
        z=quad(lambda t:abs(cos(t)*cos(t-gamma)),0,2*pi,points=[t% (2*pi) for t in (pi/2,3*pi/2,gamma+pi/2,gamma+3*pi/2)],epsabs=1e-13)[0]/pi
        ae=max(ae,abs(z-2/pi*(sqrt(1-rho*rho)+rho*asin(rho))))
    assert max(worst,mx,ae)<1e-11
    return dict(centers=radius,balls=ball,path_eigen_max=float(worst),flow_covariance_max=float(mx),
        angular_max=ae,angular_bin_errors=checks,adjacent_multiplier=(sqrt(15)+asin(.25))/4,
        example_rates=[sqrt(4-2*cos(pi/(1+i)))/pi for i in (1,2,4,8,16,32)])

if __name__=='__main__':
    if not __debug__:raise RuntimeError("enable checks")
    print(json.dumps(dict(exact=analytic(),enumeration=finite(),numerical=numeric()),indent=2))
