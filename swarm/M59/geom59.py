# Last updated 2026-11-19 18:05 by M59
"""geom59.py: local data for Lemma C (theorem.md) of two stripped denominators A, B (and the third C), over Q (exact,
from the integer certificates) or over F_p (exploration, from per-prime npz files).

For each D: monomial content h^a s^b removed, then C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s) divided out
as often as it divides (exact division; multiplicities reported).  Then for the pair (A, B):
 (i)   total degrees, deg_h, h-leading coefficient (must be a non-zero constant);
 (ii)  origin: lower bound LB_O = MV(N_A, N_B) + sum over common edge directions of deg gcd(face_A, face_B) (face
       polynomials in tau = s^wh / h^ws over the base field), refined at RATIONAL common roots of integer-slope faces by
       the same bound for the strict transforms at (0, tau) (recursively, depth <= 3);
 (iii) s = 0, h != 0: LB_1 = deg gcd(A(h,0), B(h,0)) - ord_h of it  (i_(eta,0) >= min(ord A(h,0), ord B(h,0)));
 (iv)  [0:1:0]: chart u = h/s, w = 1/s (h^a s^b -> u^a w^(d-a-b)), the bound of (ii) there: LB_inf;
 (v)   h = 0: gcd of A(0, s), B(0, s) (information).
Bounds over C: i_O >= LB_O, sum_(eta != 0) i_(eta,0) >= LB_1, i_[0:1:0] >= LB_inf (theorem.md, tools (N), (L)).
usage: geom59.py A B [C] [--modp]   (A, B, C: certificate .txt files, or with --modp per-prime .npz files)"""
import sys, json, time
from fractions import Fraction
from math import gcd, comb

sys.set_int_max_str_digits(0)
MODP = '--modp' in sys.argv
DEPTH = int(sys.argv[sys.argv.index('--depth') + 1]) if '--depth' in sys.argv else 3
P = None


# --------------------------------------------------------------------------------------------------- loading
def load(fn):
    global P
    if MODP:
        import numpy as np
        Z = np.load(fn)
        P = int(Z['P'])
        Dm = Z['D']
        return {(int(a), int(b)): int(Dm[a, b]) for a, b in np.argwhere(Dm != 0)}, fn.split('/')[-2]
    f = open(fn)
    hdr = json.loads(f.readline()[9:])
    t = f.readline().split()
    assert t[0] == 'D'
    D = {}
    for _ in range(int(t[1])):
        a, b, c = f.readline().split()
        D[(int(a), int(b))] = int(c)
    return D, hdr.get('order')


def ctx2():
    if MODP:
        from flint import nmod_mpoly_ctx, Ordering
        return nmod_mpoly_ctx.get(('h', 's'), P, Ordering.lex)
    from flint import fmpz_mpoly_ctx, Ordering
    return fmpz_mpoly_ctx.get(('h', 's'), Ordering.lex)


def strip_c7(D):
    va = min(a for a, b in D)
    vb = min(b for a, b in D)
    ctx = ctx2()
    F = ctx.from_dict({(a - va, b - vb): c for (a, b), c in D.items()})
    h, s = ctx.gens()
    mult = []
    for c in (3 * h - 4 * s, 4 * h + 3 * s, 32 * h ** 5 + 32 * h ** 3 + 48 * h ** 2 * s + 3 * s):
        k = 0
        while True:
            q, r = divmod(F, c)
            if r != 0:
                break
            F = q
            k += 1
        mult.append(k)
    out = {tuple(int(x) for x in m): int(c) for m, c in zip(F.monoms(), F.coeffs())}
    return out, (va, vb), mult


# --------------------------------------------------------------------------------------------------- univariate
def upoly(coeffs):
    """coefficients low -> high (ints or Fractions) -> flint poly over the base field"""
    if MODP:
        from flint import nmod_poly
        return nmod_poly([int(Fraction(c).numerator) * pow(Fraction(c).denominator, -1, P) % P for c in coeffs], P)
    from flint import fmpq_poly, fmpq
    return fmpq_poly([fmpq(Fraction(c).numerator, Fraction(c).denominator) for c in coeffs])


def rational_roots(f):
    """roots in the base field (with multiplicity in f)"""
    out = []
    if f.degree() <= 0:
        return out
    c, fac = f.factor()
    for g, e in fac:
        if g.degree() == 1:
            co = g.coeffs()
            if MODP:
                out.append(((-int(co[0])) * pow(int(co[1]), -1, P) % P, e))
            else:
                r = -co[0] / co[1]
                out.append((Fraction(int(r.p), int(r.q)), e))
    return out


# --------------------------------------------------------------------------------------------------- Newton polygons
def newton(pts):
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


def edge_dirs(V):
    """{(wh, ws): (level, (a1, b1), (a2, b2))}: wh*a + ws*b = level on the edge"""
    out = {}
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        dx, dy = x2 - x1, y1 - y2
        g = gcd(dx, dy)
        wh, ws = dy // g, dx // g
        out[(wh, ws)] = (wh * x1 + ws * y1, (x1, y1), (x2, y2))
    return out


def face(F, wh, ws, lev):
    """face polynomial in tau = s^wh / h^ws: sum over the edge of c_ab tau^((b - bmin)/wh)"""
    co = {b: c for (a, b), c in F.items() if wh * a + ws * b == lev}
    bmin = min(co)
    assert all((b - bmin) % wh == 0 for b in co)
    deg = (max(co) - bmin) // wh
    return upoly([co.get(bmin + wh * j, 0) for j in range(deg + 1)])


def red(x):
    if MODP:
        return int(x) % P
    return x


def strict_shift(F, k, tau, I, J):
    """coefficients of F~_k(h, sigma + tau) = F(h, h^k (sigma + tau)) / h^(w_k) for h-degree <= I, sigma-degree <= J"""
    w = min(a + k * b for a, b in F)
    byi = {}
    for (a, b), c in F.items():
        i = a + k * b - w
        if i <= I:
            byi.setdefault(i, []).append((b, c))
    out = {}
    tp = {}
    for i, lst in byi.items():
        for j in range(J + 1):
            v = 0
            for b, c in lst:
                if b >= j:
                    if (b - j) not in tp:
                        tp[b - j] = pow(tau, b - j, P) if MODP else tau ** (b - j)
                    v += c * comb(b, j) * tp[b - j]
            v = red(v)
            if v:
                out[(i, j)] = v
    return out


def local_bound(F, G, depth, label, log, window=40, only=None):
    """exact lower bound of i_0(F, G) (F, G with convenient Newton polygons, no common factor)"""
    VF, VG = newton(list(F)), newton(list(G))
    assert VF[0][0] == 0 and VF[-1][1] == 0 and VG[0][0] == 0 and VG[-1][1] == 0, 'not convenient'
    mv = mixed(VF, VG)
    total = mv if only is None else 0
    if only is None:
        log('%s Newton polygons %s | %s; MV = %s' % (label, VF if len(VF) < 12 else '%d vertices' % len(VF),
                                                    VG if len(VG) < 12 else '%d vertices' % len(VG), mv))
    EF, EG = edge_dirs(VF), edge_dirs(VG)
    for d in sorted(set(EF) & set(EG)):
        if only is not None and d != only:
            continue
        wh, ws = d
        fF = face(F, wh, ws, EF[d][0])
        fG = face(G, wh, ws, EG[d][0])
        g = fF.gcd(fG)
        if g.degree() <= 0:
            log('%s   direction %s: face degrees %d, %d; no common root' % (label, d, fF.degree(), fG.degree()))
            continue
        base = g.degree()
        extra = 0
        if ws == 1 and wh > 1 and depth > 0:
            # branches h ~ c s^wh: swap the variables, the direction becomes (1, wh)
            sub = local_bound({(b, a): c for (a, b), c in F.items()}, {(b, a): c for (a, b), c in G.items()},
                              depth, label + ' swap', log, window, only=(1, wh))
            extra = sub - base
        elif wh == 1 and depth > 0:
            for tau, e in rational_roots(g):
                if tau == 0:
                    continue
                eF = 0
                q = fF
                lin = upoly([(-tau) if not MODP else (P - tau) % P, 1])
                while (q % lin).is_zero():
                    q = q // lin
                    eF += 1
                eG = 0
                q = fG
                while (q % lin).is_zero():
                    q = q // lin
                    eG += 1
                LF = strict_shift(F, ws, tau, window, window)
                LG = strict_shift(G, ws, tau, window, window)
                VLF, VLG = newton(list(LF)), newton(list(LG))
                if not (VLF and VLG and VLF[0][0] == 0 and VLF[-1][1] == 0 and VLG[0][0] == 0 and VLG[-1][1] == 0):
                    log('%s   root %s: local polygons not convenient in the window; bound min(e) = %d kept' % (
                        label, tau, min(eF, eG)))
                    continue
                sub = local_bound(LF, LG, depth - 1, label + '    ', log, window)
                if sub > min(eF, eG):
                    extra += sub - min(eF, eG)
        log('%s   direction %s: face degrees %d, %d; gcd degree %d (factors %s)%s' % (
            label, d, fF.degree(), fG.degree(), base,
            sorted([(q.degree(), e) for q, e in g.factor()[1]]),
            '; refinement at rational roots +%s' % extra if extra else ''))
        total += base + extra
    return total


# --------------------------------------------------------------------------------------------------- main
def main():
    T0 = time.time()
    files = [a for a in sys.argv[1:] if a.endswith('.txt') or a.endswith('.npz')]
    log = lambda *a: print(*a, flush=True)
    Ds = []
    for fn in files:
        D, name = load(fn)
        S, (va, vb), mult = strip_c7(D)
        d = max(a + b for a, b in S)
        degh = max(a for a, b in S)
        degs = max(b for a, b in S)
        lc = S.get((d, 0))
        log('%s: content h^%d s^%d; C7 multiplicities %s; stripped: %d terms, total degree %d, deg_h %d, deg_s %d, '
            'h-leading coefficient %s' % (name, va, vb, mult, len(S), d, degh, degs,
                                          ('constant %s' % ('non-zero' if lc else 'ZERO')) if degh == d else
                                          'NOT constant (deg_h < total degree)'))
        Ds.append((name, S, d))
    (nA, A, dA), (nB, B, dB) = Ds[0], Ds[1]
    log('pair A = %s, B = %s: Bezout %d' % (nA, nB, dA * dB))
    LBO = local_bound(A, B, DEPTH, '[O]', log)
    log('[O] lower bound i_O >= %s' % LBO)
    a0 = upoly([A.get((a, 0), 0) for a in range(dA + 1)])
    b0 = upoly([B.get((a, 0), 0) for a in range(dB + 1)])
    g0 = a0.gcd(b0)
    co = [int(c) if MODP else c for c in g0.coeffs()]
    oh = next(i for i, c in enumerate(co) if c)
    LB1 = g0.degree() - oh
    fac = sorted([(q.degree(), e) for q, e in g0.factor()[1]])
    log('[s=0] gcd(A(h,0), B(h,0)): degree %d = h^%d * (degree %d; factors (degree, mult) %s) -> LB_1 = %d' % (
        g0.degree(), oh, LB1, fac, LB1))
    Ainf = {(a, dA - a - b): c for (a, b), c in A.items()}
    Binf = {(a, dB - a - b): c for (a, b), c in B.items()}
    LBi = local_bound(Ainf, Binf, DEPTH, '[inf]', log)
    log('[0:1:0] lower bound i >= %s' % LBi)
    a1 = upoly([A.get((0, b), 0) for b in range(dA + 1)])
    b1 = upoly([B.get((0, b), 0) for b in range(dB + 1)])
    g1 = a1.gcd(b1)
    log('[h=0] gcd(A(0,s), B(0,s)): degree %d, factors %s' % (g1.degree(), sorted([(q.degree(), e) for q, e in g1.factor()[1]])))
    log('RESULT: LB_0 = LB_O + LB_1 = %s; LB_inf = %s; d_A d_B - LB_inf = %s  (%.1f s)' % (
        LBO + LB1, LBi, dA * dB - LBi, time.time() - T0))


if __name__ == '__main__':
    main()
