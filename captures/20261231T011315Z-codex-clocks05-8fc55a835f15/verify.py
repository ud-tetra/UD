"""A separate symbolic construction of the two carriers, signal maps and equivalent circuits."""
from itertools import combinations
import sympy as s
import sys,json
from pathlib import Path
HERE=Path(__file__).resolve().parent
def boundary(cols,rows):
    # Induce sign by counting the vertices preceding the omitted one.
    def entry(f,c):
        missing=set(c)-set(f)
        if len(missing)!=1 or not set(f)<set(c):return 0
        return (-1)**sum(v<min(missing) for v in c)
    return s.Matrix([[entry(f,c) for c in cols] for f in rows])
def packet():
    top=[''.join(t) for t in combinations('ABCDE',4)]
    tri=[''.join(t) for t in combinations('ABCDE',3)]
    D=boundary(top,tri);w=-boundary(['ABCDE'],top)
    L=s.Matrix([0,0,-1,1,-1]);R=L-w;Y=D*L
    assert R==s.Matrix([1,-1,0,0,0]) and D*R==Y and Y.dot(Y)==6
    assert D*w==s.zeros(10,1) and D.T*D==5*s.eye(5)-w*w.T
    E=s.zeros(16,4);E[10:15,0]=L;E[10:15,1]=R;E[:10,2]=Y;E[15,3]=1
    S=s.diag(3,2,6,1)
    assert E.T*E==S
    ranks=[]
    arms={}
    for name in ('coupled','disconnected','hold'):
        c=int(name=='coupled');q=int(name!='hold')
        A=s.zeros(16)
        A[10:15,:10]=(D*s.diag(q,q,1,1,1)).T
        A[15,10:15]=c*w.T
        A=A-A.T
        K=s.Matrix([[0,0,2,-c],[0,0,3*q,c],[-1,-q,0,0],[3*c,-2*c,0,0]])
        assert A*E==E*K and K.T*S+S*K==s.zeros(4)
        if name=='coupled':
            assert A[10:15,:]*A==-5*s.eye(16)[10:15,:]
            assert K*K==-5*s.eye(4)
            # Scaled capacitor coordinates a,-b and currents entering A and B.
            W=s.Matrix([[1,0,0,0],[0,-1,0,0],[0,0,6,-3],[0,0,-6,-2]])
            J=s.Matrix([[0,0,s.Rational(1,3),0],[0,0,0,s.Rational(1,2)],[-15,0,0,0],[0,-10,0,0]])
            H=s.diag(3,2,s.Rational(1,15),s.Rational(1,10))
            assert W.T*H*W==S
        else:
            W=s.Matrix([[1,0,0,0],[0,-1,0,0],[0,0,6,0]])
            J=s.Matrix([[0,0,s.Rational(1,3)],[0,0,-s.Rational(q,2)],[-6,6*q,0]])
            assert W.T*s.diag(3,2,s.Rational(1,6))*W==s.diag(3,2,6,0)
        assert W*K==J*W
        arms[name]=K.tolist()
        r=s.eye(16)[:10,:]
        if q:ranks.append(s.Matrix.vstack(r,r*A,r*A**2).rank())
        if name=='coupled':
            T=A
            for ok in [s.Matrix([1,0,1,0]),s.Matrix([1,0,0,0])]:
                x=(-2*s.eye(4)+K)*ok/3
                assert x[1]==ok[2]
        if name=='disconnected':
            for j in range(17):assert (T**j)[:10,:]==(A**j)[:10,:]
            # For A0, constant top contrast restores w w^T/3 on the top block at return.
            Aout=(-2*s.eye(5)+w*w.T)/3
            assert Aout*L==w-s.Rational(2,3)*L
            assert Aout*L+D.T*Y/3==L
    assert ranks==[14,14]
    return dict(coupled_C4_cell_row_square=-5,ranks=ranks,reduced_generators=arms)
def chain():
    tops=['ABCD','BCDE','CDEF','DEFG']
    allslots=sorted({''.join(t) for c in tops for j in range(1,5) for t in combinations(c,j)},key=lambda t:(len(t),t))
    B=boundary(allslots,allslots);G=B.T-B
    assert B*B==s.zeros(len(allslots))
    M=-(G*G)[-4:,-4:];A=4*s.eye(4)-M
    assert A==s.Matrix(4,4,lambda i,j:int(abs(i-j)==1))
    assert A**4-3*A**2+s.eye(4)==s.zeros(4)
    Q=G*G+4*s.eye(G.rows)
    r,sr=s.eye(G.rows)[-4,:],s.eye(G.rows)[-3,:]
    assert r*Q==sr and sr*(3*Q-Q**3)==r
    stacks=[]
    for z in (r,sr):
        rows=[z]
        for j in range(8):rows.append(rows[-1]*G)
        assert s.Matrix.vstack(*rows[:8]).rank()==s.Matrix.vstack(*rows).rank()==8
        stacks.append(s.Matrix.vstack(*rows))
    assert s.Matrix.vstack(*stacks).rank()==8
    p=(1+s.sqrt(5))/2
    V=s.Matrix([[1,p,p,1],[p,1,-1,-p],[p,-1,-1,p],[1,-p,p,-1]])
    assert (V.T*V-2*(1+p**2)*s.eye(4)).applyfunc(s.simplify).is_zero_matrix
    assert (M*V-V*s.diag(4-p,5-p,3+p,4+p)).applyfunc(s.simplify).is_zero_matrix
    assert (V.T*s.Matrix([3,3,1,-1])-s.Matrix([2+4*p,2+4*p,2*p-4,4-2*p])).applyfunc(s.simplify).is_zero_matrix
    ratio=s.radsimp((5-p)/(4-p))
    assert s.simplify(ratio-(29+s.sqrt(5))/22)==0
    return dict(full_carrier=G.rows,rank_first=8,rank_second=8,rank_joint=8,ratio_squared='(29+sqrt(5))/22')
def endpoint():
    # enclose cos(w s)+w sin(w s) and the sign of its derivative at rational times
    def approx(v,x,odd):
        # cos(sqrt(v)x), sin(sqrt(v)x)/sqrt(v)
        return sum((-v)**n*x**(2*n+odd)/s.factorial(2*n+odd) for n in range(21))
    for v in (2,5):
        for t in [s.Rational(8,5),s.Rational(9,5)]:
            c,f=[approx(v,t,j) for j in (0,1)]
            # first neglected term bounds each alternating remainder
            for j in (0,1):assert v**21*t**(42+j)/s.factorial(42+j)<s.Rational(1,10**20)
            assert c+v*f<s.Rational(1,2)-s.Rational(1,10**18)
            assert c-f<-s.Rational(1,20)
    return True
if __name__=='__main__':
    assert __debug__
    out=dict(chain=chain(),packet=packet(),window_check=endpoint())
    text=json.dumps(out,default=int,indent=2)+'\n'
    if '--check' in sys.argv:assert text==(HERE/'symbolic.json').read_text()
    else:(HERE/'symbolic.json').write_text(text)
    print('PASS',out['chain'],out['packet']['ranks'])
