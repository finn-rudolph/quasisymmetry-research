# Last updated 2026-11-19 17:20 by M59
"""lemmac59.py: the exact (over Q) local data of Lemma C (theorem.md Sec. 4) from the integer certificates.

A, B, C = the denominators D of the certificates (degasc_rev, degasc_r1, degasc_r3) with the monomial content h^a s^b
removed and C7 = (3h - 4s)(4h + 3s)(32h^5 + 32h^3 + 48h^2 s + 3s) divided out exactly (flint fmpz_mpoly; the division
must be exact; multiplicities reported).  For the pair (A, B), lower bounds over C of the local intersection numbers:
 (i)   d_A = deg_h A, d_B = deg_h B with constant h-leading coefficients ([1:0:0] on neither curve);
 (ii)  origin O: LB_O = MV(N_A, N_B) + sum over common edge directions of the face contributions:
       face polynomials (in tau) and their gcd over Q; for every RATIONAL common root tau of an integer-slope face
       (s ~ tau h^k, or h ~ tau s^k with the variables swapped) the strict transforms in the chart s = h^k (sigma + tau)
       are computed exactly; if one of them is smooth there (sigma-linear coefficient non-zero) the contribution is
       the order of the other along its branch (= the local intersection number, lseries.branch_order), else
       min(multiplicities of tau); every other common root contributes min(multiplicities) (L-bound);
 (iii) s = 0, h != 0: G0 = gcd_Q(A(h,0), B(h,0)) / h^k, factored over Q.  A factor q of multiplicity 1 in G0
       contributes deg q (i >= 1 at each root); a factor of multiplicity >= 2 is analysed over K = Q[a]/(q) at (a, 0):
       multiplicities m_A, m_B (lowest degree of the jets), tangent cones; bound m_A m_B + deg gcd_K(cones) (Fulton:
       i >= m_A m_B, with a common tangent line at least one more; more precisely MV + face gcd for single-edge polygons);
 (iv)  [0:1:0]: chart u = h/s, w = 1/s (h^a s^b -> u^a w^(d - a - b)), bound as in (ii): LB_inf.
Prints LB_0 = LB_O + LB_s and LB_inf; with --expect n0,ninf asserts equality with the modular values.
usage: lemmac59.py CERT_A.txt CERT_B.txt [CERT_C.txt] [--N 14] [--expect 1755,12018] [--save PREFIX]"""
import sys, os, json, time
from fractions import Fraction
from math import gcd, comb
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from flint import fmpz_mpoly_ctx, fmpq_poly, fmpq, fmpz_poly, Ordering
import lseries as L
import geom59 as G

sys.set_int_max_str_digits(0)
T0 = time.time()
NN = 14


def log(*a):
    print(*a, flush=True)


def load_D(fn):
    f = open(fn)
    hdr = json.loads(f.readline()[9:])
    t = f.readline().split()
    assert t[0] == 'D'
    D = {}
    for _ in range(int(t[1])):
        a, b, c = f.readline().split()
        D[(int(a), int(b))] = int(c)
    return D, hdr.get('order')


def strip(D):
    va = min(a for a, b in D)
    vb = min(b for a, b in D)
    ctx = fmpz_mpoly_ctx.get(('h', 's'), Ordering.lex)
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
    return {tuple(int(x) for x in m): int(c) for m, c in zip(F.monoms(), F.coeffs())}, (va, vb), mult


def qpoly(co):
    return fmpq_poly([fmpq(Fraction(c).numerator, Fraction(c).denominator) for c in co])


def frac(x):
    return Fraction(int(x.p), int(x.q))


def strict_chart(F, k, tau, N):
    """{(i, j): Fraction} of F~_k(x, sigma) = F(x, x^k (sigma + tau)) / x^w for i, j <= N"""
    w = min(a + k * b for a, b in F)
    out = {}
    for (a, b), c in F.items():
        i = a + k * b - w
        if i > N:
            continue
        for j in range(min(b, N) + 1):
            v = c * comb(b, j) * tau ** (b - j)
            if v:
                out[(i, j)] = out.get((i, j), 0) + v
    return {key: v for key, v in out.items() if v}, w


def root_mult(f, tau):
    lin = qpoly([-tau, 1])
    e = 0
    while f.degree() > 0 and (f % lin).is_zero():
        f = f // lin
        e += 1
    return e


def local_bound(F, Gp, label):
    """exact lower bound of i_0(F, G) over C; F, G: dicts (a, b) -> integer or Fraction, convenient at 0"""
    VF, VG = G.newton(list(F)), G.newton(list(Gp))
    assert VF[0][0] == 0 and VF[-1][1] == 0 and VG[0][0] == 0 and VG[-1][1] == 0, 'not convenient'
    mv = G.mixed(VF, VG)
    log('%s Newton polygon A %s' % (label, VF))
    log('%s Newton polygon B %s' % (label, VG))
    log('%s MV = %s' % (label, mv))
    total = mv
    EF, EG = G.edge_dirs(VF), G.edge_dirs(VG)
    for d in sorted(set(EF) & set(EG)):
        wh, ws = d
        G.MODP = False
        fF = G.face(F, wh, ws, EF[d][0])
        fG = G.face(Gp, wh, ws, EG[d][0])
        g = fF.gcd(fG)
        if g.degree() <= 0:
            log('%s   direction %s: face degrees %d, %d; gcd 1' % (label, d, fF.degree(), fG.degree()))
            continue
        contrib = 0
        c, fac = g.factor()
        for q, e in fac:
            if q.degree() == 1 and (wh == 1 or ws == 1):
                tau = frac(-q.coeffs()[0] / q.coeffs()[1])
                eF, eG = root_mult(fF, tau), root_mult(fG, tau)
                if wh == 1:                             # branches s = tau h^ws (tau = s / h^ws on the face)
                    k, FF, GG, c = ws, F, Gp, tau
                else:                                   # ws == 1: branches h = c s^wh, c = 1/tau (tau = s^wh / h)
                    k, FF, GG, c = wh, {(b, a): v for (a, b), v in F.items()}, {(b, a): v for (a, b), v in Gp.items()}, 1 / tau
                SF, wF = strict_chart(FF, k, c, NN)
                SG, wG = strict_chart(GG, k, c, NN)
                Kq = L.Field([0, 1])                     # K = Q (minimal polynomial a)
                cF = {key: Kq.const(v) for key, v in SF.items()}
                cG = {key: Kq.const(v) for key, v in SG.items()}
                assert (0, 0) not in cF and (0, 0) not in cG
                bo = L.branch_order(Kq, cF, cG, NN)
                who = 'B along the branch of A'
                if bo is None:
                    bo = L.branch_order(Kq, cG, cF, NN)
                    who = 'A along the branch of B'
                if bo is None:
                    bo = min(eF, eG)
                    who = 'neither smooth: min multiplicity'
                assert bo <= NN, 'branch order reached the truncation; raise --N'
                log('%s   direction %s: rational common root tau = %s (multiplicities %d, %d); chart %s; strict '
                    'transforms: order of %s = %d' % (label, d, tau, eF, eG, 's = h^%d (sigma + %s)' % (k, c) if wh == 1
                                                      else 'h = s^%d (sigma + %s), variables exchanged' % (k, c), who, bo))
                contrib += bo
            else:
                eF = eG = 0
                q2, f2 = fF, fG
                while (q2 % q).is_zero():
                    q2 = q2 // q
                    eF += 1
                while (f2 % q).is_zero():
                    f2 = f2 // q
                    eG += 1
                log('%s   direction %s: common factor of degree %d (multiplicities %d, %d): contributes %d' % (
                    label, d, q.degree(), eF, eG, q.degree() * min(eF, eG)))
                contrib += q.degree() * min(eF, eG)
        log('%s   direction %s: face degrees %d, %d; gcd degree %d; contribution %d' % (
            label, d, fF.degree(), fG.degree(), g.degree(), contrib))
        total += contrib
    return total


def kpoly_gcd(Kf, f, g):
    """gcd over K of polynomials given as lists of K elements (low -> high); returns the degree"""
    def trim(p):
        while p and Kf.iszero(p[-1]):
            p = p[:-1]
        return p
    f, g = trim(f), trim(g)
    while g:
        # f mod g
        r = list(f)
        ilc = Kf.inv(g[-1])
        while len(r) >= len(g):
            c = Kf.mul(r[-1], ilc)
            sh = len(r) - len(g)
            for i, x in enumerate(g):
                r[sh + i] = Kf.sub(r[sh + i], Kf.mul(c, x))
            r = trim(r[:-1]) if Kf.iszero(r[-1]) else trim(r)
        f, g = g, trim(r)
    return len(f) - 1


def point_bound(A, B, q, label):
    """local bound at (a, 0), q(a) = 0 (q over Q, irreducible), via jets over K = Q[a]/(q)"""
    Kf = L.Field([frac(x) for x in q.coeffs()])
    eta = Kf.gen()
    JA = L.jets(Kf, A, eta, NN)
    JB = L.jets(Kf, B, eta, NN)
    assert (0, 0) not in JA and (0, 0) not in JB, 'not a common point'
    mA = min(j + b for j, b in JA)
    mB = min(j + b for j, b in JB)
    coneA = [JA.get((mA - b, b), Kf.zero()) for b in range(mA + 1)]
    coneB = [JB.get((mB - b, b), Kf.zero()) for b in range(mB + 1)]
    # cones as binary forms in (x, s): x^(m - b) s^b; a common linear factor -> gcd of the forms
    # both forms contain x^m and s^m? (then the dehomogenised gcd in tau = s/x is the full common part)
    full = not Kf.iszero(coneA[0]) and not Kf.iszero(coneA[-1]) and not Kf.iszero(coneB[0]) and not Kf.iszero(coneB[-1])
    gd = kpoly_gcd(Kf, coneA, coneB)
    bound = mA * mB + (gd if full else (1 if gd > 0 else 0))
    log('%s point (a, 0), q(a) = 0 (degree %d): multiplicities m_A = %d, m_B = %d; tangent cones contain x^m and s^m: %s;'
        ' common factor of the cones of degree %d -> i >= %d' % (label, q.degree(), mA, mB, full, gd, bound))
    if mA == 1 or mB == 1:
        cA = {k: v for k, v in JA.items()}
        bo = L.branch_order(Kf, cA, JB, NN)
        if bo is None:
            bo = L.branch_order(Kf, JB, cA, NN)
        if bo is not None:
            log('%s   smooth branch: order %d' % (label, bo))
            bound = max(bound, bo)
    return bound


def main():
    global NN
    argv = sys.argv[1:]
    if '--N' in argv:
        NN = int(argv[argv.index('--N') + 1])
    expect = None
    if '--expect' in argv:
        expect = [int(x) for x in argv[argv.index('--expect') + 1].split(',')]
    files = [a for a in argv if a.endswith('.txt')]
    out = {}
    stripped = []
    for fn in files:
        D, order = load_D(fn)
        S, (va, vb), mult = strip(D)
        d = max(a + b for a, b in S)
        degh = max(a for a, b in S)
        lcq = S.get((d, 0)) if degh == d else None
        log('%s: D = h^%d s^%d C7-factors^%s * D\'\'; D\'\': %d terms, total degree %d, deg_h %d, deg_s %d; h-leading '
            'coefficient %s' % (order, va, vb, mult, len(S), d, degh, max(b for a, b in S),
                                'the constant %s' % lcq if lcq else 'NOT constant'))
        stripped.append((order, S, d))
        out[order] = dict(content=[va, vb], c7=mult, terms=len(S), total=d, deg_h=degh, lc_const=bool(lcq))
    (nA, A, dA), (nB, B, dB) = stripped[0], stripped[1]
    assert max(a for a, b in A) == dA and (dA, 0) in A and max(a for a, b in B) == dB and (dB, 0) in B
    log('pair A = %s, B = %s: d_A d_B = %d' % (nA, nB, dA * dB))
    LBO = local_bound(A, B, '[O]')
    log('[O] i_O >= %s' % LBO)
    a0 = qpoly([A.get((a, 0), 0) for a in range(dA + 1)])
    b0 = qpoly([B.get((a, 0), 0) for a in range(dB + 1)])
    g0 = a0.gcd(b0)
    co = g0.coeffs()
    oh = next(i for i, c in enumerate(co) if c != 0)
    c, fac = g0.factor()
    LBs = 0
    for q, e in sorted(fac, key=lambda x: (x[0].degree(), x[1])):
        if q.degree() == 1 and q.coeffs()[0] == 0:
            continue
        if e == 1:
            log('[s=0] factor of degree %d, multiplicity 1 in G0: %d points, i >= 1 each' % (q.degree(), q.degree()))
            LBs += q.degree()
        else:
            b = point_bound(A, B, q, '[s=0]')
            log('[s=0] factor of degree %d, multiplicity %d in G0: %d points, i >= %d each' % (q.degree(), e, q.degree(), b))
            LBs += q.degree() * b
    log('[s=0] gcd(A(h,0), B(h,0)) = h^%d * (degree %d); sum over the points with h != 0: >= %d' % (oh, g0.degree() - oh, LBs))
    Ai = {(a, dA - a - b): v for (a, b), v in A.items()}
    Bi = {(a, dB - a - b): v for (a, b), v in B.items()}
    LBI = local_bound(Ai, Bi, '[inf]')
    log('[inf] i_[0:1:0] >= %s' % LBI)
    LB0 = LBO + LBs
    log('RESULT: LB_0 = %s (origin %s + s=0 points %s); LB_inf = %s; d_A d_B - LB_inf = %s  (%.1f s)' % (
        LB0, LBO, LBs, LBI, dA * dB - LBI, time.time() - T0))
    if expect:
        ok = LB0 == expect[0] and LBI == expect[1]
        print('RESULT (exact bounds vs modular values %s): %s' % (expect, 'EQUAL' if ok else 'DIFFERENT'))
        sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
