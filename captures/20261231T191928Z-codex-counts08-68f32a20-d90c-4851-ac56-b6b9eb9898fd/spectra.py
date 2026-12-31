"""Exact integer incidence spectra, transfer weights and clock tests."""
import sympy as s
from itertools import combinations,product
from collections import Counter
from transfer import column,core,apply,dot,add,scale

def boundary(tops):
    layers=[sorted({f for t in tops for f in combinations(t,i)}) for i in range(1,5)]
    chain=sum(layers,[])
    index={f:i for i,f in enumerate(chain)}
    D=s.zeros(len(chain))
    for j,t in enumerate(chain):
        if len(t)>1:
            for f,v in column(t):D[index[f],j]=v
    assert D*D==s.zeros(len(chain))
    return layers,D

def full():
    x=s.Symbol('x')
    result={}
    for name,top,want in [('K4',core[:1],{4:7}),('A',core[:2],{3:4,5:7}),
                           ('B',core[:3],{2:2,5:11}),('C',core[2:],{2:2,5:11})]:
        layers,D=boundary(top)
        n=D.rows;K=D-D.T; L=D.T*D+D*D.T
        assert L==-K*K
        # Read the characteristic polynomial first. Independently check
        # integer nullities on every grade, including the non-oscillating line.
        char=K.charpoly(x).as_expr()
        factors=s.factor_list(char,x)[1]
        assert s.expand(char-x*s.prod((x*x+a)**k for a,k in want.items()))==0
        rows=[];i=0
        for layer in layers:
            j=i+len(layer)
            G=L[i:j,i:j]
            assert G.is_symmetric()
            row={a:len(layer)-(G-a*s.eye(G.rows)).rank() for a in [0]+sorted(want)}
            assert sum(row.values())==len(layer)
            rows.append(row)
            i=j
        assert sum(r[0] for r in rows)==1
        for a in want: assert sum(r[a] for r in rows)==2*want[a]
        # Test the Q171-173 signed flow convention at every individual pair.
        # chi from a singleton lower/upper simplex or both exhausts cut patterns.
        lo=n-len(top)-len(layers[2]);hi=n-len(top)
        for f in range(lo,hi):
            for t in range(hi,n):
                if not D[f,t]:continue
                for gate,r,h in product((0,1),repeat=3):
                    # 2*c_f*c_t factored, A = D - D.T
                    assert gate*(h*K[t,f]+r*K[f,t])==(h-r)*gate*(-D[f,t])
        # Equal-star partition for every stock and every pair current,
        # using the product denominator to avoid cancelling any weight.
        degrees=[sum(set(z)<=set(t) for t in top) for z in sum(layers,[])]
        for a,b in D.todok():
            assert sum(int(set(sum(layers,[])[b])<=set(t))*degrees[a]
                       -int(set(sum(layers,[])[a])<=set(t))*degrees[b] for t in top)==0
        result[name]=dict(f_vector=list(map(len,layers)),grade_nullities=rows,
            characteristic=str(s.factor(char)),pairs_per_squared_frequency=want,
            top_M=L[hi:,hi:].tolist(),boundary_matrix_D=D.tolist())
    return result

def path():
    # A sliding four-vertex window leaves all exterior faces in the boundary.
    cells=[tuple(range(a,a+4)) for a in range(4)]
    _,D=boundary(cells); T=D[:,-4:]
    M=T.T*T
    assert M==s.Matrix(4,4,lambda i,j:4 if i==j else -int(abs(i-j)==1))
    x=s.Symbol('x')
    blocks={}
    for e in (1,-1):
        B=s.Matrix([[1,0],[0,1],[0,e],[e,0]])
        F=s.Matrix([[4,-1],[-1,4-e]])
        tr=4+(4-e); det=4*(4-e)-(-1)*(-1)
        assert M*B==B*F and B.T*B==2*s.eye(2)
        assert F.charpoly(x).as_expr()==x*x-tr*x+det
        p=lambda k:k*k-tr*k+det
        lo=2 if e==1 else 3
        assert p(lo)>0>p(lo+1) and p(lo+2)<0<p(lo+3)
        blocks['even' if e==1 else 'odd']=dict(raw_trace=[4,4-e],determinant=det,
                  discriminant_terms=[tr*tr,-4*det],branch_intervals=[[lo,lo+1],[lo+2,lo+3]])
    assert M.charpoly(x).as_expr().expand()==s.expand((x*x-7*x+11)*(x*x-9*x+19))
    init=s.Matrix([3,3,1,-1])
    determinants=[]
    for col in [init]+[s.eye(4)[:,i] for i in range(4)]:
        determinants.append(s.Matrix.hstack(*(M**k*col for k in range(4))).det())
    assert determinants==[-16,1,1,1,1]
    assert (M**2)[0,2]==1 and (M**3)[0,3]==-1
    square=s.Matrix([[4,-1,0,-1],[-1,4,-1,0],[0,-1,4,-1],[-1,0,-1,4]])
    assert (square**2)[0,2]==2
    # Triangular prism witness for the factor-two reversal ambiguity.
    cells=[tuple(sorted((i,j,k,k+1))) for i,j in [(0,1),(1,2),(2,0)] for k in [3,4]]
    layers,D=boundary(cells);D=D[:,-6:][:,[layers[3].index(k) for k in cells]]*s.diag(1,1,1,1,-1,-1)
    e=s.ones(6,1);z=s.Matrix([1,1,-1,-1,0,0])
    assert D.T*D*e==e and D.T*D*z==4*z
    return dict(M=M.tolist(),blocks=blocks,observability=determinants,prism=[1,4],
        unsigned_lag_d2=[[m*m,2*4**2*s.factorial(2)**2] for m in (1,2)],
        unsigned_lag_d3=[1,2*4**2*s.factorial(4)**2])

def split():
    # All nontrivial ordered bipartitions, with orientation signs generated,
    # then the threshold construction with 15 distinct exterior apices.
    cases=Counter()
    base=dict(column(tuple(range(5))))
    w=tuple(-base[t] for t in core)
    for mask in range(1,31):
        U=tuple(h*((mask>>i)&1) for i,h in enumerate(w))
        V=add(U,w,-1)
        p=dot(U,U);q=dot(V,V);assert p+q==5 and dot(U,V)==0
        D0=[column(t) for t in core]; Y=apply(D0,U)
        assert Y==apply(D0,V) and len(Y)==p*q and set(map(abs,Y.values()))=={1}
        for A,v,n in ((U,q,p),(V,p,q)):
            I=[i for i,a in enumerate(A) if a]
            # In coherently oriented coordinates each restriction has row sum v.
            diag=s.diag(*(A[i] for i in I))
            T=boundary([core[i] for i in I])[1][:,-n:]*diag
            assert T.T*T==5*s.eye(n)-s.ones(n) and (T.T*T)*s.ones(n,1)==v*s.ones(n,1)
        for m in (1,15):
            cells=core+[f+(a,) for a in range(5,5+m) for f in sorted(Y)]
            cols=[column(f) for f in cells]
            pad=(0,)*(p*q*m)
            u=U+pad;v=V+pad;w0=w+pad
            def H(t):
                ff=apply(cols,t)
                return add(tuple(sum(b*ff.get(i,0) for i,b in col) for col in cols),w0,dot(w0,t))
            X5=add(scale(q,u),v,p)
            assert H(w0)==scale(5,w0) and H(H(X5))==scale(5+m,H(X5))
            assert dot(X5,X5)==p*q*5
            assert dot(H(u),H(v))==m*p*q
            if m==15:
                # The zero and 20 subspaces return, the 5 subspace flips.
                assert add(X5,w0,-p)==add(scale(q-p,u),v,2*p)
                assert add(X5,w0,q)==add(scale(2*q,u),v,p-q)
                assert q*(2*p)**2+p*(q-p)**2==p*(p+q)**2
        cases[p,q]+=1
    return [dict(p=p,q=q,labeled_splits=v,boundary=p*q,threshold=15*p*q,
            clock_square_pi2=[p*q,p],receiver_bound=[q*(2*p)**2,p*(p+q)**2])
            for (p,q),v in sorted(cases.items())]

def check():return dict(chains=full(),clock=path(),partitions=split())
if __name__=='__main__':print(check()['partitions'])
