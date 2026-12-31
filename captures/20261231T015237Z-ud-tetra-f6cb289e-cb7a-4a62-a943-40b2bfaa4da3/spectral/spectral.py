"""Exact spectral/channel checks. Python >=3.10 and SymPy. No optical data."""
from itertools import combinations as choose
import sympy as sp
import json
from collections import Counter
if not __debug__: raise SystemExit("Assertions required. Omit -O.")

def complex_(tops):
    names=[s for k in range(1,5) for s in sorted({t for c in tops for t in choose(c,k)})]
    B=sp.zeros(len(names))
    for i,s in enumerate(names):
        if len(s)>1:
            for j in range(len(s)): B[names.index(s[:j]+s[j+1:]),i]=(-1)**j
    assert (B*B).is_zero_matrix
    A=B-B.T
    return names,B,A,-A*A

pair=[(0,1,2,3),(0,1,2,4)]
pb5=[tuple(sorted((i,(i+1)%5,5,6))) for i in range(5)]
z=sp.symbols('z')
# Frozen primary identities. Source UD_QUIX_PRIMARY_SPLIT_RECOVERY_REPORT_v0.1.
train="v0-e01 v1-e01 v0-e02 v2-e02 v0-e03 v3-e03 v1-e12 v1-e13 v2-e23 e01-f012 e01-f013 e02-f023 e12-f123 f012-t0123".split()
held="v2-e12 v3-e13 v3-e23 e02-f012 e12-f012 e03-f013 e13-f013 e03-f023 e23-f023 e13-f123 e23-f123 f013-t0123 f023-t0123 f123-t0123".split()
local,baseB,_,_=complex_([(0,1,2,3)])
def ij(e):
    return tuple(local.index(tuple(map(int,t[1:]))) for t in e.split("-"))
def rows(edges):
    return sp.Matrix([[int(k in ij(e)) for k in range(15)] for e in edges])
def verify_tree():
    S,H=rows(train),rows(held)
    assert {ij(e) for e in train+held}=={(i,j) for i in range(15) for j in range(15) if baseB[i,j]}
    assert S.rank()==14 and H.rank()==10 and (S*S.T).det()==15
    C=H*S.T*(S*S.T).inv()
    assert set(C)=={-1,0,1} and C*S==H
    counts=Counter(sum(v!=0 for v in C.row(i)) for i in range(C.rows))
    assert counts=={3:8,5:5,7:1}
    return C

def sector_checks(tops,lams,claims):
    names,B,A,L=complex_(tops)
    n=len(names)
    I=sp.eye(n)
    f=sp.factor(L.charpoly(z).as_expr())
    assert sp.expand(f-sp.prod((z-x)**m for x,m in zip(lams,claims)))==0
    # Rational irreducible factors suffice to mask structurally zero rows.
    # Their conjugate real eigenvalues share the same zero rows.
    ans=[]
    for lam,m in zip(lams,claims):
        if isinstance(lam,int):
            block=sp.Matrix.hstack(*(L-lam*I).nullspace())
            assert block.cols==m
        else:
            block=sp.Matrix.hstack(*(L**2-9*L+19*I).nullspace())
            assert block.cols==2*m
        active=[i for i in range(n) if not block.row(i).is_zero_matrix]
        per=[sum(set(names[i])<=set(t) for i in active) for t in tops]
        assert len(set(per))==1
        ans.append(dict(squared_frequency=str(lam),rank=m,active_total=len(active),active_on_one_cell=per[0]))
    # Independent projection construction via exact Lagrange products
    def simplify(X): return X.applyfunc(sp.expand)
    P=[]
    for lab,m in zip(lams,claims):
        p=I
        for mu in lams:
            if mu!=lab: p=simplify(p*(L-mu*I)*sp.radsimp(1/sp.sympify(lab-mu)))
        assert simplify(L*p-lab*p).is_zero_matrix and p.T==p
        assert simplify(A*p-p*A).is_zero_matrix and sp.expand(p.trace())==m
        assert simplify(p*p-p).is_zero_matrix
        test=[i for i in range(n) if p[i,i]!=0]
        assert len(test)==ans[len(P)]['active_total']
        assert all(sum(set(names[i])<=set(t) for i in test)==ans[len(P)]['active_on_one_cell'] for t in tops)
        P.append(p)
    assert simplify(sum(P,sp.zeros(n))-I).is_zero_matrix
    for p,q in choose(P,2): assert simplify(p*q).is_zero_matrix
    return dict(f_vector=[sum(len(f)==j for f in names) for j in range(1,5)],chi=str(f),spectra=ans)

def witness(tops,C):
    names,B,A,L=complex_(tops)
    if tops==pb5:
        # Equator cycle and companions; 0,4 oriented against the cycle.
        u=sp.Matrix([(-1 if f[:2]==(0,4) else 1) if len([j for j in f if j<5])==2 else 0 for f in names])
        v=sp.Matrix([0 if u[i] else (1 if len(f)>1 else (-2 if f[0]<5 else 5)) for i,f in enumerate(names)])
        assert L*u==2*u and L*v==7*v
        assert (u.dot(u),v.dot(v))==(20,86)
        # The u-sector uses the entire 2-eigenspace inside its mask, and
        # no coordinate of it is observable in the 7-eigenspace, at any time.
        for k,vec in ((2,u),(7,v)):
            block=sp.Matrix.hstack(*(L-k*sp.eye(43)).nullspace())
            assert all((not bool(vec[i]))==bool(block.row(i).is_zero_matrix) for i in range(43))
    else:
        u=sp.Matrix([int(f==(3,))-int(f==(4,)) for f in names])
        v=sp.Matrix([1 if len(f)>1 else (3 if f[0]>=3 else -2) for f in names])
        assert L*u==3*u and L*v==5*v
        assert (u.dot(u),v.dot(v))==(2,48)
    xp,xm=v+u,v-u
    assert all(xp) and all(xm) and u.dot(v)==0 and xp.dot(xp)==xm.dot(xm)
    assert u.dot(xp)==-u.dot(xm)==u.dot(u) and v.dot(xp)==v.dot(xm)==v.dot(v)
    def currents(x):return {(i,j):int(2*B[i,j]*x[i]*x[j]) for i,j in B.todok()}
    p,m=currents(xp),currents(xm)
    def report(t):
        idx=[names.index(tuple(t[j] for j in f)) for f in local]
        def read(cur):
            d={e:cur[tuple(idx[i] for i in ij(e))] for e in train+held}
            # Exponentiate the log-linear relation. Fractions are exact.
            for j,e in enumerate(held):
                pred=sp.prod(sp.Rational(abs(d[h]),2)**C[j,i] for i,h in enumerate(train))
                assert pred==sp.Rational(abs(d[e]),2)
            return d
        p1,m1=read(p),read(m)
        return {e:[p1[e],m1[e]] for e in train+held if p1[e]!=m1[e]}
    changes=[report(t) for t in tops]
    if tops==pb5:
        assert len(p)==97 and sum(p[k]!=m[k] for k in p)==40
        assert all(abs(p[k])==abs(m[k]) for k in p)
        assert all(len(d)==8 and len(set(d)&set(held))==6 for d in changes)
        assert changes[0]['v0-e01']==[4,-4]
    else:
        assert changes[0]['v3-e13']==[8,4]
        assert len(set(changes[0])&set(held))==2
    return dict(norm2=int(xp.dot(xp)),all_incidences=len(p),
                changed_signed=sum(p[k]!=m[k] for k in p),
                changed_magnitudes=sum(abs(p[k])!=abs(m[k]) for k in p),
                cell0=tops[0],cell0_changes=changes[0])

def protected():
    names,B,A,L=complex_(pb5)
    rad=sorted({e for i in range(5) for e in choose((i,5,6),2)})
    S=sp.eye(43)[[names.index(e) for e in rad],:]
    T=S.col_join(S*A)
    assert (S.rank(),T.rank(),T.col_join(S*A*A).rank())==(11,22,22)
    I=sp.eye(43)
    counts=[len(T.col_join(L-m*I).nullspace()) for m in (0,2,7)]
    qdim=len(T.col_join(L**2-9*L+19*I).nullspace())
    assert counts==[1,4,0] and qdim==16
    assert all(sum(set(e)<=set(t) for e in rad)==5 for t in pb5)
    return dict(radial_rank=11,invariant_kernel=21,forbidden_edges_per_cell=5,
                rank_dc=1,rank_2=4,rank_7=0,rank_each_compound=qdim//2)

def main():
    C=verify_tree()
    out={'protected_PB5':protected()}
    for name,tops,lams,ranks,active in [
        ('two_cell',pair,[0,3,5],[1,8,14],[4,8,15]),
        ('PB5',pb5,[0,2,(9-sp.sqrt(5))/2,(9+sp.sqrt(5))/2,7],[1,4,16,16,6],[4,4,12,12,11])]:
        out[name]=sector_checks(tops,lams,ranks)
        assert [t['active_on_one_cell'] for t in out[name]['spectra']]==active
        out[name]['witness']=witness(tops,C)
    print(json.dumps(out,indent=2))
if __name__=='__main__': main()
