"""Upper endpoint witness and comparison by single-slot release. Python 3.10+, SymPy."""
import json, itertools as it, sympy as sp
from pathlib import Path
from fractions import Fraction as F
if not __debug__: raise SystemExit('Assertions required.')
def subs(cell):
    return {s for k in range(1,len(cell)+1) for s in it.combinations(cell,k)}
cells=[tuple(range(i,i+4)) for i in range(9)]
simp=sorted(set.union(*(subs(c) for c in cells)),key=lambda x:(len(x),x))
g={s:{t for t in simp if len(set(s)^set(t))==1} for s in simp}
edges=[(t[:j]+t[j+1:],t) for t in simp if len(t)>1 for j in range(len(t))]
assert len(simp)==79 and len(edges)==180 and sum(map(len,g.values()))==360
left=set.union(*(subs(c) for c in cells[:3]))
right=set.union(*(subs(c) for c in cells[-3:]))
assert not left&right and len(left)==len(right)==31
assert not any(g[s]&right for s in left)
port=subs((3,4,5))
extra={s+(6,) for s in port}
assert not extra&(left|right) and len(extra)==7
for s in port:
    assert (g[s+(6,)]&left)=={s}
def sizes(region):
    d=max(len(g[x]&region) for x in region)
    diam=0
    for s in region:
        done={s}
        k=0
        while done!=region:
            step=set.union(*(g[x] for x in done))&region
            assert step-done
            done|=step
            k+=1
        diam=max(diam,k)
    return d,diam
deg,diam=sizes(set(simp))
dw,rw=sizes(left)
assert (dw,rw)==sizes(right)==(6,6) and (deg,diam)==(6,10)
# Increase the domain for the first positive charge only, preserving the
# disjoint-window representation even in the enlarged trial space.
de,re=sizes(left|extra)
dspan=4*dw+(de+3*dw)+re+rw
B=7*dw+2*rw
levels=[len(port)]
c={s:1 for s in port}
steps=[]
while len(c)<len(left):
    choices={}
    for i in sorted(c):
        adj=g[i]&left
        rem=adj-c.keys()
        if len(rem)==1:
            j=next(iter(rem))
            value=B*c[i]+sum(c[h] for h in adj if h!=j)
            choices[j]=min(choices.get(j,(value,i)),(value,i))
    assert choices
    for j,(value,i) in sorted(choices.items()):
        steps.append([i,j,value])
        c[j]=value
    levels.append(len(c))
assert levels==[7,11,15,19,23,30,31]
K=sum(v*v for v in c.values())
assert K<=31*59**12
assert dspan<=68
# Independently verify all equations used for the inequalities.
checked={s:1 for s in port}
for i,j,v in steps:
    assert i in checked and j not in checked and (g[i]&left)-checked.keys()=={j}
    assert v==B*checked[i]+sum(checked[k] for k in (g[i]&left)-{j})
    checked[j]=v
assert set(checked)==left and c==checked
# Exact, feasible non-optimized normalized pair product at rational link phases.
def mul(x,y):return (x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0])
def bar(x):return (x[0],-x[1])
def norm(x):return x[0]**2+x[1]**2
data=json.loads(Path(__file__).with_name('trial.json').read_text())
D=data['chart_scale']
U={}
for e,(sign,p) in zip(edges,data['links'],strict=True):
    assert sign in (-1,1) and abs(p)<=D
    U[e]=(F(sign*(D*D-p*p),D*D+p*p),F(sign*2*p*D,D*D+p*p))
    assert norm(U[e])==1
mag=F(0)
cnt=0
for t in simp:
    if len(t)<3:continue
    for l in it.combinations(t,len(t)-2):
        i,j=[tuple(sorted(l+(s,))) for s in t if s not in l]
        h=mul(mul(U[l,i],U[i,t]),bar(mul(U[l,j],U[j,t])))
        mag+=F(1,100)*(1+h[0]);cnt+=1
assert cnt==138
L=sp.Matrix(79,79,lambda i,j:len(g[simp[i]]) if i==j else -int(simp[j] in g[simp[i]]))
G=sp.zeros(79)
G[:78,:78]=L[:78,:78].inv(method='DM')
assert G[:78,:78]*L[:78,:78]==sp.eye(78)
def resistance(i,j):
    q=G[i,i]+G[j,j]-2*G[i,j]
    return F(int(q.p),int(q.q))
def pair_energy(win,wit):
    sites=[s for s in simp if s in win]
    Y={}
    for (s,t),val in zip(it.combinations_with_replacement(sites,2),wit,strict=True):
        x=tuple(val)
        if s==t:assert x[1]==0
        Y[s,t]=x
        Y[t,s]=bar(x)
    W=sum(norm(y) for y in Y.values())
    assert W>0
    assert all(sum(norm(Y[i,j])-norm(Y[j,i]) for j in sites)==0 for i in sites)
    pot=sum(norm(y)*resistance(simp.index(i),simp.index(j)) for (i,j),y in Y.items())/2
    kinetic=F(0)
    for (i,j),u in U.items():
        if i in win and j in win:
            x=[mul(bar(Y[i,k]),Y[j,k]) for k in sites]
            z=(sum(a for a,b in x),sum(b for a,b in x))
            kinetic-=4*mul(u,z)[0]
    # Directly check the orientation and the Hermitian shortcut by summing
    # all four directed terms for each link and both charge signs.
    direct=F(0)
    for (i,j),u in U.items():
        if i not in win or j not in win:continue
        for k in sites:
            for left,right,phase in [(Y[i,k],Y[j,k],u),(Y[k,i],Y[k,j],bar(u))]:
                direct-=mul(mul(bar(left),phase),right)[0]
                direct-=mul(mul(bar(right),bar(phase)),left)[0]
    assert direct==kinetic
    return (kinetic+pot)/W
energies=[pair_energy(win,q) for win,q in zip([left,right],data['pair_triangles'],strict=True)]
total=mag+sum(energies)
assert F(-151502864479,10**10)<total<F(-151502864478,10**10)
def bounds(x):
    den=10**10
    return [str(F((x*den)//1,den)),str(F(-((-x*den)//1),den))]
print(json.dumps(dict(graph=[79,len(edges),cnt],global_degree_diameter=[deg,diam],
    window_degree_diameter=[dw,rw],extended_degree_diameter=[de,re],layers=levels,
    spectator_bound=B,energy_span=dspan,K=K,strict_variational_floor=str(F(1,dspan*K)),
    trial=dict(pair_energy_intervals=list(map(bounds,energies)),wilson_interval=bounds(mag),
    energy_interval=bounds(total)),forcing_order=steps),indent=2,sort_keys=True))
