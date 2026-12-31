"""Separate floating-point recheck of all 3,040 timing panels. No interval routines imported."""
import json
from pathlib import Path
import numpy as np
from itertools import combinations
ROOT=Path(__file__).resolve().parent
def checks():
    r=json.loads((ROOT/'timing.json').read_text())
    G=r['graph_order'];starts=np.array(r['preparations']);V=[]
    for g in G:
        M=4*np.eye(4)
        for k,(i,j) in enumerate(combinations(range(4),2)):
            if g & (1<<k):M[i,j]=M[j,i]=-1.
        lam,u=np.linalg.eigh(M)
        V.append((u,np.sqrt(lam)))
    results={}
    for rate in [64,256]:
        p=r['outcomes'][str(rate)];t=np.arange(12*rate+1)/rate
        m=(t[1:]+t[:-1])/2
        B=[];X=[];Y=[]
        for u,w in V:
            def lift(c):return (u*c[:,None,:])@u.T
            X.append(lift(np.cos(t[:,None]*w)))
            Y.append(lift(-w*np.sin(m[:,None]*w)))
            B.append(np.concatenate([lift(np.cos(m[:,None]*w)),lift(np.sin(m[:,None]*w)/w)],axis=2))
        B=np.stack(B);err=2**-20
        changed=0;panel=0;minmargin=10.;counts=[]
        for k,g in enumerate(G):
            for l,x in enumerate(starts):
                y=X[k]@x;v=Y[k]@x
                # Recompute reports in floating point with the same safety allowances.
                amp=np.linalg.norm(x,ord=1)
                cond=(y[:-1]*y[1:]<0)&(np.minimum(abs(y[:-1]),abs(y[1:]))>amp*err)
                times,ids=np.nonzero(cond&(abs(v)>(7/(2*rate)+err)*amp))
                T=B[:,times,ids,:]
                s=np.linalg.svd(T,compute_uv=False)[:,-1]/np.sqrt(len(ids))
                dist=s-(3/(2*rate)+err)
                minmargin=min(minmargin,float(np.min(abs(dist))))
                code=sum(1<<i for i,z in enumerate(dist) if z<=0)
                expected=int(p['remaining_hex'][str(g)][10*l:10*l+10],16)
                changed+=int(expected!=code);panel+=1
                counts.append((g,tuple(np.bincount(ids,minlength=4).tolist())))
        known={}
        for h,s in counts:known.setdefault(s,set()).add(h)
        ct=sum(len(known[s])==1 for h,s in counts)
        results[rate]=dict(records=panel,decision_differences=changed,min_criterion_gap=minmargin,count_only_unique=ct)
        assert ct==p['count_catalog_unique'] and changed==0
    return results
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable checks')
    print(json.dumps(checks(),indent=2))
