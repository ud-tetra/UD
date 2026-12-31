"""Exact sign-count witness. Pure Python, no trigonometric or floating point calls."""
from math import factorial,gcd
from itertools import combinations
from fractions import Fraction as F
import json,sys
from pathlib import Path
HERE=Path(__file__).resolve().parent
T=24
H=32
K=110
X=(3,3,1,-1)
def negM(x):
    return tuple((x[i-1] if i else 0)-4*x[i]+(x[i+1] if i<3 else 0) for i in range(4))
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def exact_matrix():
    cells=['ABCD','BCDE','CDEF','DEFG']
    faces=sorted({f for c in cells for f in combinations(c,3)})
    D=[[sum((-1)**j for j in range(4) if tuple(c[:j]+c[j+1:])==f) for c in cells] for f in faces]
    M=[[dot(x,y) for x in zip(*D)] for y in zip(*D)]
    assert len(faces)==13 and M==[[-v for v in negM(w)] for w in zip(*[tuple(int(i==j) for i in range(4)) for j in range(4)])]
    assert all(set(a)&set(b) for a,b in combinations(cells,2))
    assert -dot(negM(X),X)==58
    return M
def dominance():
    # Bounds from p^2-p-1=0, then square the listed positive frequency endpoints.
    lo,hi=F(1618,1000),F(1619,1000)
    assert lo**2-lo-1<0<hi**2-hi-1
    freq=[(F(a,100),F(b,100)) for a,b in [(154,155),(183,184),(214,216),(237,238)]]
    lam=[(4-hi,4-lo),(5-hi,5-lo),(3+lo,3+hi),(4+lo,4+hi)]
    for (u,v),(a,b) in zip(freq,lam):assert u**2<a<b<v**2
    # For x=(a,a,1,-1), the coefficient list before projection normalization is (P,P,R,-R).
    P=2+4*lo
    ratio=(4-2*lo)/P
    rows=[(F(1),hi,hi*ratio,ratio),(hi,F(1),ratio,hi*ratio)]
    bounds=[]
    for row,k in zip(rows,(1,0)):
        z=sum(row[j]*max(F(1),freq[j][1]/freq[k][0]) for j in range(4) if j!=k)/lo
        assert 0<z<1
        bounds.append(str(z))
    for a in [1,2]:
        # Lower bound for the frequency-weighted remainder at site 1 exceeds the declared main mode.
        rho_min=((1+lo)-a*(hi-1))/(a*(1+hi)+(hi-1))
        assert 1+(1+lo)*rho_min*freq[2][0]/freq[1][1]>hi
    return bounds
def coefficients():
    # Integer Horner evaluation at grid index m with common divisor (2K)! H^(2K).
    den=factorial(2*K)*H**(2*K)
    v=X;p=[]
    for k in range(K+1):
        f=den//(factorial(2*k)*H**(2*k))
        assert f*factorial(2*k)*H**(2*k)==den
        p.append(tuple(z*f for z in v));v=negM(v)
    n=2*K+2
    # Absolute tail bound from the infinity norm of M, for value and slope.
    rat=F(6*T*T,n*(n+1))
    e=F(3*6**(K+1)*T**n,factorial(n))/(1-rat)
    assert rat<1 and e<1/F(10**30) and n*e/T<1/F(10**30)
    return den,[tuple(reversed(p)) for p in zip(*p)]
def evaluate(p,m):
    a=b=0
    for c in p:
        b=m*m*b+a
        a=m*m*a+c
    return a,2*m*H*b
def detector(states,lo,hi,h):
    # Exact inclusive switch at +h or -h, with two possible memory values.
    out=set()
    for sign,count in states:
        if sign>0:
            if lo<=-h:out.add((-1,count+1))
            if hi>-h:out.add((1,count))
        else:
            if hi>=h:out.add((1,count+1))
            if lo<h:out.add((-1,count))
    return out
def grid():
    d,p=coefficients()
    eps=d//(10**30)+1
    paths=[]; allr=[]
    for row in p[:2]:
        flips=[];last=None;lastd=None
        states={(1,0)}
        sampled=[]
        for m in range(T*H+1):
            v,vd=evaluate(row,m)
            assert abs(v)>eps
            if m:
                # The norm of the velocity is sqrt(58)<8, and each acceleration is <16.
                away=(abs(last)-eps)*H>8*d
                monotone=(abs(lastd)-eps)*H>16*d
                assert away or monotone
                if last*v<0:
                    assert monotone and not away
                    flips.append([m-1,m])
            states=detector(states,v-eps-d//16,v+eps+d//16,d//8)
            last,lastd=v,vd
            sampled.append(len(flips))
        assert states=={((-1)**len(flips),len(flips))}
        paths.append(sampled)
        allr.append(dict(count=len(flips),bracket_index_pairs=flips,all_sampled_counts=sorted(c for s,c in states)))
    assert [r['count'] for r in allr]==[14,12]
    ev=sorted((a,b,i) for i,r in enumerate(allr) for a,b in r['bracket_index_pairs'])
    # Certify first two-count separation, stopping at the first incompatibility.
    c=[0,0];end=-1
    for a,b,i in ev:
        assert a>=end
        c[i]+=1;end=b
        if abs(c[0]-c[1])>1:
            assert c==[7,5]
            break
    else:raise AssertionError
    return dict(horizon=T,grid_denominator=H,taylor_last_index=K,observers=allr,
                first_violation_index_pair=[a,b],first_violation_counts=c)
def ser():
    # Reach every bit pattern from zero, verify the relative count for every edge of the state graph.
    pairs=[(i,j+7) for j in range(4) for i in range(j,j+4)]
    nbr=[[i+j-k for i,j in pairs if k in (i,j)] for k in range(11)]
    zero=(0,)*11
    states={0:zero}
    q=[0];arcs=0
    for mask in q:
        h=states[mask]
        for i,j in pairs:assert h[i]-h[j]==((mask>>i)^(mask>>j))&1
        for k in range(11):
            if not all((((mask>>i)^(mask>>k))&1)==int(k>=7) for i in nbr[k]):continue
            b=mask^(1<<k)
            ht=list(h);ht[k]+=1;ht=tuple(ht)
            assert max(ht[7:])-min(ht[7:])<=1
            if b in states:
                assert len(set(x-y for x,y in zip(ht,states[b])))==1
            else:states[b]=ht;q.append(b)
            arcs+=1
    return dict(reachable_bits=len(states),directed_transitions=arcs,cell_spread=max(max(h[7:])-min(h[7:]) for h in states.values()))
def main():
    if not __debug__:raise RuntimeError('Run with assertions')
    data=dict(M=exact_matrix(),sufficient_upper_bounds=dominance(),clock=grid(),native=ser())
    s=json.dumps(data,indent=2)+'\n'
    if '--check' in sys.argv:assert s==(HERE/'clock.json').read_text()
    else:(HERE/'clock.json').write_text(s)
    print('PASS',data['sufficient_upper_bounds'],data['clock']['first_violation_index_pair'],data['native'])
if __name__=='__main__':main()
