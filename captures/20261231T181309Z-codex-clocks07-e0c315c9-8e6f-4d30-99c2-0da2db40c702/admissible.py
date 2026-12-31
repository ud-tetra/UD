"""Post-panel geometry check. Exhaust all four-cell face graphs and certify the remaining ties."""
from pathlib import Path
from itertools import combinations,permutations,product
from collections import Counter
import numpy as np
import json
from aliases import alias,adjacency
ROOT=Path(__file__).resolve().parent
def carrier(tops):
    faces={}
    for i,t in enumerate(tops):
        for k in range(4):
            a=faces.setdefault(t[:k]+t[k+1:],[])
            a.append((i,(-1)**k))
            if len(a)>2:return
    D=np.zeros((len(faces),4),dtype=int)
    for row,terms in enumerate(faces.values()):
        for i,b in terms:D[row,i]=b
    H=D.T@D
    A=abs(H)-4*np.eye(4,dtype=int)
    if not np.all(np.linalg.matrix_power(np.eye(4,dtype=int)+A,3)):return
    for s in product((-1,1),repeat=3):
        t=np.array((1,)+s)
        if np.array_equal(t[:,None]*H*t,4*np.eye(4,dtype=int)-A):return A
def enumerate_graphs():
    seen={};n=0
    for tops in combinations(combinations(range(7),4),4):
        n+=1
        A=carrier(tops)
        if A is None:continue
        for p in permutations(range(4)):
            k=sum(int(A[i,j])<<b for b,(i,j) in enumerate(combinations(p,2)))
            if k not in seen:seen[k]=[''.join(map(str,tops[i])) for i in p]
    assert n==52360 and len(seen)==32
    return seen
def main():
    r=json.loads((ROOT/'timing.json').read_text())
    fixes=json.loads((ROOT/'refine.json').read_text())
    seen=enumerate_graphs()
    G=r['graph_order'];P=sorted(seen)
    assert P==[g for g in G if g.bit_count()!=5]
    D={k:adjacency(k) for k in P}
    extra={};stats={};ties={}
    for w,m in r['outcomes'].items():
        score=Counter()
        for g in P:
            for j,x in enumerate(r['preparations']):
                key=f'{g}-{j}'
                k=int(m['remaining_hex'][str(g)][j*10:j*10+10],16)
                opts=[v for i,v in enumerate(G) if k>>i&1 and v in P]
                assert g in opts
                if len(opts)==1:score['matrix_unique']+=1;continue
                if w=='64':score['abstain']+=1;continue
                e=alias(D,g,x,opts)
                if e[0]=='other':
                    fix,=[v for v in fixes if v['truth']==g and v['initial']==x]
                    keep=[a for a in fix['remaining'] if a in P]
                    assert g in keep
                    if len(keep)==1:
                        extra[key]=fix['rejected_by_cell_and_dimension']
                        score['extra_unique']+=1
                        continue
                    assert x==[1,1,1,1] and g==63 and 45 in keep
                    e=['extra_ticks',45] # Exact K4 vs ring inclusion, as shown in the paper.
                ties[key]=e;score[e[0]]+=1
        assert sum(score.values())==1280
        stats[w]=dict(score)
    # Non-isomorphic tetrahedral carriers can give the same adjacency.
    left=[(0,1,2,3),(1,2,3,4),(2,3,4,5),(3,4,5,6)]
    right=left[:-1]+[(0,3,4,5)]
    assert np.array_equal(carrier(left),carrier(right)) and carrier(left) is not None
    return dict(tetrahedra=seen,by_bin=stats,extra=list(extra),ties=ties)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    print(json.dumps(main(),separators=(',',':')))
