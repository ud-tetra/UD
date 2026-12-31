"""Additional controls using polynomial algebra, matrix products and negative inputs."""
import sys
sys.dont_write_bytecode=True
from copy import deepcopy
import sympy as s
import audit,transfer
from unittest.mock import patch

def must_fail(f,*args):
    try:f(*args)
    except (AssertionError,ValueError):return
    raise AssertionError('negative control was accepted')

def test():
    if not __debug__:raise RuntimeError('Assertions required')
    book=audit.load('results.json');L,_=audit.recover()
    rows=audit.raw(book,L)
    bad=deepcopy(book);bad['cell600']['compatible']=[911,1200]
    must_fail(audit.raw,bad,L)
    bad=deepcopy(book);bad['cell600']['compatible']=[19,25]
    # The value gate alone cannot detect loss of the whole. The independent
    # stored raw-pair test does, even though cross products still agree.
    assert audit.raw(bad,L)['Q37']['integer_cross_products']==[475,475]
    assert audit.raw(bad,L)['Q37']['raw']!=rows['Q37']['raw']==[912,1200]
    assert rows['Q59']['raw']==[0,1440]
    old=audit.read('rules.tsv')
    with patch.object(audit,'read',return_value=old+'\n'+old.splitlines()[0]):must_fail(audit.treatments,L)
    with patch.object(audit,'read',return_value='\n'.join(old.splitlines()[1:])):must_fail(audit.treatments,L)
    must_fail(transfer.exterior,[(0,1,3,5),(0,1,3,5)])
    # A dense signed face operator built independently by insertion tests.
    # The two geometries have the same 6 base counts.
    from itertools import combinations as choose
    q=book['sample'];ext=transfer.cone(15)
    for name,extra,expected in [('full',ext,0),('moved',ext[:-1]+[transfer.bases[-1]+(20,)],6)]:
        cells=transfer.core+extra; n=len(cells)
        faces=sorted({f for c in cells for f in choose(c,3)})
        D=s.MutableSparseMatrix(len(faces),n,{})
        for i,f in enumerate(faces):
            for j,t in enumerate(cells):
                if set(f)<=set(t):
                    k,=set(t)-set(f)
                    D[i,j]=(-1)**sum(x<k for x in f)
        U=s.Matrix(list(transfer.U0)+[0]*(n-5));V=s.Matrix(list(transfer.V0)+[0]*(n-5))
        Y=D*U; assert Y==D*V
        residual=D*(D.T*Y)-20*Y
        assert residual.dot(residual)==expected
        # Independent moment identity V^T H^j U = Y^T L^(j−1)Y − pq·5^(j−1).
        y=Y
        for j in range(1,q['K']+1):
            assert (Y.dot(y)-6*5**(j-1))==q[name+'_moments'][j]
            y=D*(D.T*y)
        assert Y.dot(D*(D.T*Y))==20*6
    print('PASS   altered numerator, lost whole, denominator of a zero count, duplicate and missing IDs, repeated tetrahedron')
    print('PASS   both signed face-operator residuals, all 36 nonconstant moment checks')
if __name__=='__main__':test()
