"""UD v0.8. Finite 600-cell calculation, no floating coordinates.
Each component (a,b) denotes (a+b*sqrt(5))/4. Scale 4 is retained
until closure/divisibility of each quaternion product has been checked.
"""
from itertools import permutations, product, combinations as comb
from collections import Counter,defaultdict

def even(p):
    return sum(a>b for a,b in comb(p,2))%2==0

def points():
    h=set()
    for i,s in product(range(4),(-1,1)):
        h.add(tuple((4*s*(j==i),0) for j in range(4)))
    for v in product((-2,2),repeat=4):
        h.add(tuple((i,0) for i in v))
    z=set(h)
    for s,t,u in product((-1,1),repeat=3):
        q=((0,0),(2*s,0),(t,t),(-u,u))
        z.update(tuple(q[i] for i in p) for p in permutations(range(4)) if even(p))
    assert len(h)==24 and len(z)==120
    return sorted(z),h

def bilinear(u,v):
    return (sum(a*c+5*b*d for (a,b),(c,d) in zip(u,v)),
            sum(a*d+b*c for (a,b),(c,d) in zip(u,v)))

def minus(p):
    return -p[0],-p[1]

def quat(p,q):
    a,b,c,d=p
    # Left Hamilton multiplication matrix. Products have denominator 4*4.
    rows=((a,minus(b),minus(c),minus(d)),(b,a,minus(d),c),
          (c,d,a,minus(b)),(d,minus(c),b,a))
    ans=[bilinear(row,q) for row in rows]
    assert all(i%4==j%4==0 for i,j in ans)
    return tuple((i//4,j//4) for i,j in ans)

def graph(z):
    # Detect the largest distinct scalar product by ordered integer tests.
    def gt(p,q):
        a,b=[x-y for x,y in zip(p,q)]
        if b==0:return a>0
        if b>0:return a>=0 or 5*b*b>a*a
        return a>0 and a*a>5*b*b
    assert all(bilinear(v,v)==(16,0) for v in z)
    dots={ij:bilinear(z[ij[0]],z[ij[1]]) for ij in comb(range(len(z)),2)}
    peak=next(iter(dots.values()))
    for x in dots.values():
        if gt(x,peak):peak=x
    assert peak==(4,4)
    nbr=defaultdict(set)
    for (i,j),v in dots.items():
        if v==peak:nbr[i].add(j);nbr[j].add(i)
    edges={ij for ij,v in dots.items() if v==peak}
    cells=set()
    for i,j in edges:
        for k,l in comb(sorted(nbr[i]&nbr[j]),2):
            if l in nbr[k]:cells.add(tuple(sorted((i,j,k,l))))
    faces=defaultdict(list)
    for c in sorted(cells):
        for f in comb(c,3):faces[f].append(next(i for i in c if i not in f))
    assert (len(edges),len(faces),len(cells))==(720,1200,600)
    assert {len(x) for x in faces.values()}=={2}
    assert Counter(e for c in cells for e in comb(c,2))==Counter({e:5 for e in edges})
    # A link polygon identifies the two complementary vertices of each
    # incident cell. Crossing a face replaces the vertex off that face.
    for i,j in edges:
        s=nbr[i]&nbr[j]
        assert len(s)==5 and all(len(nbr[k]&s)==2 for k in s)
        k=min(s);p=min(nbr[k]&s);a,b=k,p
        for _ in range(5):a,b=b,next(iter((nbr[b]&s)-{a}))
        assert (a,b)==(k,p)
    return edges,cells,faces

def coloring(z,h):
    ind={v:i for i,v in enumerate(z)}
    tab=[[ind[quat(p,q)] for q in z] for p in z]
    ids=set(range(len(z)))
    assert all(set(r)==ids for r in tab) and all(set(c)==ids for c in zip(*tab))
    one=ind[((4,0),(0,0),(0,0),(0,0))]
    inv=[row.index(one) for row in tab]
    H={ind[x] for x in h}
    assert {tab[i][j] for i in H for j in H}==H
    subs={frozenset(tab[tab[g][i]][inv[g]] for i in H) for g in ids}
    frames=set()
    for S in subs:
        for T in (tab,list(zip(*tab))):
            blocks={tuple(sorted(T[i][j] for j in S)) for i in ids}
            assert len(blocks)==5 and len(set().union(*blocks))==120
            frames.add(tuple(sorted(blocks)))
    assert (len(subs),len(frames))==(5,10)
    return frames

def check():
    z,h=points()
    edges,cells,faces=graph(z)
    frames=coloring(z,h); results=Counter()
    for frame in sorted(frames):
        col={i:j for j,block in enumerate(frame) for i in block}
        assert all(col[a]!=col[b] for a,b in edges)
        for single in range(5):
            others=sorted(set(range(5))-{single})
            for mate in others[1:]:
                pair={others[0],mate}
                label=[0 if col[i]==single else 1 if col[i] in pair else 2 for i in range(120)]
                near=same=0; defects=set(); rings=Counter({e:0 for e in edges})
                for f,(a,b) in faces.items():
                    if len({label[i] for i in f})==2:near+=1
                    elif label[a]==label[b]:same+=1
                    else:
                        defects.add(f)
                        for e in comb(f,2):rings[e]+=1
                # Independent definition. The induced matching pairs the
                # repeated label and the two complementary vertices.
                def match(c):
                    groups=defaultdict(list)
                    for k in c:groups[label[k]].append(k)
                    groups=list(groups.values())
                    assert sorted(map(len,groups)) in ([1,1,2],[2,2])
                    a=next(g for g in groups if len(g)==2)
                    return frozenset((frozenset(a),frozenset(set(c)-set(a))))
                ms={c:match(c) for c in cells}
                test=set()
                for f,(a,b) in faces.items():
                    ma,mb=(ms[tuple(sorted(f+(u,)))] for u in (a,b))
                    if not ma&mb:test.add(f)
                assert test==defects
                hist=Counter(rings.values())
                assert sum(rings.values())==3*len(defects) and set(hist)<={0,1,2}
                results[(near,same,len(defects),hist[0],hist[1],hist[2])]+=1
    assert results=={(720,192,288,144,288,288):150}
    (near,same,bad,r0,r1,r2),=results
    return dict(points=len(z),cells=len(cells),faces=len(faces),rings=len(edges),
        frames=len(frames),cases=sum(results.values()),two_one=near,three_same_opposite=same,
        by_defects=[r0,r1,r2],compatible=[near+same,len(faces)],defects=[bad,len(faces)],
        corrected_nontrivial=[r0+r2,len(edges)],corrected_trivial=[r1,len(edges)],
        dual_to_primal_incidence_count=3*bad,uniform_across_cases=True)
if __name__=='__main__':print(check())
