"""Exact character and orbit replay. Requires only the Python standard library."""
from itertools import permutations, product
from fractions import Fraction
import json

sizes = (1, 6, 3, 8, 6)
irreps = [
    (1, 1, 1, 1, 1), (1, -1, 1, 1, -1),
    (2, 0, 2, -1, 0), (3, 1, -1, 0, -1), (3, -1, -1, 0, 1),
]
perm = tuple(permutations(range(4)))
def sign(g):
    return (-1)**sum(g[i] > g[j] for i in range(4) for j in range(i + 1, 4))

def orbit_count(group, arity):
    unseen = set(product(range(4), repeat=arity))
    count = 0
    while unseen:
        x = next(iter(unseen))
        unseen.difference_update(tuple(g[i] for i in x) for g in group)
        count += 1
    return count

def mults(char):
    m = [Fraction(sum(n*a*b for n,a,b in zip(sizes,char,row,strict=True)), 24)
         for row in irreps]
    assert all(i.denominator == 1 and i >= 0 for i in m)
    return [int(i) for i in m]

P, T = (4, 2, 0, 1, 0), irreps[3]
squares, cubes = (0, 0, 0, 3, 2), (0, 1, 2, 0, 4)
shear = tuple((c*c+T[j])//2-1 for c,j in zip(T,squares,strict=True))
assert mults(shear) == [0,0,1,1,0]
cub = tuple((c**3 + 3*c*shear[j] + 2*shear[k])//6
            for c,j,k in zip(shear,squares,cubes,strict=True))
assert mults(cub) == [3,2,3,5,3]
W = tuple(p*p*t for p,t in zip(P,T,strict=True))
Wt = tuple(w*s for w,s in zip(W,irreps[1],strict=True))
N = [g for g in perm if all(g[g[i]] == i for i in range(4))
     and (all(g[i] != i for i in range(4)) or g == tuple(range(4)))]
A4 = [g for g in perm if sign(g) == 1]
ranks = [orbit_count(g, 3)-orbit_count(g, 2) for g in (N,A4,perm)]
def fixed_ranks(char):
    return [sum(char[i]*n for i,n in enumerate(h))//sum(h)
            for h in ((1,0,3,0,0),(1,0,3,8,0),sizes)]
assert ranks == fixed_ranks(W) == [12,4,3]
twist_ranks = fixed_ranks(Wt)
assert twist_ranks == [12,4,1]
Q = ranks[0]-ranks[1]+ranks[2]
assert (Q, W[0]-Q) == (11,37)
H = tuple(p**4 for p in P)
h_ranks = [m*c[0] for m,c in zip(mults(H),irreps,strict=True)]
assert h_ranks == [15,7,42,108,84]
whole_block_ranks = sorted({sum(r*b for r,b in zip(h_ranks,bits,strict=True))
                            for bits in product((0,1),repeat=5)})
assert not {33,35}.intersection(whole_block_ranks)
mass_factor = Fraction(185,192)*Fraction(3,4)
assert mass_factor == Fraction(185,256)
print(json.dumps({"W_character":W,"W_multiplicities":mults(W),"W_fixed_ranks":ranks,
                  "W_twisted_fixed_ranks":twist_ranks,"candidate_rank":Q,
                  "complement":W[0]-Q,"cubic_shear_multiplicities":mults(cub),
                  "H_isotypic_ranks":h_ranks,"H_central_projector_ranks":whole_block_ranks,
                  "conditional_mass_factor":str(mass_factor),"physical_promotion":0},indent=2))
