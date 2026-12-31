"""Full nine-cell verification by exact modular arithmetic with a height bound.

Requires Python, NumPy, SciPy and SymPy. Allow 1 GiB of RAM. All moduli are
arithmetic controls. No modular parameter enters a carrier law.
"""
if not __debug__: raise SystemExit("Run without -O")
import sympy as sp
from itertools import combinations
import json
import numpy as np
from scipy.sparse import coo_matrix


def check_mod(p, denominator, expected):
    n = 9
    sites = sorted({s for a in range(n) for k in range(1, 5)
                    for s in combinations(range(a, a + 4), k)},
                   key=lambda x: (len(x), x))
    m = len(sites)
    L = np.array([x[-1] < 6 for x in sites])
    R = np.array([x[0] >= n - 3 for x in sites])
    b = int(L.sum())
    assert m == 79 and b == R.sum() == 31
    I = np.eye(m, dtype=np.int64)
    h = np.zeros_like(I)
    for f, t in enumerate(sites):
        if len(t) == 1:
            continue
        for j in range(len(t)):
            i = sites.index(t[:j] + t[j+1:])
            h[i, f] = h[f, i] = -(-1)**j
    lap = np.diag(abs(h).sum(1)) - abs(h)

    # Grounded inverse modulo p, checked directly.
    a = np.hstack((lap[:-1, :-1], I[:-1, :-1])) % p
    for i in range(m - 1):
        j = i + np.flatnonzero(a[i:, i])[0]
        a[[i, j]] = a[[j, i]]
        a[i] = a[i] * pow(int(a[i, i]), -1, p) % p
        c = a[:, i].copy()
        c[i] = 0
        a = (a - c[:, None] * a[i][None, :]) % p
    G = np.zeros_like(lap)
    G[:-1, :-1] = a[:, m-1:]
    assert ((G @ lap)[:-1, :-1] % p == I[:-1, :-1]).all()

    # An input x with norm squared b^4. T maps sites to pair occupations.
    u, v = np.triu_indices(m, 1)
    d = len(u)
    A = (L[u] & R[v]).astype(np.int64) - (R[u] & L[v]).astype(np.int64)
    T = I[u] + I[v]
    x = np.outer(A, A)
    IX = np.zeros_like(I)
    IX[u, v] = IX[v, u] = np.arange(d)
    rows, cols, data = [], [], []
    for k, (i, j) in enumerate(zip(u, v)):
        for c in np.flatnonzero(h[:, i]):
            if c != j:
                rows.append(IX[c, j])
                cols.append(k)
                data.append(h[c, i] * (1 if c < j else -1))
        for c in np.flatnonzero(h[:, j]):
            if c != i:
                rows.append(IX[i, c])
                cols.append(k)
                data.append(h[c, j] * (1 if i < c else -1))
    K = coo_matrix((data, (rows, cols)), shape=(d, d)).tocsr()
    assert (K != K.T).nnz == 0

    def kinetic(Y):
        # All inputs are symmetric by charge exchange.
        assert np.array_equal(Y, Y.T)
        y = K @ Y
        return y + y.T

    def charge_cov(Y):
        # Exchange gives zero mean charge. For a symmetric weight Y the
        # two equal-sign terms coincide, as do the two opposite-sign terms.
        assert np.array_equal(Y, Y.T)
        r = T[:, L].T @ (Y.sum(1)[:, None] * T[:, R])
        return 2 * (r - T[:, L].T @ (Y @ T[:, R])) % p

    # Use the same full wedge matrices in both runs. Every accumulated
    # probability-weighted sum has at most d^2 residues, safely within int64.
    def test(V):
        w = (kinetic(x) + V * x) % p
        w2 = (kinetic(w) + V * w) % p
        leak = np.sum(w[x == 0]**2 % p) % p
        assert leak == 44 * b**3 % p
        Y = 2 * (w*w - x*w2) % p
        assert Y.sum() % p == 0
        return charge_cov(Y)

    assert not test(0).any()
    # Pair-pair Coulomb cross terms, then half the quadratic charge form.
    V = G[u[:, None], u] + G[v[:, None], v] + G[u[:, None], v] + G[v[:, None], u]
    z = V.diagonal().copy()
    V = ((z[:, None] + z[None, :]) * ((p + 1)//2) - V) % p
    c = test(V)
    # Matched intervention removes only cross-window energy on the original
    # sector. Build the self terms directly from the four occupied sites.
    at = np.flatnonzero(A)
    plus_l = np.where(L[u[at]],u[at],v[at])
    plus_r = np.where(R[u[at]],u[at],v[at])
    def self_energy(i):
        diag = G[i,i]
        return ((diag[:,None]+diag[None,:])*((p+1)//2)-G[i[:,None],i]) % p
    V[np.ix_(at,at)] = (self_energy(plus_l)+self_energy(plus_r)) % p
    assert not test(V).any()

    def H(window):
        h0 = h[window][:, window]
        return h0 - np.diag(h0.sum(1))

    P = b * np.eye(b, dtype=np.int64) - 1
    F = P @ G[L][:, R] @ P % p
    pred = -8 * (H(L) @ F + F @ H(R)) % p
    target=np.array(expected.applyfunc(lambda t:int(t)%p).tolist(),dtype=np.int64)
    assert np.array_equal(c,pred) and np.array_equal((denominator%p)*c%p,target)
    return int(c[0,0])


def check():
    # Separate exact rational target. Clear a common denominator of the
    # grounded inverse. The wall-free probability acceleration is affine in
    # the diagonal energy, so its doubled half has this same denominator.
    sites=sorted({s for i in range(9) for k in range(1,5)
                  for s in combinations(range(i,i+4),k)},key=lambda x:(len(x),x))
    N=len(sites)
    L=[i for i,s in enumerate(sites) if max(s)<6]
    R=[i for i,s in enumerate(sites) if min(s)>=6]
    b=len(L)
    lap=sp.zeros(N); signed=sp.zeros(N)
    for i,f in enumerate(sites):
        if len(f)==1: continue
        for j in range(len(f)):
            k=sites.index(f[:j]+f[j+1:])
            for B,sign in ((lap,1),(signed,(-1)**j)):
                B[i,k]=B[k,i]=-sign
                B[i,i]+=sign
                B[k,k]+=sign
    assert max(lap.diagonal())==6
    A=lap[:-1,:-1].inv(method='DM')
    den=int(sp.ilcm(*(v.q for v in A)))
    G=sp.zeros(N); G[:-1,:-1]=den*A
    assert lap[:-1,:-1]*G[:-1,:-1]==den*sp.eye(N-1)
    P=b*sp.eye(b)-sp.ones(b)
    W=P*G[L,R]*P
    def H(S):
        h=signed[S,S]
        return h-sp.diag(*list(h*sp.ones(b,1)))
    expected=-8*(H(L)*W+W*H(R))
    assert sp.polys.matrices.DomainMatrix.from_Matrix(expected).rank()==12
    # Row-sum bound for T and potential bound from two path dipoles.
    dim=(N*(N-1)//2)**2
    t=4*6; v=2*(N-1)
    direct=2*dim*den*(2*t*t+2*t*v)
    bound=direct+int(max(abs(x) for x in expected))
    assert bound>44*b**3*den
    # Strictly below 2**24. Products and sums are reduced between stages.
    # Largest dense unreduced reduction of Y counts at most 2*dim residues.
    assert max(8*(2**24)**2,4*dim*2**24,2**24*b**4)<2**63
    det=int(lap[:-1,:-1].det(method="domain-ge"))
    q=2**24; prod=1; tests=[]
    while prod<=bound:
        q=int(sp.prevprime(q))
        if den%q==0 or det%q==0:
            continue
        residue=check_mod(q,den,expected)
        tests.append([q,residue]); prod*=q
    return dict(cells=9,sites=N,wedge_dimension=dim,initial_support=b**4,window_size=b,
                scaled_denominator=str(den),difference_bound=str(bound),prime_product=str(prod),
                primes_and_b4_Cpp00=tests,entries_exactly_matched=b*b,free_zero=True,
                self_only_in_start_sector_zero=True,escape_coefficient="44/31")
if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))
