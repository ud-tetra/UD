"""UD v0.7. Integer interval arithmetic for simultaneous tick reports on four cells."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter,defaultdict
from math import factorial
import hashlib,json
import numpy as np
import sympy as sp

HERE=Path(__file__).resolve().parent
PAIRS=list(combinations(range(4),2))
UNIT=1<<24
SAFE=16 # 2^-20 in units of 2^-24
N=512
Q=1<<64
STEPS=12*N
DEG=12
P4=1+8+32
C4=P4+4

def graph(h):
    A=np.zeros((4,4),dtype=int)
    for k,(i,j) in enumerate(PAIRS):
        if h>>k&1:A[i,j]=A[j,i]=1
    return A
def connected(h):
    return bool(np.all(np.linalg.matrix_power(np.eye(4,dtype=int)+graph(h),3)>0))
GRAPHS=[h for h in range(64) if connected(h)]
assert len(GRAPHS)==38
def step(h):
    M=4*sp.eye(4)-sp.Matrix(graph(h))
    F=sp.zeros(8);F[:4,4:]=sp.eye(4);F[4:,:4]=-M
    assert 2*sp.Rational(7,N)**(DEG+1)/factorial(DEG+1)<sp.Rational(1,Q)
    fac=factorial(DEG)*N**DEG
    P=sp.eye(8)*fac;T=sp.eye(8)
    for k in range(1,DEG+1):
        T=T*F
        P+=T*(fac//(factorial(k)*N**k))
    return np.array([[int((u*Q+fac//2)//fac) for u in row] for row in P.tolist()],dtype=object)
def rows(mask):
    P=step(mask);R=np.eye(8,dtype=object)*Q
    assert 72*STEPS*2**44<Q and 4*2**20*2**44+UNIT*2**20<UNIT*2**44
    Z=np.empty((STEPS+1,8,8),dtype=np.int64)
    for k in range(STEPS+1):
        Z[k]=(R+Q//(2*UNIT))//(Q//UNIT)
        if k<STEPS:R=(R@P+Q//2)//Q
    assert np.max(abs(Z[:,:4]))<=UNIT+SAFE
    return Z
def report(H,x,width):
    # width is bins per unit s. A report contains only bin number and sensor.
    stride=N//width
    assert stride%2==0
    amplitude=sum(abs(s) for s in x)
    Z=H[:,:,:4]@np.asarray(x,dtype=np.int64)
    ends=Z[::stride,:4];speed=abs(Z[stride//2::stride,4:])
    assert ends.shape==(12*width+1,4)
    tau=SAFE*amplitude
    pos=ends>tau;neg=ends < -tau
    ok=(pos[:-1]&neg[1:]) | (neg[:-1]&pos[1:])
    ok &= speed > (7*UNIT//(2*width)+SAFE)*amplitude
    return [(int(k),int(i)) for k,i in zip(*np.nonzero(ok))]

def pd(H):
    # Bareiss condensation of a symmetric integer matrix. Stop at a nonpositive leading minor.
    A=H.tolist()
    prev=1
    for k in range(8):
        pivot=A[k][k]
        if pivot<=0:return False
        for i in range(k+1,8):
            row=A[i];a=A[k][i]
            for j in range(i,8):
                v=row[j]*pivot-a*A[k][j]
                row[j],rem=divmod(v,prev)
                assert not rem
        prev=pivot
    return True
def decode(all_rows,events,width):
    if len(events)<8:return GRAPHS.copy()
    stride=N//width
    t=np.array([a*stride+stride//2 for a,b in events])
    ids=np.array([b for a,b in events])
    assert len(events)*(UNIT+SAFE)**2<2**62
    rad=3*UNIT//(2*width)+SAFE
    H=all_rows[:,t,ids,:]
    grams=H.transpose(0,2,1)@H
    grams-=np.eye(8,dtype=np.int64)*(len(events)*rad**2)
    return [g for g,B in zip(GRAPHS,grams) if not pd(B)]
def code(lst):return format(sum(1<<GRAPHS.index(h) for h in lst),'010x')
def main():
    tensors=np.stack([rows(g) for g in GRAPHS])
    panel=[x for x in product((-1,0,1),repeat=4) if next((i for i in x if i),0)==1]
    assert len(panel)==40
    answer=dict(plan_sha256=hashlib.sha256((HERE/'PLAN.md').read_bytes()).hexdigest(),
                graph_order=GRAPHS,preparations=panel,outcomes={})
    for w in (64,256):
        details={};count_view=defaultdict(set);lookup=[];freq=Counter();counts=Counter()
        examples=[];hits=Counter()
        for h,H in zip(GRAPHS,tensors):
            s=''
            for x in panel:
                ev=report(H,x,w)
                opts=decode(tensors,ev,w)
                assert h in opts
                freq[len(opts)]+=1;counts[len(ev)]+=1
                if len(opts)==1:hits[h]+=1
                s+=code(opts)
                ct=tuple(sum(i==j for k,i in ev) for j in range(4))
                count_view[ct].add(h);lookup.append(ct)
            details[h]=s
            if h in (P4,C4):
                ev=report(H,(3,3,1,-1),w)
                opts=decode(tensors,ev,w)
                assert h in opts
                examples.append(dict(graph=h,reports=ev,remaining=opts))
        exact_counts=sum(len(count_view[c])==1 for c in lookup)
        answer['outcomes'][w]=dict(total=len(lookup),unique=freq[1],abstain=len(lookup)-freq[1],
             compatible_counts=dict(sorted(freq.items())),unique_by_graph={h:hits[h] for h in GRAPHS},
             count_catalog_unique=exact_counts,reported_range=[min(counts),max(counts)],examples=examples,
             remaining_hex=details)
    print(json.dumps(answer,sort_keys=False,separators=(',',':')))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    main()
