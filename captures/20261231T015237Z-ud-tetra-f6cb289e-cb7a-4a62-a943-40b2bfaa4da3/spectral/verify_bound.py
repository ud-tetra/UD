from fractions import Fraction as F
from itertools import combinations
from collections import Counter
import sympy as sp
from pathlib import Path
cells=[set(range(i,i+4)) for i in range(9)]
s=sorted({q for t in cells for k in range(1,5) for q in combinations(sorted(t),k)},key=lambda q:(len(q),q))
ix={q:i for i,q in enumerate(s)}
edges=[(ix[q[:k]+q[k+1:]],j) for j,q in enumerate(s) if len(q)>1 for k in range(len(q))]
N=len(s)
L=sp.zeros(N)
for i,j in edges:
 L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
G=sp.zeros(N)
G[:-1,:-1]=L[:-1,:-1].inv(method='DM')
assert L[:-1,:-1]*G[:-1,:-1]==sp.eye(N-1)
J=[[i for i,q in enumerate(s) if any(set(q)<=t for t in cells[j:j+3])] for j in [0,6]]
assert len(s)==79 and len(edges)==180 and not set(J[0])&set(J[1])
assert len(J[0])==len(J[1])==31 and sum(len(t)*(len(t)-1)//2 for t in s if len(t)>2)==138
S=[s[i] for i in J[0]]
ed=[(S.index(s[i]),S.index(s[j])) for i,j in edges if i in J[0] and j in J[0]]
C=[]
for k,t in enumerate(S):
 if len(t)<3:continue
 for q in combinations(t,len(t)-2):
  i=S.index(q);j,h=[S.index(tuple(sorted(set(q)|{x}))) for x in t if x not in q];C.append([(i,j),(j,k),(i,h),(h,k)])
ov=Counter(e for d in C for e in d)
nodes=[sorted(set(i for e in d for i in e)) for d in C]
assert len(C)==48 and len(ed)==66 and len(ov)==66
M=[[j for k,j in ed if k==i]+[k for k,j in ed if j==i] for i in range(31)]
# Under reflection r of the 12 vertices, restrict both 31-windows to the same order.
rev=[ix[tuple(11-i for i in q[::-1])] for q in s]
assert sorted(rev[i] for i in J[0])==J[1]
assert sorted((rev[i],rev[j]) for i,j in edges)==sorted(edges)
# Coulomb norm for charge x, reflection r. G restricted to neutral charges commutes with r.
K=sp.Matrix(31,31,lambda i,j:G[J[0][i],J[0][j]])
B=sp.Matrix(31,31,lambda i,j:G[J[0][i],rev[J[0][j]]])
# Grounded gauge, remove constants. B is symmetric on neutral subspace.
B=sp.Matrix(31,31,lambda i,j:B[i,j]-B[i,0]-B[0,j]+B[0,0])
assert B==B.T
V=sp.Matrix(31,31,lambda i,j:(K[i,i]+K[j,j]-2*K[i,j])/2)
def deficit(i,j):
 vals=[B[i,l]-B[j,l] for l in range(31)]
 return max(vals)-min(vals)
D=sp.Matrix(31,31,deficit)
P=V-D/2

if not __debug__:raise SystemExit("Run with assertions enabled")
import csv,json
W=[[int(k) for k in row] for row in csv.reader((Path(__file__).parent/'pair.csv').open())]
assert len(W)==31 and all(len(row)==31 for row in W)
assert all(W[i][j]==W[j][i]>0 for i in range(31) for j in range(31))
# Pair floor by positive row certificate. Coulomb already includes d(x)/2.
mu=F(-8557733,10**6)
rows=[]
for i in range(31):
 for j in range(31):
  cost=sum(W[k][j] for k in M[i])+sum(W[i][k] for k in M[j])
  pv=P[i,j]
  rows.append(F(int(pv.p),int(pv.q))-F(cost,W[i][j]))
assert min(rows)>mu
# Fraction-free principal-minor test, restricted by fixing the last coordinate.
def pd(A):
 d=1
 for k in range(len(A)):
  assert A[k][k]>0
  for i in range(k+1,len(A)):
   for j in range(k+1,i+1):
    value=A[i][j]*A[k][k]-A[i][k]*A[k][j]
    assert value%d==0
    A[i][j]=A[j][i]=value//d
  d=A[k][k]
 return True

def spectral_gap(v):
 # L_v - diag(v^2) + v^2(v^2)^T/S is PSD, with constant null vector.
 S=sum(x*x for x in v)
 Q=[[(v[i]*v[j])**2 for j in range(31)] for i in range(31)]
 for i,j in ed:
  b=S*v[i]*v[j]
  Q[i][i]+=b;Q[j][j]+=b;Q[i][j]-=b;Q[j][i]-=b
 for i in range(31):Q[i][i]-=S*v[i]**2
 assert all(sum(row)==0 for row in Q)
 return pd([row[:-1] for row in Q[:-1]])
# Proof controls. All calculations are rational. No physical scale is used.
rho=F(3,8)
kappa=F(1,100)
t=F(2618,10000)
def rank_bound(v):
 assert spectral_gap(v)
 S=sum(x*x for x in v)
 # a[d] counts kinetic lower at 1-cos(chi)=2.
 coeff=[];mx=[F(0)]*31
 for cycle,inds in zip(C,nodes):
  assert len(inds)==len(cycle)==4
  assert all(sum(i in e for e in cycle)==2 for i in inds)
  resistance=sum(F(ov[i,j],v[i]*v[j]) for i,j in cycle)
  a=4*(1-rho)/(resistance*sum(v[i]**2 for i in inds))
  # Uniform downward truncation for compact exact sums.
  a=F((a*10**9)//1,10**9)
  assert a>0
  coeff.append(a)
  for i in inds:mx[i]+=a
 worst=F(0)
 for k in range(49):
  base=rho+kappa*(48-k)-t
  assert base>0
  h=[F(v[i]**2,S)/(base+mx[i]) for i in range(31)]
  scores=[a*sum(h[i] for i in inds) for a,inds in zip(coeff,nodes)]
  lower=sum(sorted(scores)[:k],F(0))
  test=rho*(1-lower)/base
  assert test<1
  worst=max(worst,test)
 return worst
worst=max(rank_bound(v) for v in W)
floor=2*mu+4*t
def short(x):return str((x*10**9)//1)
print(json.dumps(dict(grounded_nodes=78,sites=N,internal_diamonds_per_window=len(C),slot_slices=len(W),
 pair_checks=len(rows),floor_checks=len(W)*49,positive_pivots=30*31,base_per_pair=str(mu),
 base_margin_floor_in_billionths=short(min(rows)-mu),rho=str(rho),kappa=str(kappa),
 shift_per_slot=str(t),rank_slack_floor_in_billionths=short(1-worst),
 bound=str(floor),bound_decimal=format(float(floor),'.6f'),physical_promotion=0),indent=2,sort_keys=True))
