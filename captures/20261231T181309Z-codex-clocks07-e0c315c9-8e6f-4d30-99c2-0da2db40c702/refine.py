"""Exploratory test after reading the 16 remaining cases. No edits to the original panel."""
from pathlib import Path
from functools import lru_cache
import json
import sympy as sp
from timing import rows,graph,SAFE,UNIT,GRAPHS,report
ROOT=Path(__file__).resolve().parent

@lru_cache(None)
def basis(mask,i):
    A=sp.Matrix(graph(mask))
    K=sp.Matrix.hstack(*(A**k*sp.eye(4)[:,i] for k in range(4)))
    W=K[:,list(K.rref()[1])]
    return sp.diag(W,W)

def check():
    R=json.loads((ROOT/'timing.json').read_text())
    Z=json.loads((ROOT/'aliases.json').read_text())
    data={g:rows(g) for g in GRAPHS}
    threshold=3*UNIT//512+SAFE
    results=[]
    for key,kind in Z.items():
        if kind[0]!='other':continue
        true,j=map(int,key.split('-'))
        x=R['preparations'][j]
        G=R['outcomes']['256']['remaining_hex'][str(true)]
        b=int(G[10*j:10*j+10],16)
        ev=report(data[true],x,256)
        ids=[g for i,g in enumerate(GRAPHS) if (b>>i)&1]
        rejected={};keep=[]
        for g in ids:
            for i in range(4):
                ts=[2*k+1 for k,v in ev if v==i]
                B=basis(g,i)
                if len(ts)<B.cols:continue
                T=sp.Matrix(data[g][ts,i,:])
                H=B.T*(T.T*T-len(ts)*threshold**2*sp.eye(8))*B
                if all(H[:r,:r].det()>0 for r in range(1,H.rows+1)):
                    rejected[g]=[i,B.cols];break
            else:keep.append(g)
        assert true in keep
        results.append(dict(truth=true,initial=x,remaining=keep,rejected_by_cell_and_dimension=rejected))
    assert sp.Matrix(graph(45))*sp.Matrix([1,1,-1,-1])==sp.zeros(4,1)
    assert sp.Matrix(graph(63))*sp.ones(4,1)==3*sp.ones(4,1)
    return results
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    print(json.dumps(check(),separators=(',',':')))
