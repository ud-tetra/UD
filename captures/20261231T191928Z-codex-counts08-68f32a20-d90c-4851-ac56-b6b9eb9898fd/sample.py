"""An exact Taylor enclosure for the two declared 90-contact histories."""
from transfer import core, cone, bases, U0, V0, column, dot, add, apply
from math import factorial

def moments(ext,order):
    cells=core+ext
    matrix=[column(c) for c in cells]
    u=U0+(0,)*len(ext);v=V0+(0,)*len(ext);w=add(u,v,-1)
    assert max(sum(f in dict(c) for c in matrix) for f in set(i for c in matrix for i,_ in c))==17
    assert max(len(c) for c in matrix)==4 and not apply(matrix,w)
    def G(x):
        f=apply(matrix,x)
        return add(tuple(sum(b*f.get(i,0) for i,b in c) for c in matrix),w,dot(w,x))
    t=u;out=[]
    for j in range(order+1):
        out.append(dot(v,t))
        t=G(t)
    return out

def check():
    # The comparison is deterministic and retrospective. s=1 exactly.
    K=18;D=factorial(2*K+2)
    B=3*(4*17)**(K+1)
    m=cone(15)
    a,b=(moments(x,K) for x in (m,m[:-1]+[bases[-1]+(20,)]))
    assert all(a[j]==6*(20**(j-1)-5**(j-1)) for j in range(1,K+1))
    assert a[:4]==[0,0,90,2250] and b[:4]==[0,0,90,2256]
    def approx(ts):
        return sum((-1)**i*mi*(D//factorial(2*i)) for i,mi in enumerate(ts))
    A,C=approx(a),approx(b)
    assert A>C+2*B
    # Search dyadic half-widths; this is an explicit design calculation.
    k=0
    while ((A-C-2*B)<<k)<=2*D:k+=1
    assert (A-C+2*B)*(2**(k-1))<2*D
    # Coarsest dyadic decision cut inside both certified margins.
    j=0
    while True:
        n=((C+B)*2**j*2**k+D*2**j)//(D*2**k)+1
        if n*D*2**k<((A-B)*2**k-D)*2**j:break
        j+=1
    for y,side in [(A,1),(C,-1)]:
        assert side*(2**j*y-n*D)*2**k>2**j*(B*(2**k)+D)
    assert 3*2<3**2 and 3*(6+2**2)<6**2
    assert (3+6+4)*2**k<2**14 and k==10 and j==9
    assert [n,2**j]==[803,512]
    return dict(K=K,s=1,joint_error_pair=[3+6+4,2**14],whole=D,tail_numerator=B,full_moments=a,moved_moments=b,
        full_sum=A,moved_sum=C,gap_numerators=[A-C-2*B,A-C+2*B],
        certified_additive_radius=[1,2**k],cut=[n,2**j],dyadic_exponents=[k,j])
if __name__=='__main__':print(check())
