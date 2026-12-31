"""Post-panel ambiguity analysis. Exact, independent of floating point."""
import json,sympy as s
from pathlib import Path
from itertools import combinations
ROOT=Path(__file__).resolve().parent
def adjacency(k):
    mat=s.zeros(4)
    for b,(i,j) in enumerate(combinations(range(4),2)):
        if k & (1<<b):mat[j,i]=mat[i,j]=1
    return mat
def alias(D,g,q,G):
    # All nonzero diagonal scalings satisfying another graph's wave equation.
    Z=s.Matrix.hstack(*(D[g]**i*s.Matrix(q) for i in range(5)))
    same=[];prop=[]
    for b in G:
        if b==g:continue
        if D[b]*Z[:,:4]==Z[:,1:]:
            same.append(b);continue
        T=s.Matrix.vstack(*(D[b]*s.diag(*Z[:,i])-s.diag(*Z[:,i+1]) for i in range(4)))
        N=T.nullspace()
        if all(any(v[j] for v in N) for j in range(4)):
            # A vector of polynomials of degree < dim(nullspace) has only finitely many exceptional integers.
            for t in range(1,4*len(N)+1):
                w=sum((v*t**i for i,v in enumerate(N)),s.zeros(4,1))
                if all(w):break
            assert all(w) and T*w==s.zeros(16,1)
            prop.append([b,[str(u) for u in w]])
    if same:return ['same',same[0]]
    if prop:return ['scaled',*prop[0]]
    return ['other']
def analyze():
    R=json.loads((ROOT/'timing.json').read_text())
    G=R['graph_order'];D={k:adjacency(k) for k in G}
    out={}
    for g in G:
        for j,x in enumerate(R['preparations']):
            b=int(R['outcomes']['256']['remaining_hex'][str(g)][j*10:j*10+10],16)
            opts=[k for t,k in enumerate(G) if b & (1<<t)]
            assert g in opts
            if len(opts)>1:out[f'{g}-{j}']=alias(D,g,x,opts)
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    print(json.dumps(analyze(),separators=(',',':')))
