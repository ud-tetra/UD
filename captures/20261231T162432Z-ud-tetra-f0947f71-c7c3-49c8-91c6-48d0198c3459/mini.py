"""Exact two-endcap check, using explicit unrestricted same-sign wedges.

Run with Python 3 and SymPy.  Five tetrahedra give disjoint single-tetrahedron
windows.  Both species start in the same Slater state of the two normalized
window indicators.  This tests the calculation on a smaller independent case.
"""
if not __debug__: raise SystemExit("Run without -O")
from collections import defaultdict
from itertools import combinations, product
import json
import sympy as sp

if not __debug__:
    raise SystemExit("Run without -O")


def check():
    # Basis ordered by simplex size, then lexicographic order. The two signs
    # each have two distinct sites. Coincidences between species are legal.
    n = 5
    sites = sorted({s for k in range(n) for size in range(1, 5)
                    for s in combinations(range(k, k + 4), size)},
                   key=lambda s: (len(s), s))
    m = len(sites)
    left = [i for i, s in enumerate(sites) if max(s) <= 3]
    right = [i for i, s in enumerate(sites) if min(s) >= n - 1]
    b = len(left)
    assert (m, b, len(right)) == (47, 15, 15)
    neighbors = [[] for _ in sites]
    lap = sp.zeros(m)
    for up, face in enumerate(sites):
        if len(face) == 1:
            continue
        for j in range(len(face)):
            down = sites.index(face[:j] + face[j + 1:])
            hop = -(-1)**j
            neighbors[up].append((down, hop))
            neighbors[down].append((up, hop))
            lap[up, up] += 1
            lap[down, down] += 1
            lap[up, down] -= 1
            lap[down, up] -= 1

    # Ground the last site. Scale all matrix actions to integer arithmetic
    # by the common denominator of G, and a factor two from the quadratic form.
    G = sp.zeros(m)
    G[:-1, :-1] = lap[:-1, :-1].inv(method="DM")
    den = int(sp.ilcm(*(x.q for x in G)))
    g = [[int(x) for x in row] for row in (den * G).tolist()]
    scale = 2 * den

    # Precompute the exact wedge transition table for each sign.
    pairs = list(combinations(range(m), 2))
    transitions = {}
    for ab in pairs:
        row = []
        for slot in (0, 1):
            for target, hop in neighbors[ab[slot]]:
                if target == ab[1 - slot]:
                    continue
                out = list(ab)
                out[slot] = target
                sign = 1 if out[0] < out[1] else -1
                row.append((tuple(sorted(out)), sign * hop))
        transitions[ab] = row

    def moves(state):
        plus, minus = state
        for out, hop in transitions[plus]:
            yield (out, minus), hop
        for out, hop in transitions[minus]:
            yield (plus, out), hop

    # Clear amplitude denominator b^2.  Propagate through all allowed neighbors,
    # including those that change the occupation of one or both windows.
    orbital = {tuple(sorted((i, j))): 1 if i < j else -1 for i, j in product(left, right)}
    x = {(p, q): orbital[p] * orbital[q] for p, q in product(orbital, repeat=2)}
    signs = (1, 1, -1, -1)
    potential = {}
    matched = {}
    left_set = set(left)
    free = defaultdict(int)
    for state, amp in x.items():
        sites4 = state[0] + state[1]
        potential[state] = sum(a * c * g[i][j] for i, a in zip(sites4, signs)
                               for j, c in zip(sites4, signs))
        # The initial support is exactly the original occupancy sector.
        # Remove only the left-right mixed energy in that sector. All outside
        # diagonals remain unchanged and cannot enter this second derivative.
        matched[state] = sum(a * c * g[i][j] for i, a in zip(sites4, signs)
                             for j, c in zip(sites4, signs)
                             if (i in left_set) == (j in left_set))
        for out, hop in moves(state):
            free[out] += hop * amp
    free = dict(free)
    escape = sp.Rational(sum(w*w for out, w in free.items() if out not in x), b**4)
    assert escape == sp.Rational(44, b)
    li = {s: i for i, s in enumerate(left)}
    ri = {s: i for i, s in enumerate(right)}

    def covariance(diagonal):
        # W = scaled Hx. Compute H^2 x only on supp(x), which suffices for
        # the probability acceleration 2[(Hx)^2 - x (H^2 x)] at real launch.
        unit = scale if diagonal else 1
        W = {state: unit * amp for state, amp in free.items()}
        for state, amp in x.items():
            W[state] = W.get(state, 0) + diagonal.get(state, 0) * amp
        result = [[0] * b for _ in range(b)]
        total = 0
        for state, w in W.items():
            dp = w*w
            if state in x:
                dd = unit * sum(hop * W[out] for out, hop in moves(state))
                dd += diagonal.get(state, 0) * w
                dp -= x[state] * dd
            total += dp
            # Species exchange is exact, so both mean charges vanish.
            signed_sites = list(zip(state[0] + state[1], signs))
            for i, a in signed_sites:
                if i in li:
                    for j, c in signed_sites:
                        if j in ri:
                            result[li[i]][ri[j]] += a * c * dp
        assert total == 0
        return 2 * sp.Matrix(result) / (unit**2 * b**4)

    assert matched != potential and any(matched.values())
    free_cov = covariance({})
    matched_cov = covariance(matched)
    actual = covariance(potential)

    def signed_lap(window):
        H = sp.zeros(b)
        for i, u in enumerate(window):
            for v, hop in neighbors[u]:
                if v in window:
                    H[i, i] -= hop
                    H[i, window.index(v)] += hop
        return H

    P = b * sp.eye(b) - sp.ones(b)
    F = P * G.extract(left, right) * P
    predicted = -8 * (signed_lap(left) * F + F * signed_lap(right)) / b**4
    assert free_cov == matched_cov == sp.zeros(b) and actual == predicted and actual != free_cov
    return {"cells": n, "sites": m, "wedge_dimension": len(pairs)**2,
            "initial_support": len(x), "window_size": b, "escape_coefficient": str(escape),
            "free_second_derivative_zero": True, "entries_exactly_matched": b*b,
            "matched_second_derivative_zero": True,
            "sample_Cpp_00": str(actual[0, 0]), "second_derivative_rank": actual.rank()}


if __name__ == "__main__":
    print(json.dumps(check(), sort_keys=True))
