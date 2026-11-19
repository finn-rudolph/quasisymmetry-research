# Last updated 2026-11-19 17:45 by M59
"""lemmac59_check2.py: second, independently written check of the exact local data of Lemma C (theorem.md Sec. 4).
No code shared with lemmac59.py, geom59.py, lseries.py (own parsing, own convex hulls, own mixed volumes by the
branch-sum formula, plain Fractions); the algebra over Q and over Q(a) is done by Singular:
  - Singular verifies the stripping D = h^a s^b C7-factors * A exactly (division with zero remainder) and computes
    gcd_Q(A(h,0), B(h,0)) and its factorisation;
  - local intersection numbers are computed by Singular as vdim(std(I)) in a LOCAL ordering (ds) for the ideal of
    the two truncated local equations (truncation at order N: exact when the result is <= N):
      * at the rational common face roots of the origin and of [0:1:0] (strict transforms in the toric chart),
      * at the points (a, 0) of every factor of multiplicity >= 2 of the gcd (over Q(a), minpoly = the factor).
Bounds: i_P >= MV + sum over common faces (local numbers at rational roots; deg q * 1 for other common factors q of
the face polynomials); on s = 0: 1 at each root of a factor of multiplicity 1, vdim at the others.
Prints LB_0 and LB_inf.  usage: lemmac59_check2.py CERT_A.txt CERT_B.txt [--N 14] [--expect 1755,12018]"""
import sys, os, json, subprocess, time
from fractions import Fraction
from math import gcd, comb

sys.set_int_max_str_digits(0)
HERE = os.path.dirname(os.path.abspath(__file__))
N = int(sys.argv[sys.argv.index('--N') + 1]) if '--N' in sys.argv else 14
T0 = time.time()
TMP = os.path.join(HERE, 'work', 'lc2')
os.makedirs(TMP, exist_ok=True)
C7 = ['3*h-4*s', '4*h+3*s', '32*h^5+32*h^3+48*h^2*s+3*s']


def readD(fn):
    with open(fn) as f:
        assert f.readline().startswith('#M59CERT ')
        kind, n = f.readline().split()
        assert kind == 'D'
        return {(int(a), int(b)): int(c) for a, b, c in (f.readline().split() for _ in range(int(n)))}


def spoly(T, v1='h', v2='s'):
    out = []
    for (a, b), c in T.items():
        if c == 0:
            continue
        m = '*'.join(x for x in ((v1 if a == 1 else '%s^%d' % (v1, a)) if a else '',
                                (v2 if b == 1 else '%s^%d' % (v2, b)) if b else '') if x)
        cs = str(c) if isinstance(c, int) or c.denominator == 1 else '(%d/%d)' % (c.numerator, c.denominator)
        if isinstance(c, Fraction) and c.denominator == 1:
            cs = str(c.numerator)
        out.append('(%s)%s' % (cs, ('*' + m) if m else ''))
    return '+'.join(out) if out else '0'


def singular(body, tag):
    fn = os.path.join(TMP, tag + '.sing')
    open(fn, 'w').write(body + '\nquit;\n')
    r = subprocess.run(['Singular', '-q', '--no-warn', fn], capture_output=True, text=True, timeout=1800,
                       stdin=subprocess.DEVNULL)
    assert not [l for l in r.stdout.split('\n') if l.lstrip().startswith('?')], r.stdout[-2000:]
    return r.stdout


# ------------------------------------------------------------------------- stripping, by Singular
def strip_sing(D, tag):
    va = min(a for a, b in D)
    vb = min(b for a, b in D)
    body = ['ring r = 0, (h, s), dp;', 'poly D = %s;' % spoly(D), 'poly A = D / (h^%d*s^%d);' % (va, vb),
            'if (A * h^%d*s^%d != D) { print("NOT_EXACT"); }' % (va, vb), 'int k; poly q; list M;']
    for c in C7:
        body += ['k = 0; q = A / (%s);' % c,
                 'while (q * (%s) == A) { A = q; k = k + 1; q = A / (%s); }' % (c, c),
                 'M = insert(M, k, size(M));']
    body += ['print("MULT " + string(M[1]) + " " + string(M[2]) + " " + string(M[3]));',
             'int i; poly t = A; while (t != 0) { print("T " + string(leadexp(t)[1]) + " " + string(leadexp(t)[2]) + " "'
             ' + string(leadcoef(t))); t = t - lead(t); }', 'print("END");']
    out = singular('\n'.join(body), tag)
    assert 'NOT_EXACT' not in out and 'END' in out
    A = {}
    mult = None
    for l in out.split('\n'):
        if l.startswith('MULT'):
            mult = [int(x) for x in l.split()[1:]]
        if l.startswith('T '):
            _, a, b, c = l.split()
            A[(int(a), int(b))] = int(c)
    return A, (va, vb), mult


# ------------------------------------------------------------------------- polygons (own code)
def lower_hull(pts):
    """vertices of the Newton polygon (compact faces), by gift wrapping from the point on the s-axis"""
    best = {}
    for a, b in pts:
        best[a] = min(best.get(a, b), b)
    P = sorted(best.items())
    cur = min(P, key=lambda p: (p[0], p[1]))           # smallest a (a = 0 for convenient polygons)
    verts = [cur]
    while cur[1] > 0:
        cand = [p for p in P if p[0] > cur[0] and p[1] < cur[1]]
        # minimal slope (most negative (b - b0) / (a - a0)); ties: farthest
        nxt = min(cand, key=lambda p: (Fraction(p[1] - cur[1], p[0] - cur[0]), -p[0]))
        verts.append(nxt)
        cur = nxt
    return verts


def mv_branch_sum(VA, SB):
    """MV(N_A, N_B) = sum over the edges E of A of len_h(E) * min over supp B of (mu_E a + b), mu_E = g-order of the
    h-roots of E (the branches of A with h ~ t^1, s ~ t^mu, counted by len_h)"""
    tot = Fraction(0)
    for (x1, y1), (x2, y2) in zip(VA, VA[1:]):
        mu = Fraction(y1 - y2, x2 - x1)
        tot += (x2 - x1) * min(mu * a + b for a, b in SB)
    return tot


def above_all(V, S):
    for (x1, y1), (x2, y2) in zip(V, V[1:]):
        wa, wb = y1 - y2, x2 - x1
        lev = wa * x1 + wb * y1
        if not all(wa * a + wb * b >= lev for a, b in S):
            return False
    return all(v in S for v in V)


def face_coeffs(T, V, edge):
    (x1, y1), (x2, y2) = V[edge], V[edge + 1]
    wa, wb = y1 - y2, x2 - x1
    g = gcd(wa, wb)
    wa, wb = wa // g, wb // g
    lev = wa * x1 + wb * y1
    co = {b: c for (a, b), c in T.items() if wa * a + wb * b == lev}
    b0 = min(co)
    return (wa, wb), [co.get(b0 + wa * j, 0) for j in range((max(co) - b0) // wa + 1)]


def pgcd_deg(f, g):
    """gcd over Q of two univariate polynomials (coefficient lists, low -> high), by Singular; returns the gcd's
    coefficients (low -> high, Fractions)"""
    T1 = {(i, 0): Fraction(c) for i, c in enumerate(f) if c}
    T2 = {(i, 0): Fraction(c) for i, c in enumerate(g) if c}
    body = ['ring r = 0, (t), dp;', 'poly f = %s;' % spoly(T1, 't', 'u'), 'poly g = %s;' % spoly(T2, 't', 'u'),
            'poly d = gcd(f, g);', 'int i;',
            'for (i = 0; i <= deg(d); i++) { print("C " + string(i) + " " + string(leadcoef(jet(d, i) - jet(d, i - 1)))); }',
            'print("END");']
    out = singular('\n'.join(body), 'pgcd')
    co = {}
    for l in out.split('\n'):
        if l.startswith('C '):
            _, i, c = l.split(None, 2)
            co[int(i)] = Fraction(c.strip())
    deg = max(co) if co else 0
    return [co.get(i, Fraction(0)) for i in range(deg + 1)]


def rational_roots(f):
    """rational roots of a polynomial over Q (coefficient list, low -> high): the linear factors of Singular's
    factorisation over Q"""
    f = [Fraction(x) for x in f]
    while f and f[-1] == 0:
        f.pop()
    if len(f) <= 1:
        return set()
    if len(f) == 2:
        return {-f[0] / f[1]}
    T = {(i, 0): c for i, c in enumerate(f) if c}
    body = ['ring r = 0, (t), dp;', 'poly f = %s;' % spoly(T, 't', 'u'), 'list L = factorize(f); int i;',
            'for (i = 1; i <= size(L[1]); i++) { if (deg(L[1][i]) == 1) {',
            ' print("R " + string(leadcoef(jet(L[1][i], 0))) + " " + string(leadcoef(L[1][i] - jet(L[1][i], 0)))); } }',
            'print("END");']
    out = singular('\n'.join(body), 'roots')
    roots = set()
    for l in out.split('\n'):
        if l.startswith('R '):
            _, c0, c1 = l.split()
            roots.add(-Fraction(c0) / Fraction(c1))
    return roots


def strict(T, k, tau, n):
    w = min(a + k * b for a, b in T)
    out = {}
    for (a, b), c in T.items():
        i = a + k * b - w
        if i > n:
            continue
        for j in range(0, min(b, n) + 1):
            v = Fraction(c) * comb(b, j) * tau ** (b - j)
            if v:
                out[(i, j)] = out.get((i, j), 0) + v
    return {key: v for key, v in out.items() if v and key[0] + key[1] <= n}


def local_vdim(F, G, tag, ring='0'):
    body = ['ring r = %s, (x, y), ds;' % ring, 'poly f = %s;' % spoly(F, 'x', 'y'), 'poly g = %s;' % spoly(G, 'x', 'y'),
            'ideal I = std(ideal(f, g));', 'print("VDIM " + string(vdim(I)));']
    out = singular('\n'.join(body), tag)
    return int([l for l in out.split('\n') if l.startswith('VDIM')][0].split()[1])


def point_bound(A, B, T0s, label, log):
    """bound at the origin of the chart for the supports A, B (dicts)"""
    VA, VB = lower_hull(list(A)), lower_hull(list(B))
    assert VA[0][0] == 0 and VA[-1][1] == 0 and VB[0][0] == 0 and VB[-1][1] == 0
    assert above_all(VA, set(A)) and above_all(VB, set(B))
    mv = mv_branch_sum(VA, list(B))
    mv2 = mv_branch_sum(VB, list(A))
    assert mv == mv2, (mv, mv2)
    log('%s polygons %s | %s; MV (branch sums, both ways) = %s' % (label, VA, VB, mv))
    tot = mv
    FA = {}
    for e in range(len(VA) - 1):
        d, co = face_coeffs(A, VA, e)
        FA[d] = co
    for e in range(len(VB) - 1):
        d, co = face_coeffs(B, VB, e)
        if d not in FA:
            continue
        g = pgcd_deg(FA[d], co)
        dg = len(g) - 1
        if dg <= 0:
            log('%s   face %s: no common root' % (label, d))
            continue
        rr = rational_roots(g) if dg >= 1 else set()
        contrib = 0
        nrat = 0
        if rr and (d[0] == 1 or d[1] == 1):
            for tau in sorted(rr):
                if tau == 0:
                    continue
                nrat += 1
                if d[0] == 1:
                    SA, SB = strict(A, d[1], tau, N), strict(B, d[1], tau, N)
                else:
                    # face variable tau = s^wa / h on an edge with normal (wa, 1): branches h = s^wa / tau; exchange
                    # the variables and use the chart h = s^wa (sigma + 1/tau)
                    sw = lambda T: {(b, a): v for (a, b), v in T.items()}
                    SA, SB = strict(sw(A), d[0], 1 / tau, N), strict(sw(B), d[0], 1 / tau, N)
                v = local_vdim(SA, SB, '%s_%s_%s' % (label.strip('[]'), d[0], d[1]))
                assert v <= N, 'local number reached the truncation order'
                log('%s   face %s: rational common root %s; Singular local vdim of the strict transforms = %d' % (
                    label, d, tau, v))
                contrib += v
        # every other common root: >= 1 each, counted with the gcd degree minus the rational ones handled
        rest = dg - nrat
        contrib += rest
        log('%s   face %s: gcd degree %d (%d rational roots handled), contribution %d' % (label, d, dg, nrat, contrib))
        tot += contrib
    return tot


def main():
    log = lambda *a: print(*a, flush=True)
    files = [a for a in sys.argv[1:] if a.endswith('.txt')]
    DA, DB = readD(files[0]), readD(files[1])
    A, ca, ma = strip_sing(DA, 'stripA')
    B, cb, mb = strip_sing(DB, 'stripB')
    dA, dB = max(a + b for a, b in A), max(a + b for a, b in B)
    okdeg = (max(a for a, b in A) == dA and A.get((dA, 0), 0) != 0 and max(a for a, b in B) == dB and B.get((dB, 0), 0) != 0)
    log('A: content h^%d s^%d, C7 multiplicities %s, total degree %d; B: content h^%d s^%d, C7 %s, total degree %d; '
        'constant h-leading coefficients: %s' % (ca[0], ca[1], ma, dA, cb[0], cb[1], mb, dB, okdeg))
    assert okdeg
    LO = point_bound(A, B, None, '[O]', log)
    # s = 0 by Singular: gcd and factorisation over Q
    a0 = {(a, 0): c for (a, b), c in A.items() if b == 0}
    b0 = {(a, 0): c for (a, b), c in B.items() if b == 0}
    body = ['ring r = 0, (h), dp;', 'poly a = %s;' % spoly(a0).replace('*s^0', ''), 'poly b = %s;' % spoly(b0),
            'poly g = gcd(a, b);', 'list L = factorize(g);', 'int i; for (i = 1; i <= size(L[1]); i++) {',
            ' print("FAC " + string(deg(L[1][i])) + " " + string(L[2][i]) + " " + string(L[1][i])); }']
    out = singular('\n'.join(body), 'gcd_s0')
    facs = []
    for l in out.split('\n'):
        if l.startswith('FAC '):
            _, dg, e, f = l.split(None, 3)
            facs.append((int(dg), int(e), f))
    LS = 0
    for dg, e, f in facs:
        if dg == 0 or f.strip() == 'h':
            continue
        if e == 1:
            LS += dg
            log('[s=0] factor of degree %d, multiplicity 1: %d points, i >= 1 each' % (dg, dg))
            continue
        # at (a, 0), minpoly = f(a), by Singular: Taylor coefficients via diff; multiplicities and tangent cones
        fa = f.replace('h', 'a')
        body = ['ring R = (0, a), (h, x, y), ds;', 'minpoly = %s;' % fa,
                'poly A = %s;' % spoly({k: v for k, v in A.items() if k[1] <= N}, 'h', 'y'),
                'poly B = %s;' % spoly({k: v for k, v in B.items() if k[1] <= N}, 'h', 'y'),
                'int j; poly FA = 0; poly FB = 0; poly t; number fj = 1;',
                'for (j = 0; j <= %d; j++) { if (j > 0) { fj = fj * j; }' % N,
                '  t = subst(diff(A, h, j), h, a) / fj; FA = FA + x^j * t;',
                '  t = subst(diff(B, h, j), h, a) / fj; FB = FB + x^j * t; }',
                'FA = jet(FA, %d); FB = jet(FB, %d);' % (N, N),
                'int mA = ord(FA); int mB = ord(FB);',
                'poly cA = jet(FA, mA) - jet(FA, mA - 1); poly cB = jet(FB, mB) - jet(FB, mB - 1);',
                'poly g = gcd(cA, cB);',
                'print("MULT " + string(mA) + " " + string(mB) + " CONEGCD " + string(deg(g)));',
                'print("PURE " + string(cA != subst(cA, x, 0)) + string(subst(cA, y, 0) != 0) + string(cB != subst(cB, x, 0)) + string(subst(cB, y, 0) != 0));']
        body = [l.replace('diff(A, h, j)', 'diffj(A, j)').replace('diff(B, h, j)', 'diffj(B, j)') for l in body]
        body.insert(1, 'proc diffj(poly p, int j) { int k; for (k = 1; k <= j; k++) { p = diff(p, h); } return(p); }')
        out = singular('\n'.join(body), 'pt_%d' % dg)
        ml = [l for l in out.split('\n') if l.startswith('MULT')][0].split()
        mA, mB, cg = int(ml[1]), int(ml[2]), int(ml[4])
        # Fulton, Algebraic Curves 3.3 (5): i >= mA mB, with equality iff no common tangent line
        v = mA * mB + (1 if cg >= 1 else 0)
        log('[s=0] factor of degree %d, multiplicity %d (%s): Singular over Q(a): multiplicities %d, %d at (a, 0); '
            'gcd of the tangent cones of degree %d -> i >= %d' % (dg, e, f if len(f) < 60 else f[:60] + '...', mA, mB, cg, v))
        LS += dg * v
    log('[s=0] sum over the points with h != 0: >= %d' % LS)
    Ai = {(a, dA - a - b): c for (a, b), c in A.items()}
    Bi = {(a, dB - a - b): c for (a, b), c in B.items()}
    LI = point_bound(Ai, Bi, None, '[inf]', log)
    log('RESULT (check2): LB_0 = %s (origin %s + s=0 points %s); LB_inf = %s; d_A d_B - LB_inf = %s (%.0f s)' % (
        LO + LS, LO, LS, LI, dA * dB - LI, time.time() - T0))
    if '--expect' in sys.argv:
        e0, ei = (int(x) for x in sys.argv[sys.argv.index('--expect') + 1].split(','))
        ok = (LO + LS == e0) and (LI == ei)
        print('RESULT (check2 vs modular values): %s' % ('EQUAL' if ok else 'DIFFERENT'))
        sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
