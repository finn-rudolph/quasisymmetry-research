# Last updated 2026-11-19 14:59 by M57
"""origin_exact.py: exact (over Q) lower bound for the local intersection multiplicity at the origin of two stripped
certificate denominators A', B' (Lemma C of theorem.md, step O), and the same numbers mod a prime for comparison.

Over C (char 0) for F, G in C[[h, g]] with convenient Newton polygons (terms h^n and g^m present) and no common factor:
    i_0(F, G) = MV(N_F, N_G) + sum_{(k, tau)} i_(0,tau)(F~_k, G~_k)                                         (N)
MV = mixed covolume of the Newton polygons; the sum runs over the common edge directions and the common non-zero roots
tau of the face polynomials; for an edge of weight (1, k) (h weight 1, g weight k, branches g ~ tau h^k) the chart is
(h, s) -> (h, h^k s) and F~_k(h, s) = F(h, h^k s) / h^(w_k(F)), w_k = weighted order (strict transform).  Every term
of the sum is >= 0, so MV + (any of the terms) is a lower bound; a term at a RATIONAL tau is bounded below exactly by
the same formula at (h, s - tau) = (0, 0) (MV of the local Newton polygons of the strict transforms).
This script computes, exactly from the integer coefficients: the Newton polygons, MV, the face polynomials on common
directions with integer k and their common rational roots, the local Newton polygons of the strict transforms at those
roots and their MV.  usage: origin_exact.py CERT_A.json CERT_B.json [--depth 12]"""
import sys, json
from fractions import Fraction
from math import comb, gcd
from flint import fmpq_poly, fmpq

sys.set_int_max_str_digits(0)


def load(fn):
    cert = json.load(open(fn))
    D = {(int(a), int(b)): int(c) for a, b, c in cert['D']}
    va = min(a for a, b in D)
    vb = min(b for a, b in D)
    return {(a - va, b - vb): c for (a, b), c in D.items()}, (va, vb), cert.get('order')


def newton(pts):
    """vertices of the lower-left Newton polygon of a finite set of exponents (a, b)"""
    mins = {}
    for a, b in pts:
        mins[a] = min(mins.get(a, 10 ** 9), b)
    stair, best = [], 10 ** 9
    for a, b in sorted(mins.items()):
        if b < best:
            stair.append((a, b))
            best = b
    hull = []
    for p in stair:
        while len(hull) >= 2:
            (x1, y1), (x2, y2) = hull[-2], hull[-1]
            if (x2 - x1) * (p[1] - y1) - (y2 - y1) * (p[0] - x1) <= 0:
                hull.pop()
            else:
                break
        hull.append(p)
    return hull


def area(V):
    return sum(Fraction((x2 - x1) * (y1 + y2), 2) for (x1, y1), (x2, y2) in zip(V, V[1:]))


def mixed(V1, V2):
    def edges(V):
        return [(x2 - x1, y2 - y1) for (x1, y1), (x2, y2) in zip(V, V[1:])]
    E = sorted(edges(V1) + edges(V2), key=lambda e: Fraction(e[1], e[0]))
    x, y = V1[0][0] + V2[0][0], V1[0][1] + V2[0][1]
    S = [(x, y)]
    for dx, dy in E:
        x, y = x + dx, y + dy
        S.append((x, y))
    return area(S) - area(V1) - area(V2)


def convenient(V):
    return V[0][0] == 0 and V[-1][1] == 0


def edge_dirs(V):
    """{(wh, wg): (lev, bmin, bmax)} for each edge: wh*a + wg*b = lev on the edge"""
    out = {}
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        dx, dy = x2 - x1, y1 - y2
        g = gcd(dx, dy)
        wh, wg = dy // g, dx // g
        out[(wh, wg)] = (wh * x1 + wg * y1, y2, y1)
    return out


def face(F, wh, wg, lev):
    """face polynomial in tau = g^wh / h^wg ... returned for wh = 1 as polynomial in tau = g / h^wg: sum c_ab tau^b"""
    co = {}
    for (a, b), c in F.items():
        if wh * a + wg * b == lev:
            co[b] = c
    bmin = min(co)
    return fmpq_poly([co.get(b, 0) for b in range(bmin, max(co) + 1)]), bmin


def strict_local(F, k, tau, I, J):
    """coefficients of F~_k(h, sigma + tau) = F(h, h^k (sigma + tau)) / h^(w_k) for h-degree i <= I, sigma-degree j <= J
    (exact Fractions).  F(h, h^k s) = sum c_ab h^(a + k b) s^b."""
    w = min(a + k * b for a, b in F)
    byi = {}
    for (a, b), c in F.items():
        i = a + k * b - w
        if i <= I:
            byi.setdefault(i, []).append((b, c))
    out = {}
    for i, lst in byi.items():
        for j in range(J + 1):
            v = Fraction(0)
            for b, c in lst:
                if b >= j:
                    v += c * comb(b, j) * tau ** (b - j)
            if v:
                out[(i, j)] = v
    return out, w


def main():
    argv = sys.argv[1:]
    depth = int(argv[argv.index('--depth') + 1]) if '--depth' in argv else 12
    fa, fb = [a for a in argv if a.endswith('.json')][:2]
    A, ca, oa = load(fa)
    B, cb, ob = load(fb)
    VA, VB = newton(A), newton(B)
    print('A = %s (content h^%d g^%d): Newton polygon at O %s, convenient %s' % (oa, ca[0], ca[1], VA, convenient(VA)))
    print('B = %s (content h^%d g^%d): Newton polygon at O %s, convenient %s' % (ob, cb[0], cb[1], VB, convenient(VB)))
    mv = mixed(VA, VB)
    print('MV(N_A, N_B) = %s' % mv)
    EA, EB = edge_dirs(VA), edge_dirs(VB)
    total = mv
    for d in sorted(set(EA) & set(EB)):
        wh, wg = d
        fA, bA = face(A, wh, wg, EA[d][0])
        fB, bB = face(B, wh, wg, EB[d][0])
        G = fA.gcd(fB)
        print('direction (wh, wg) = %s: face degrees %d, %d; gcd degree %d' % (d, fA.degree(), fB.degree(), G.degree()))
        if G.degree() <= 0:
            continue
        if wh != 1:
            print('   (non-integer chart, not used)')
            continue
        k = wg
        c, fac = G.factor()
        for f, e in fac:
            if f.degree() != 1:
                print('   common factor of degree %d (not rational, not used)' % f.degree())
                continue
            co = f.coeffs()
            tau = Fraction(int((-co[0] / co[1]).p), int((-co[0] / co[1]).q))
            if tau == 0:
                continue
            LA, wA = strict_local(A, k, tau, depth, depth)
            LB, wB = strict_local(B, k, tau, depth, depth)
            VLA, VLB = newton(list(LA)), newton(list(LB))
            okA, okB = convenient(VLA), convenient(VLB)
            # the local polygons are only trustworthy if they meet both axes inside the computed window
            loc = mixed(VLA, VLB) if okA and okB else None
            print('   common root tau = %s (multiplicity %d in the gcd); weighted orders w_A = %d, w_B = %d' % (tau, e, wA, wB))
            print('   strict transforms at (0, tau): A~ local polygon %s (convenient in window: %s), B~ %s (%s)' % (
                VLA, okA, VLB, okB))
            if loc is not None:
                print('   local MV = %s  -> contribution >= %s' % (loc, loc))
                total += loc
    print('RESULT: exact lower bound for i_O(A\', B\') over C: %s' % total)


if __name__ == '__main__':
    main()
