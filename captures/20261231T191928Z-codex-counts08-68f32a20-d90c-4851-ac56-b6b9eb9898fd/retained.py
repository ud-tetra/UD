"""Source-bound star register, integer pencils, conditional lattice and W5 tests.
SymPy's exact rational normalization is used only to solve or compare.
Integer numerators, denominators and maps are primary in the accompanying record.
"""
import sympy as s
from itertools import permutations,product,combinations as choose
from transfer import core
from collections import Counter

def outer(v):return v*v.T
def price(A):return (A.T*A).trace()
def diag(A):return s.diag(*A.diagonal())
def star():
    # Candidate isometric identification. No spectral target enters R.
    R=s.Matrix([[1,0,0],[0,-1,0],[0,0,1],[-1,1,-1]])
    G=R.T*R
    N=s.Matrix([[0,0,0],[-1,1,-2],[1,-2,1]])
    v=s.Matrix([-3,-1,1])
    I=s.eye(4);J=s.ones(4);F=s.Matrix.hstack(*(I[:,i]-I[:,j] for i,j in choose(range(4),2)))
    assert R.T*s.ones(4,1)==s.zeros(3,1) and F*F.T==4*I-J
    # Oriented internal flux, closure and orthogonality to all cycle variations.
    P=-F.T*R
    assert F*P==-4*R and all(P.T*c==s.zeros(3,1) for c in F.nullspace())
    phase=4**2*G+2*P.T*P
    assert phase==(4**2+2*4)*G
    # Remove the mean of each local four-node register. Sum all children.
    fine=R.col_join(s.zeros(1,3)).row_join(s.Matrix([1,1,1,1,-4]))
    H=s.zeros(4)
    for i in range(4):
        cell=fine[[j for j in range(5) if j!=i],:]
        H+=cell.T*(4*I-J)*cell
    assert H[:3,:3]==(3*4-1)*G and not any(H[:3,3])
    assert G.det()==4 and N.rank()==2 and N*v==s.zeros(3,1)
    # Documented normalized eigenvectors used solely for a separate inverse check.
    V=s.Matrix.hstack(v,s.Matrix([0,1,1]),s.Matrix([0,-1,1]))
    grams=s.diag(12,2,6)
    assert V.T*G*V==grams and V.det()==-6
    assert V.adjugate().T*grams*V.adjugate()==(-6)**2*G
    x=s.Symbol('x')
    A=N.T*N
    det=(A-9*x*G).det()
    assert s.expand(det-4*(-9*x)*(1-9*x)*(3-9*x))==0
    assert A*V==G*V*s.diag(0,1,3)
    assert (A-9*x*s.eye(3)).det()==s.expand((-9*x)*(1-9*x)*(11-9*x))
    # Check invariance of the spectrum under a metric change in the null line.
    alt=G+outer(G*v)
    assert alt!=G and alt.is_positive_definite
    assert A*V==alt*V*s.diag(0,1,3)
    # Unit dyads of the six tetrahedral edges have Gram sum 2 I on the parent.
    frame=s.Matrix([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])
    assert frame.T*frame==4*s.eye(3)
    assert frame.T*F*F.T*frame==16*s.eye(3)
    pairs=((0,5),(1,4),(2,3))
    Q=[]
    for p in pairs:
        dyads=frame.T*F[:,list(p)]
        assert all(c.dot(c)==8 for c in dyads.columnspace())
        # 3Q is the signed diagonal pattern after trace removal.
        Q.append(3*dyads*dyads.T/8-2*s.eye(3))
    assert sum(Q,s.zeros(3))==s.zeros(3)
    assert sorted(tuple(q.diagonal()) for q in Q)==[(-2,1,1),(1,-2,1),(1,1,-2)]
    assert s.Matrix(3,3,lambda i,j:(Q[i]*Q[j]).trace())==9*s.eye(3)-3*s.ones(3)
    # Dynamics use rational coefficients from the star above, with kappa=1.
    a,b=4**2+2*4,3*4-1
    K=s.Matrix([[0, b*4**2],[-a*4,0]])
    assert K**2==-a*b*4**2*4*s.eye(2)
    assert (a*b)*8==33*(4**2*4)
    assert (b*4**2)*6==11*(4*a)
    assert (a*4)*11==6*(4**2*b)
    # Coupling is an ordered pair of differences in this candidate chart.
    B=s.Matrix([[0,0,0,0],[0,0,-1,1],[0,1,0,-1]])
    assert B*R==N and B*s.ones(4,1)==s.zeros(3,1)
    return dict(R=R.tolist(),G=G.tolist(),N=N.tolist(),raw_gram=A.tolist(),
              ordinary_polynomial=str(s.factor((A-9*x*s.eye(3)).det())),
              pencil=str(s.factor(det)),V=V.tolist(),squared_norms=[12,2,6],
              child_phase=[a,4**2],child_burden=[b,4],omega2=[a*b,4**2*4],
              response2=[b*4**2,4*a],inverse_response2=[a*4,4**2*b],
              Q02=[(-2)**2+1**2+1**2,3**2],Q10=[(-4)**2+(-1)**2+5**2,(3*9)**2],
              Q16=[(-4)**2+(-1)**2+5**2,(3*9)**2*5],split=alignment(R,G,N,B,frame))

def alignment(R,G,N,B,frame):
    I=s.eye(4);eye=s.eye(3); J=s.ones(4)
    # Every length-squared 2 integer vector in the zero-sum four-lattice.
    roots=[s.Matrix(u) for u in product((-1,0,1),repeat=4) if sum(u)==0 and sum(i*i for i in u)==2]
    assert len(roots)==12
    pairs=[(x,y) for x,y in product(roots,repeat=2) if x.dot(y)==-1]
    assert len(pairs)==48
    # All rooted pairs in these coordinates give the same split. Build the
    # isometry group separately from column Gram constraints.
    lifts=[]
    for x,y in pairs:
        for z in roots:
            if x.dot(z)==1 and y.dot(z)==-1:
                M=s.Matrix.hstack(x,y,z)
                assert M.T*M==G
                lifts.append(tuple(M))
    group={tuple(h*R[list(p),:]) for p in permutations(range(4)) for h in (-1,1)}
    assert set(lifts)==group and len(group)==48
    assert {tuple(B[:,list(p)]*h) for p in permutations(range(4)) for h in (-1,1)}=={
        tuple(s.zeros(1,4).col_join(x.T).col_join(y.T)) for x,y in pairs}
    def evaluate(B4):
        # Work over the raw common scale 3*(3*2)^2. Removing the trace
        # before any division preserves all row and basis normalization.
        A=B4*frame
        T=3*A.T*A-price(A)*eye
        return T,price(diag(T)),price(T-diag(T))
    T,d,f=evaluate(B)
    assert all(evaluate(s.zeros(1,4).col_join(x.T).col_join(y.T))[1:]==(d,f) for x,y in pairs)
    assert (d,f)==(96,576)
    # Independent S4 character projection sums. On the centered frame
    # trace(P)-1 is the standard character, trace(pair-action)-1 the two.
    split2=split3=s.zeros(3)
    parts=[{frozenset((0,i)),frozenset(set(range(1,4))-{i})} for i in range(1,4)]
    for p in permutations(range(4)):
        Z=frame.T*frame[list(p),:]/4
        assert Z.T*Z==eye
        chi2=sum(({frozenset(p[i] for i in z) for z in part}==part) for part in parts)-1
        chi3=sum(p[i]==i for i in range(4))-1
        split2+=2*chi2*Z*T*Z.T
        split3+=3*chi3*Z*T*Z.T
    assert split2==24*diag(T) and split3==24*(T-diag(T))
    # Rational real isometry of the parent which fails the integer assumption.
    u=s.Matrix([1,1,1,-3]);r=u.dot(u);L=r*I-2*outer(u)
    assert L.T*L==r*r*I and L*J==r*J
    assert (B*L)*(L*R)==r*r*N and any(a%r for a in L*R)
    TT,d2,f2=evaluate(B*L)
    assert d2+f2==r**4*(d+f) and d2!=r**4*d
    return dict(coordinate_lifts=len(group),ordered_root_pairs=len(pairs),
        test_chart=B.tolist(),traceless_numerator=T.tolist(),denominator=3*(3*2)**2,
        conditional_squares=[d,f,(3*(3*2)**2)**2],
        rational_rotation_squares=[d2,f2,(3*(3*2*r)**2)**2])

def edge():
    ed=list(choose(range(5),2))
    N=s.Matrix(5,10,lambda i,j:int(i in ed[j]))
    I=s.eye(10); A=N.T*N-2*I; L=6*I-A
    assert N*N.T==3*s.eye(5)+s.ones(5)
    assert L.eigenvals()=={0:1,5:4,8:5}
    P=I-N.T*(N*N.T).inv()*N
    assert P*P==P and P.trace()==5 and L*P==8*P
    assert set(10*P.diagonal())=={5}
    C=s.zeros(10)
    for i,j in A.todok():
        v=P[:,i]-P[:,j];C+=outer(v)
    assert len(A.todok())==10*6 and C==16*P
    # Complementary triangular faces, multiplicity counted in each top list.
    results={};ops=[]
    for key,ls in (('B',core[:3]),('C',core[2:])):
        m=[sum(set(range(5))-set(e)<=set(t) for t in ls) for e in ed]
        assert sum(m)==3*4
        op=P*s.diag(*m)*P
        assert op.trace()==6
        assert (3*op).eigenvals()=={0:5,2:1,3:2,5:2}
        ops.append(op);results[key]=m
    delta=ops[1]-ops[0]; mid=ops[0]+ops[1]
    assert delta!=s.zeros(10) and delta.trace()==0
    assert (15*mid-36*P).eigenvals()=={0:5,-6:2,4:3}
    assert sorted(c-b for c,b in zip(results['C'],results['B']))==[-2,-1,-1,0,0,0,0,1,1,2]
    # Raw S5 orbit projection by edge transitivity.
    orbit=[0]*10
    for p in permutations(range(5)):
        for j,e in enumerate(ed):
            k=ed.index(tuple(sorted(p[i] for i in e)))
            orbit[k]+=results['B'][j]+results['C'][j]
    assert set(orbit)=={288}
    results.update(projected_spectrum_numerators=[2,3,3,5,5],denominator=3,
        orbit_sum_each=[288,2*120],adjacent_steps=len(A.todok()),
        jumps=[16,10*6],q_E=[16,10*6*8],gamma_E=[8,6],
        mobility_if_stiffness_is_star=[8*(4**2*4),6*(24*11)])
    return results
def check():return dict(star=star(),edge=edge())
if __name__=='__main__':print(check())
