"""Lower certificate for unrestricted nine-cell fixed signed links, UD #629 §§2,5.

The candidate generator uses floating point only to choose an integer Y. The
verifier requires no solver accuracy or convergence hypothesis. Every successful
run establishes the same strict inequality even if the witness differs.
Run with Python 3, NumPy, SciPy and SymPy, allowing about 2 GiB of RAM.
"""
if not __debug__:
    raise SystemExit("Run without -O")
import json, hashlib
from pathlib import Path
from itertools import combinations
from math import comb
import numpy as np
import sympy as sy
from scipy import sparse

# After-exposure separator, search and proof grid choices. No model constants.
P, Q = -2750, 256
D, S, Y_SCALE = 2**28, 2*2**28, 2**22
LIMIT = 2**63


def magnitude(A):
    # Convert before abs, including the most negative int64.
    return max(abs(int(A.min())), abs(int(A.max())))


def graph(search=False):
    X = sorted({s for a in range(9) for k in range(1,5)
                for s in combinations(range(a,a+4),k)}, key=lambda s:(len(s),s))
    N = len(X)
    assert N == 79
    h = np.zeros((N,N), dtype=np.int64)
    for i,t in enumerate(X):
        if len(t)>1:
            for j in range(len(t)):
                u = X.index(t[:j]+t[j+1:])
                h[i,u] = h[u,i] = -(-1)**j
    # Degrees and Laplacian entries bounded by N, entries of h are 0,+1,-1.
    L = np.diag(abs(h).sum(axis=1))-abs(h)
    assert int(L.diagonal().max())==6
    M = sy.Matrix(L[:-1,:-1].tolist())
    det = int(M.det(method='domain-ge'))
    assert det>0
    # Exact solver canonicalization only. Recover the entire adjugate
    # from det before using any entry. M*adj=det*I determines it uniquely.
    adj = det*M.inv(method='DM')
    assert all(v.is_Integer for v in adj)
    assert M*adj==det*sy.eye(N-1) and adj==adj.T
    B = np.zeros_like(L)
    G = np.zeros((N,N))
    for i in range(N-1):
        for j in range(N-1):
            a = int(adj[i,j])
            k = (D*a)//det
            assert abs(k)<LIMIT and k*det<=D*a<(k+1)*det
            B[i,j] = k
            if search: G[i,j] = a/det                  # search only
    return h,G,B,det


def pair_hop(h):
    # Basis u<v for each sign. Moving across the other particle negates a hop.
    N = len(h)
    u,v = np.triu_indices(N,1)
    m = len(u)
    assert m==comb(N,2)==3081
    ix = np.zeros_like(h)
    ix[u,v] = ix[v,u] = np.arange(m)
    row, col, val = [], [], []
    for k,(i,j) in enumerate(zip(u,v)):
        for c in np.flatnonzero(h[:,i]):
            if c!=j:
                row.append(ix[c,j]); col.append(k)
                val.append(h[c,i]*(1 if c<j else -1))
        for c in np.flatnonzero(h[:,j]):
            if c!=i:
                row.append(ix[i,c]); col.append(k)
                val.append(h[c,j]*(1 if i<c else -1))
    K = sparse.coo_matrix((val,(row,col)),shape=(m,m),dtype=np.int64).tocsr()
    assert K.nnz==len(val) and magnitude(K.data)==1 and (K!=K.T).nnz==0
    assert max(np.diff(K.indptr))<=2*6
    return u,v,K


def charge_square(u,v,B):
    # R_ab is the sum of four entries for two positive site sets.
    # q^T B q = R_aa + R_bb - 2 R_ab. The doubled cross matches both orders.
    R = B[u[:,None],u]+B[v[:,None],v]+B[u[:,None],v]+B[v[:,None],u]
    z = R.diagonal().copy()
    return z[:,None]+z[None,:]-2*R


def candidate(u,v,K,G):
    # Binary64 search for (H-P/Q)W=I, by CG in the real symmetric subspace.
    # CG success is unnecessary for soundness. A failed search is inconclusive.
    V = charge_square(u,v,G)/2-P/Q
    K = K.astype(np.float64)
    W = np.zeros_like(V)
    R = np.eye(len(u))
    T = R.copy()
    r = np.vdot(R,R)
    for _ in range(200):
        F = K@T
        F = (F+F.T)+V*T
        a = r/np.vdot(T,F)
        W += a*T
        R -= a*F
        t = np.vdot(R,R)
        if t*16**2 < 1:
            break
        T = R+(t/r)*T
        r = t
    # Convert to an integer Gram witness. Bound before converting.
    Y = np.rint(np.linalg.cholesky(W)*Y_SCALE)
    assert np.isfinite(Y).all() and np.max(abs(Y))<2**25
    return Y.astype(np.int64)


def certify(u,v,K,B,Y):
    m = len(u)
    assert Y.dtype==np.int64 and Y.shape==(m,m)
    # 1. Positive definite W. Each intermediate dot product bounded absolutely.
    assert m*magnitude(Y)**2+1 < LIMIT
    W = Y@Y.T
    W += np.eye(m,dtype=np.int64)
    assert np.array_equal(W,W.T)
    w = magnitude(W)
    # 2. Integer potential center at scale S=2D, including separator.
    # The floor per Green entry loses less than one unit on the D grid.
    assert S%Q==0 and D>0 and Q>0
    shift = -P*(S//Q)
    assert 16*magnitude(B)+abs(shift)<LIMIT
    U = charge_square(u,v,B)+shift
    b = magnitude(U)
    # 3. Avoid a wide product by splitting W = S*hi+lo, 0<=lo<S.
    # floor(U W/S)=U hi+floor(U lo/S), even for negative entries.
    hi_max = (w+S-1)//S
    assert b*(S-1)<LIMIT and b*(hi_max+1)<LIMIT
    assert 2*(2*6)*w + b*(hi_max+1)<LIMIT
    hi,lo = np.divmod(W,S)
    T = K@W
    A = (T+T.T)+(U*hi+(U*lo)//S)
    assert A.dtype==np.int64 and np.array_equal(A,A.T)
    # 4. ||q||_1<=4. Each true image entry differs from A by <=err.
    assert 16*w+S-1<LIMIT
    err = 1+(16*np.abs(W)+(S-1))//S
    # Strict row dominance with positive diagonal implies positive definiteness.
    a,e = magnitude(A),magnitude(err)
    assert 2*a+m*(a+e)<LIMIT
    margins = 2*A.diagonal()-np.sum(np.abs(A)+err,axis=1)
    assert np.all(margins>0)
    # Rejection control. The same test gives no proof from an identity witness.
    assert min(shift//S-2*np.diff(K.indptr))<0
    return int(margins.min()), W, T+T.T


def primary(W,T,det):
    """Direct integer contraction, different pin and no potential enclosure."""
    from pair_and_cuts import graph as second_graph
    _, H, L, _ = second_graph(9)
    d = int(sy.Matrix(L[1:,1:]).det(method='domain-ge'))
    assert d == det
    M = sy.Matrix(L[1:,1:])
    C = d*M.inv(method='DM')
    assert M*C == d*sy.eye(len(H)-1) and all(x.is_Integer for x in C)
    C = sy.diag(sy.zeros(1),C)
    R = [[int(C[i,i]+C[j,j]-C[i,j]-C[j,i]) for j in range(len(H))]
         for i in range(len(H))]
    pairs=list(combinations(range(len(H)),2))
    # Independent one-sign kinetic coordinates by ordered alternating incidence.
    # Expand h action against a wedge of pair labels. Only single replacements survive.
    ix={p:i for i,p in enumerate(pairs)}
    block=np.zeros_like(W)
    for a,(i,j) in enumerate(pairs):
        for k in np.flatnonzero(H[i]):
            if k!=j:
                block[a]+=int(H[i,k])*(1 if k<j else -1)*W[ix[tuple(sorted((k,j)))]]
        for k in np.flatnonzero(H[j]):
            if k!=i:
                block[a]+=int(H[j,k])*(1 if i<k else -1)*W[ix[tuple(sorted((k,i)))]]
    assert np.array_equal(block+block.T,T)
    del block
    # For p=(i,j) and r=(k,l), sum opposite-sign resistances and
    # subtract same-sign resistances. This equals d q^T G q.
    den=2*d*Q
    rows=[0]*len(pairs)
    for a,(i,j) in enumerate(pairs):
        ri,rj=R[i],R[j]
        wr,tr=W[a].tolist(),T[a].tolist()
        rows[a]+=den*tr[a]-2*d*P*wr[a]
        for b in range(a+1,len(pairs)):
            k,l=pairs[b]
            raw=ri[k]+ri[l]+rj[k]+rj[l]-ri[j]-R[k][l]
            assert raw>=0
            z=abs(den*tr[b]+(Q*raw-2*d*P)*wr[b])
            rows[a]-=z
            rows[b]-=z
    assert min(rows)>0
    return [str(min(rows)),str(den)],rows.index(min(rows))


def check(make=None,source=None):
    h,G,B,det=graph(search=source is None)
    u,v,K=pair_hop(h)
    m=len(u)
    if source is None:
        Y=candidate(u,v,K,G)
        assert not np.triu(Y,1).any()
        data=Y[np.tril_indices(m)].astype('<i4').tobytes()
        if make is not None:
            with Path(make).open('xb') as out:
                out.write(data)
    else:
        data=Path(source).read_bytes()
        assert len(data)==4*m*(m+1)//2
        Y=np.zeros((m,m),dtype=np.int64)
        Y[np.tril_indices(m)]=np.frombuffer(data,dtype='<i4')
    margin,W,T=certify(u,v,K,B,Y)
    raw_margin,row=primary(W,T,det)
    return dict(sites=len(h),rows=len(u),configurations=len(u)**2,
                witness_sha256=hashlib.sha256(data).hexdigest(),
                green_pin_determinant=str(det),green_floor_grid=str(D),
                shift_raw=[str(P),str(Q)],gram_scale=str(Y_SCALE),
                enclosed_minimum_integer_row_margin=str(margin),
                direct_minimum_raw=raw_margin,direct_argmin_zero_based=row,
                conclusion='E4 > P/Q at fixed signed links',physical_promotion=0)


if __name__=='__main__':
    import argparse
    ap=argparse.ArgumentParser()
    mode=ap.add_mutually_exclusive_group()
    mode.add_argument('--save-new',help='Save a newly searched witness to a fresh path')
    mode.add_argument('--use',help='Verify the supplied integer witness with no search')
    args=ap.parse_args()
    print(json.dumps(check(make=args.save_new,source=args.use),sort_keys=True,indent=2))
